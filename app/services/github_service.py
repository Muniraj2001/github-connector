import requests
import logging
from fastapi import HTTPException
from app.config import GITHUB_API_URL
from app.dependencies import get_github_headers

logging.basicConfig(level=logging.INFO)


def handle_response(response):
    if response.status_code in [200, 201]:
        return response.json()
    else:
        logging.error(f"GitHub API Error: {response.status_code} - {response.text}")
        raise HTTPException(
            status_code=response.status_code,
            detail=response.json()
        )


def fetch_repos(username: str):
    url = f"{GITHUB_API_URL}/users/{username}/repos"
    response = requests.get(url, headers=get_github_headers())
    return handle_response(response)


def list_issues(owner: str, repo: str):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    response = requests.get(url, headers=get_github_headers())
    return handle_response(response)


def create_issue(owner: str, repo: str, title: str, body: str):
    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    payload = {
        "title": title,
        "body": body
    }
    response = requests.post(url, json=payload, headers=get_github_headers())
    return handle_response(response)