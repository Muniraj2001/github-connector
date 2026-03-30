from pydantic import BaseModel, Field


class IssueCreate(BaseModel):
    owner: str = Field(..., example="octocat")
    repo: str = Field(..., example="Hello-World")
    title: str = Field(..., example="Bug found")
    body: str = Field(..., example="There is a problem in code")