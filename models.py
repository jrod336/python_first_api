from pydantic import BaseModel


class Repo(BaseModel):
    name: str
    stars: int
    language: str | None = None

class GitHubUserResponse(BaseModel):
    username: str
    avatar_url: str
    repos: list[Repo]