from fastapi import FastAPI, HTTPException
from github_service import fetch_repos
from models import GitHubUserResponse

app = FastAPI()


@app.get("/repos/{username}", response_model=GitHubUserResponse)
def get_repos(username: str):
    try:
        return fetch_repos(username)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))