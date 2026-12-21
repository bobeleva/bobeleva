"""Rebuild the "Upstream" section of README.md from the GitHub search API.

Lists the pull requests that LOGIN opened in repositories it does not own:
merged, open, and closed without merge. Standard library only.
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

LOGIN = os.environ.get("PROFILE_LOGIN", "bobeleva")
START = "<!-- upstream:start -->"
END = "<!-- upstream:end -->"


def search(query):
    items, page = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": query, "per_page": 100, "page": page, "sort": "created", "order": "desc"}
        )
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", "Bearer " + token)
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def escape(title):
    """Escape Markdown outside `code spans`, so __defaults__ stays __defaults__."""
    parts = title.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"([\\*_<>\[\]|])", r"\\\1", parts[i])
    return "`".join(parts)


def line(pr, verb, date):
    repo = pr["repository_url"].split("/repos/", 1)[1]
    title = escape(pr["title"])
    return f"- [{repo} #{pr['number']}]({pr['html_url']}) — {title} ({verb} {date[:10]})"


def section(prs):
    merged, opened, closed = [], [], []
    for pr in prs:
        merged_at = (pr.get("pull_request") or {}).get("merged_at")
        if merged_at:
            merged.append((merged_at, pr))
        elif pr["state"] == "open":
            opened.append((pr["created_at"], pr))
        else:
            closed.append((pr["closed_at"], pr))
    out = [START, "", "Pull requests to projects I don't own, listed from the GitHub API by a nightly job."]
    for name, verb, group, folded in (
        ("Merged", "merged", merged, False),
        ("Open", "opened", opened, True),
        ("Closed without merge", "closed", closed, True),
    ):
        if not group:
            continue
        lines = [line(pr, verb, date) for date, pr in sorted(group, key=lambda g: g[0], reverse=True)]
        if folded:
            # Only merged work is shown in full; the rest stays one click away.
            out += ["", f"<details><summary>{name} ({len(lines)})</summary>", ""] + lines + ["", "</details>"]
        else:
            out += ["", f"*{name}*", ""] + lines
    out += ["", END]
    return "\n".join(out)


def main(path="README.md"):
    prs = search(f"author:{LOGIN} type:pr -user:{LOGIN}")
    text = open(path, encoding="utf-8").read()
    pattern = re.compile(re.escape(START) + ".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit(f"{path}: no {START} ... {END} block")
    new = pattern.sub(lambda _: section(prs), text)
    if new != text:
        open(path, "w", encoding="utf-8").write(new)
        print(f"{path}: updated, {len(prs)} pull requests")
    else:
        print(f"{path}: unchanged, {len(prs)} pull requests")


if __name__ == "__main__":
    main(*sys.argv[1:])
