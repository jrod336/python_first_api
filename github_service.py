import requests
from models import Repo

BASE_URL = "https://api.github.com"


def fetch_repos(username: str) -> list[Repo]:
    url = f"{BASE_URL}/users/{username}/repos"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("GitHub user not found")

    repos_data = response.json()

    repos = []

    for repo in repos_data:
        repos.append(
            Repo(
                name=repo["name"],
                stars=repo["stargazers_count"],
                language=repo["language"]
            )
        )

    return repos