from pydantic import BaseModel


class Repo(BaseModel):
    name: str
    stars: int
    language: str | None = None