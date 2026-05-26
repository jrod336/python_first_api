import requests
import sys


def fetch_repos(username: str) -> list[dict]:
    url = f"https://api.github.com/users/{username}/repos"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Error: {response.status_code}")

    return response.json()


def display_repos(repos: list[dict]) -> None:
    for repo in repos:
        name = repo["name"]
        stars = repo["stargazers_count"]
        language = repo["language"] or "N/A"

        print(f"{name} | ⭐ {stars} | {language}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python cli.py <username>")
        return

    username = sys.argv[1]

    try:
        repos = fetch_repos(username)
        repos.sort(key=lambda r: r["stargazers_count"], reverse=True)
        repos[:10]
        display_repos(repos)
    except Exception as e:
        print(f"Something went wrong: {e}")


if __name__ == "__main__":
    main()