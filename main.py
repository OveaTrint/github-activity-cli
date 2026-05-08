import json
import sys
import urllib.error
import urllib.request
from argparse import ArgumentParser
from typing import List


def get_events(username: str) -> List[dict]:
    url = f"https://api.github.com/users/{username}/events"
    with urllib.request.urlopen(url, timeout=10) as f:
        response = f.read()

    events = json.loads(response)
    return events


def show_push_events(events: List[dict]) -> None:
    repo_commit_count = {}
    for event in events:
        if event["type"] == "PushEvent":
            repo = event["repo"]

            if repo["name"] not in repo_commit_count:
                repo_commit_count[repo["name"]] = 1
            else:
                repo_commit_count[repo["name"]] += 1

    for repo, n_commits in repo_commit_count.items():
        if n_commits > 1:
            print(f"Pushed {n_commits} commits to {repo}")
        else:
            print(f"Pushed {n_commits} commit to {repo}")


def show_events(args) -> None:
    try:
        events = get_events(args.username)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"User '{args.username}' not found")
        else:
            print(f"Github API error: {e.code} {e.reason}")
        # sys.exit(1)
        return
    except urllib.error.URLError as e:
        print(f"Connection error: {e.reason}")
        # sys.exit(1)
        return

    if len(events) == 0:
        print(f"User '{args.username}' has no recent activity")
        return

    show_push_events(events)
    for event in events:
        repo_name = event["repo"]["name"]
        if event["type"] == "WatchEvent":
            print(f"Starred {repo_name}")

        elif event["type"] == "CreateEvent":
            print(f"Created a new repository named {repo_name}")

        elif event["type"] == "DeleteEvent":
            print(f"Deleted an object in {repo_name}")

        elif event["type"] == "ForkEvent":
            print(f"Forked {repo_name}")

        elif event["type"] == "IssueCommentEvent":
            print(f"Commented on an issue of {repo_name}")

        elif event["type"] == "PublicEvent":
            print(f"{repo_name} made public")

        elif event["type"] == "PullRequestEvent":
            print(f"Pull request made on {repo_name}")

        elif event["type"] == "IssuesEvent":
            print(f"Opened an issue in {repo_name}")

        elif event["type"] == "GollumEvent":
            print(f"Wiki created in {repo_name}")

        elif event["type"] == "ReleaseEvent":
            print(f"New release in {repo_name}")

        elif event["type"] == "CommitCommentEvent":
            print(f"A commit comment generated in {repo_name}")

        elif event["type"] == "MemberEvent":
            print(f"User may have been added to or removed from {repo_name}")


def main() -> None:
    parser = ArgumentParser(
        prog="github-activity",
        description="a cli app that shows the recent activities of a user on github",
    )
    parser.add_argument("username", type=str, help="A github username")
    parser.set_defaults(func=show_events)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
