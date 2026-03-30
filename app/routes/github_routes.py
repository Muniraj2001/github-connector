from fastapi import APIRouter
from app.services.github_service import (
    fetch_repos,
    list_issues,
    create_issue
)
from app.schemas.github_schema import IssueCreate

router = APIRouter(prefix="/github", tags=["GitHub"])


@router.get("/repos/{username}")
def get_repos(username: str):
    return fetch_repos(username)


@router.get("/issues/{owner}/{repo}")
def get_issues(owner: str, repo: str):
    return list_issues(owner, repo)


@router.post("/create-issue")
def create_new_issue(issue: IssueCreate):
    return create_issue(
        issue.owner,
        issue.repo,
        issue.title,
        issue.body
    )