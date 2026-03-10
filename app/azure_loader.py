import os
import requests
from dotenv import load_dotenv

load_dotenv()

ORG = os.getenv("AZURE_ORG")
PROJECT = os.getenv("AZURE_PROJECT")
PAT = os.getenv("AZURE_PAT")

BASE = f"https://dev.azure.com/{ORG}/{PROJECT}/_apis"

auth = ("", PAT)


def load_tasks(limit=200):

    url = f"{BASE}/wit/workitems?ids=1-200&api-version=7.0"

    r = requests.get(url, auth=auth)

    data = r.json()

    docs = []

    for item in data.get("value", []):

        fields = item["fields"]

        text = f"""
WORK ITEM: {item['id']}
TITLE: {fields.get('System.Title')}

DESCRIPTION:
{fields.get('System.Description','')}

STATE:
{fields.get('System.State')}
"""

        docs.append({
            "content": text,
            "path": f"azure/task/{item['id']}"
        })

    return docs