import os
from dotenv import load_dotenv

load_dotenv()

REPO_BASE_DIR = os.getenv("REPO_BASE_DIR", "repos")
REPOS = os.getenv("REPOS", "").split(",")

QDRANT_HOST = "localhost"
QDRANT_PORT = 6333
COLLECTION_NAME = "devatlas"