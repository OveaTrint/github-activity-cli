# Github User Activity CLI
A project inspired by [roadmap.sh](https://roadmap.sh/projects/github-user-activity) that fetches the recent activity of a github user and displays it in a user friendly way in the terminal

It uses the [Github API](https://docs.github.com/en/rest) to get the user's recent information and parses it based on the type of event specified by the API.

## Types of Events supported
1. `PushEvent`
2. `WatchEvent`
3. `CreateEvent`
4. `DeleteEvent`
5. `ForkEvent`
6. `IssueCommentEvent`
7. `PublicEvent`
8. `PullRequestEvent`
9. `IssuesEvent`
10. `GollumEvent`
11. `ReleaseEvent`
12. `CommitCommentEvent`
13. `MemberEvent`

## How to Run 
Clone the repo
```bash
git clone https://github.com/OveaTrint/github-activity-cli.git
```

Switch to project directory
```bash
cd git-activity-cli
```

Set an alias (Bash only)
```bash
alias github-activity="python main.py"
```

Run the program
```bash
github-activity <username>
```

Without Alias
```bash
python main.py <username>
```
