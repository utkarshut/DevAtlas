import os
from git import Repo
from dotenv import load_dotenv
from app.config import REPO_BASE_DIR, REPOS

load_dotenv()


def ensure_repo(repo_url):

    repo_name = repo_url.split("/")[-1].replace(".git", "")
    repo_path = os.path.join(REPO_BASE_DIR, repo_name)

    if not os.path.exists(REPO_BASE_DIR):
        os.makedirs(REPO_BASE_DIR)

    if not os.path.exists(repo_path):
        print(f"Cloning {repo_name}...")
        Repo.clone_from(repo_url, repo_path)
    else:
        print(f"Updating {repo_name}...")
        repo = Repo(repo_path)
        repo.remotes.origin.pull()

    return repo_path


def sync_repositories():

    paths = []

    for repo_url in REPOS:

        repo_url = repo_url.strip()

        if not repo_url:
            continue

        path = ensure_repo(repo_url)

        paths.append(path)

    return paths