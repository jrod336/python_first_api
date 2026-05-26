import requests
from models import Repo, GitHubUserResponse

BASE_URL = "https://api.github.com"


def fetch_repos(username: str) -> GitHubUserResponse:
    user_url = f"{BASE_URL}/users/{username}"
    repos_url = f"{BASE_URL}/users/{username}/repos"

    user_response = requests.get(user_url)
    repos_response = requests.get(repos_url)

    if user_response.status_code != 200:
        raise Exception("GitHub user not found")

    user_data = user_response.json()
    repos_data = repos_response.json()

    repos = []

    for repo in repos_data:
        repos.append(
            Repo(
                name=repo["name"],
                stars=repo["stargazers_count"],
                language=repo["language"]
            )
        )

    sorted(repos, key=lambda r: r.stars, reverse=True)
    return GitHubUserResponse(
        username=user_data["login"],
        avatar_url=user_data["avatar_url"],
        repos=repos
    )