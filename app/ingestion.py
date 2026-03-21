import os
import uuid
from dotenv import load_dotenv
from app.vector_store import ensure_collection
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient

from app.repo_manager import sync_repositories
from app.config import COLLECTION_NAME, QDRANT_HOST, QDRANT_PORT
from app.git_loader import load_git_history
from app.code_parser import extract_code_units
from app.code_graph import build_graph
from app.azure_loader import load_tasks
from app.concept_extractor import extract_concepts
load_dotenv()

# Embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en"
)

# Qdrant client
client = QdrantClient(QDRANT_HOST, port=QDRANT_PORT)

# directories to ignore
ignore_dirs = [
    "node_modules",
    ".git",
    "dist",
    "build",
    "coverage",
    ".next"
]

# allowed file types
allowed_extensions = [
    ".ts",
    ".tsx",
    ".js",
    ".jsx",
    ".py",
    ".java",
    ".go",
    ".cs",
    ".md"
]

# text splitter for large documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)


def load_files(repo_paths):

    documents = []

    for repo in repo_paths:

        # load git history
        git_docs = load_git_history(repo)

        for doc in git_docs:
            documents.append(doc)

        for root, dirs, files in os.walk(repo):

            dirs[:] = [d for d in dirs if d not in ignore_dirs]

            for file in files:

                if file.endswith(".spec.ts") or file.endswith(".test.ts"):
                    continue

                if not any(file.endswith(ext) for ext in allowed_extensions):
                    continue

                path = os.path.join(root, file)

                try:

                    with open(path, "r", encoding="utf-8") as f:
                        content = f.read()

                    documents.append({
                        "content": content,
                        "path": path
                    })

                    print("Indexing:", path)

                except Exception as e:
                    print("Error reading:", path, e)

    return documents


def index_repos():

    ensure_collection()

    repo_paths = sync_repositories()
    all_paths = repo_paths + ["docs"]

    docs = load_files(all_paths)

    # optional Azure tasks
    # azure_docs = load_tasks()
    # docs.extend(azure_docs)

    build_graph(docs)

    print("Loaded files:", len(docs))

    points = []

    for doc in docs:

        units = extract_code_units(doc["content"], doc["path"])

        # -------- CHUNKING STRATEGY --------

        if doc["path"].endswith(".md"):
            chunks = text_splitter.split_text(doc["content"])

        elif units:
            chunks = [u["content"] for u in units]

        else:
            if len(doc["content"]) < 1500:
                chunks = [doc["content"]]
            else:
                chunks = text_splitter.split_text(doc["content"])

        # -------- REPO NAME --------

        path_parts = doc["path"].split(os.sep)

        if "repos" in path_parts:
            repo_name = path_parts[path_parts.index("repos") + 1]
        else:
            repo_name = "docs"

        # -------- DOCUMENT TYPE --------

        if ".git_history" in doc["path"]:
            doc_type = "git"
        elif "/docs/" in doc["path"] or doc["path"].endswith(".md"):
            doc_type = "doc"
        else:
            doc_type = "code"

        # -------- LANGUAGE --------

        ext = os.path.splitext(doc["path"])[1]

        language_map = {
            ".ts": "typescript",
            ".tsx": "typescript",
            ".js": "javascript",
            ".jsx": "javascript",
            ".py": "python",
            ".java": "java",
            ".go": "go",
            ".cs": "csharp"
        }

        language = language_map.get(ext, "other")

        semantic_chunks = []
        metadata_list = []

        # -------- SEMANTIC CHUNK CREATION --------

        for chunk in chunks:

            if doc_type == "doc":
                concepts = extract_concepts(chunk)

                semantic_chunk = f"""
DOCUMENTATION

FILE: {os.path.basename(doc["path"])}
REPO: {repo_name}

CONTENT:
{chunk}
"""

            else:
                concepts = extract_concepts(chunk)

                semantic_chunk = f"""
CONTEXT TYPE: {doc_type}
FILE: {os.path.basename(doc["path"])}
REPO: {repo_name}
LANGUAGE: {language}

CONCEPTS: {", ".join(concepts)}

CONTENT:
{chunk}
"""

            semantic_chunks.append(semantic_chunk)
            metadata_list.append({
        "source": doc["path"],
        "repo": repo_name,
        "file": os.path.basename(doc["path"]),
        "type": doc_type,
        "language": language,
        "concepts": concepts,
        "importance": 2 if doc_type == "code" else 1
    })

        # -------- EMBEDDING --------

        vectors = embeddings.embed_documents(semantic_chunks)

        for chunk, vector, meta in zip(semantic_chunks, vectors, metadata_list):

            points.append({
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": {
                    "page_content": chunk,
                    "metadata": meta
                }
            })

    # -------- UPSERT TO QDRANT --------

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print("Repositories indexed successfully")