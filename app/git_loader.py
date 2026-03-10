from git import Repo
from git.exc import InvalidGitRepositoryError
import os


def load_git_history(repo_path, limit=200):

    try:
        repo = Repo(repo_path)
    except InvalidGitRepositoryError:
        # Skip folders that are not git repositories (like docs/)
        return []

    repo_name = os.path.basename(repo_path)

    commits = list(repo.iter_commits())[:limit]

    docs = []

    for commit in commits:

        files_changed = list(commit.stats.files.keys())

        content = f"""
Repository: {repo_name}

Commit: {commit.hexsha[:7]}
Author: {commit.author.name}
Date: {commit.committed_datetime}

Commit Message:
{commit.message}

Files Changed:
{", ".join(files_changed)}
"""

        docs.append({
            "content": content,
            "path": f"{repo_path}/.git_history",
            "type": "git"
        })

    return docs