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

load_dotenv()

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en"
)

client = QdrantClient(QDRANT_HOST, port=QDRANT_PORT)

ignore_dirs = [
    "node_modules",
    ".git",
    "dist",
    "build",
    "coverage",
    ".next"
]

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

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)


def load_files(repo_paths):

    documents = []

    for repo in repo_paths:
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
    # uncomment for azure
    # azure_docs = load_tasks()

    # docs.extend(azure_docs)
    build_graph(docs)

    print("Loaded files:", len(docs))

    points = []

    for doc in docs:

        units = extract_code_units(doc["content"], doc["path"])

        if units:
            chunks = [u["content"] for u in units]
        else:
            if len(doc["content"]) < 1500:
                chunks = [doc["content"]]
            else:
                chunks = text_splitter.split_text(doc["content"])

        repo_name = os.path.basename(os.path.dirname(doc["path"]))

        # document type
        if ".git_history" in doc["path"]:
            doc_type = "git"
        elif "/docs/" in doc["path"]:
            doc_type = "doc"
        else:
            doc_type = "code"

        # uncomment for azure
        # if "azure/task" in doc["path"]:
        #     doc_type = "task"
        
        ext = os.path.splitext(doc["path"])[1]

        language_map = {
            ".ts": "typescript",
            ".tsx": "typescript",
            ".js": "javascript",
            ".py": "python",
            ".java": "java",
        }

        language = language_map.get(ext, "other")

        semantic_chunks = []

        for chunk in chunks:

            semantic_chunk = f"""
FILE: {os.path.basename(doc["path"])}
REPO: {repo_name}
LANGUAGE: {language}

CODE:
{chunk}
"""

            semantic_chunks.append(semantic_chunk)

        vectors = embeddings.embed_documents(semantic_chunks)

        for chunk, vector in zip(semantic_chunks, vectors):

            points.append({
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": {
                    "page_content": chunk,
                    "metadata": {
                        "source": doc["path"],
                        "repo": repo_name,
                        "file": os.path.basename(doc["path"]),
                        "type": doc_type,
                        "language": language
                    }
                }
            })

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print("Repositories indexed successfully")