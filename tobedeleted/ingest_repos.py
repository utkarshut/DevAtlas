import os
import uuid
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from repo_manager import sync_repositories

load_dotenv()

embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en")

client = QdrantClient("localhost", port=6333)

collection_name = "devatlas"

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
                    print("Indexing file:", path)

                except Exception as e:
                    print("Error reading file:", path, e)

    return documents


def index_repos():

    repo_paths = sync_repositories()

    docs = load_files(repo_paths)

    print("Loaded files:", len(docs))

    points = []

    for doc in docs:
        
        if len(doc["content"]) < 1500:
           chunks = [doc["content"]]
        else:
           chunks = text_splitter.split_text(doc["content"])

        repo_name = doc["path"].split(os.sep)[1]

        for chunk in chunks:

            vector = embeddings.embed_query(chunk)

            points.append({
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": {
                    "page_content": chunk,
                    "metadata": {
                        "source": doc["path"],
                        "repo": repo_name,
                        "file": os.path.basename(doc["path"])
                    }
                }
            })

    client.upsert(
        collection_name=collection_name,
        points=points
    )

    print("Repositories indexed successfully")


if __name__ == "__main__":
    index_repos()