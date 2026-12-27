"""Preview the requirements or bootstrap GitHub once. Never overwrite edited issues."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess


def parse(source):
    issues = {}
    milestone = key = None
    for line in source.splitlines():
        if line.startswith("## "):
            milestone = line[3:].strip()
            if not re.fullmatch(r"M\d+ .+", milestone):
                raise ValueError(f"Unexpected milestone heading {line}")
            key = None
        elif line.startswith("### "):
            key, title = line[4:].split(" ", 1)
            if not milestone or not re.fullmatch(r"AR-\d+", key) or key in issues:
                raise ValueError(f"Invalid or duplicate entry {key}")
            issues[key] = (milestone, title, [])
        elif key:
            issues[key][2].append(line)
    if not issues or any(not any(line.startswith("- [ ] ") for line in row[2])
                         for row in issues.values()):
        raise ValueError("Missing issues or acceptance criteria")
    return issues


def gh(*args, payload=None):
    command = ["gh", *args]
    data = None
    if payload is not None:
        command.extend(["--input", "-"])
        data = json.dumps(payload).encode()
    return subprocess.run(command, input=data, stdout=subprocess.PIPE,
                          env={**os.environ, "GH_HOST": "github.com", "GH_PROMPT_DISABLED": "1"},
                          check=True).stdout.decode("utf-8")


def publish(repo, issues):
    owner, name = repo.split("/")
    base = f"repos/{repo}"
    meta = json.loads(gh("api", base))
    if meta["full_name"].lower() != repo.lower() or not meta["private"] or not meta["has_issues"]:
        raise ValueError("Expected a matching private repository with Issues enabled")

    def records(kind):
        pages = gh("api", "--paginate", "--slurp", f"{base}/{kind}?state=all&per_page=100")
        return [item for page in json.loads(pages) for item in page]

    milestones = {m["title"]: m["number"] for m in records("milestones")}
    known = {}
    for item in records("issues"):
        if "pull_request" in item:
            continue
        for key in re.findall(r"<!-- recovery:(AR-\d+) -->", item["body"] or ""):
            if key in known:
                raise ValueError(f"Multiple issues tagged {key}")
            known[key] = item

    title = f"{repo} delivery"
    projects = json.loads(gh("project", "list", "--owner", owner, "--format", "json",
                             "--limit", "1000", "--closed"))
    if len(projects["projects"]) < projects["totalCount"]:
        raise ValueError("Incomplete projects list")
    matches = [p for p in projects["projects"] if p["title"] == title]
    if len(matches) > 1:
        raise ValueError("Duplicate project titles")
    project = matches[0] if matches else json.loads(
        gh("project", "create", "--owner", owner, "--title", title, "--format", "json"))
    if project.get("public", True) or project.get("closed", True):
        raise ValueError("Expected a private open project")
    number = str(project["number"])
    gh("project", "link", number, "--owner", owner, "--repo", name)
    for key, (group, summary, lines) in issues.items():
        if key not in known:
            if group not in milestones:
                milestones[group] = json.loads(gh("api", f"{base}/milestones",
                                                  payload={"title": group}))["number"]
            known[key] = json.loads(gh("api", f"{base}/issues", payload={
                "title": f"[{key}] {summary}",
                "body": f"<!-- recovery:{key} -->\n" + "\n".join(lines).strip(),
                "milestone": milestones[group],
            }))
        url = known[key]["html_url"]
        print(key, url, flush=True)
        gh("project", "item-add", number, "--owner", owner, "--url", url)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", metavar="OWNER/REPO", help="write to a private repository")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / "docs" / "backlog.md"
    entries = parse(path.read_text(encoding="utf-8-sig"))
    if args.apply:
        if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.apply):
            parser.error("Expected OWNER/REPO")
        publish(args.apply, entries)
    else:
        for issue, (group, summary, _) in entries.items():
            print(group, issue, summary)
