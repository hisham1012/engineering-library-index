"""Refresh the library tables in README.md from GitHub's public API.

Reads repos.txt (one owner/repo per line, blank lines and # comments ignored),
fetches each repository's metadata and latest release, and rewrites the
description, licence and last-release cells of the matching README row.
The "use this when" column is never touched.

The token comes from the environment (the workflow supplies GITHUB_TOKEN).
It is never read from or written to a file.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")


def api(path):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "engineering-library-index-refresh",
    }
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(API + path, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            if exc.code in (403, 429) and attempt < 2:
                time.sleep(10 * (attempt + 1))
                continue
            raise
        except urllib.error.URLError:
            if attempt < 2:
                time.sleep(5)
                continue
            raise
    return None


def clean(value, limit=110):
    text = (value or "").replace("|", "/").replace("\n", " ").strip()
    if len(text) > limit:
        text = text[: limit - 3].rstrip() + "..."
    return text


def main():
    repos = []
    with open("repos.txt", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line and not line.startswith("#"):
                repos.append(line)

    facts = {}
    for repo in repos:
        meta = api("/repos/" + repo)
        if meta is None:
            facts[repo] = {"desc": "repository not found", "lic": "not found", "rel": "not found"}
            continue
        licence = (meta.get("license") or {}).get("spdx_id") or "none detected"
        release = api("/repos/" + repo + "/releases/latest")
        tag = (release or {}).get("tag_name") or "no GitHub release"
        if meta.get("archived"):
            tag += " (archived)"
        facts[repo] = {
            "desc": clean(meta.get("description") or "see repository"),
            "lic": clean(licence, 40),
            "rel": clean(tag, 40),
        }

    pattern = re.compile(
        r"^\| \[([^\]]+)\]\(https://github\.com/\1\) \|(.*)\|(.*)\|(.*)\|(.*)\|\s*$"
    )

    with open("README.md", encoding="utf-8") as handle:
        lines = handle.read().split("\n")

    updated = 0
    seen = set()
    out = []
    for line in lines:
        match = pattern.match(line)
        if match:
            repo = match.group(1)
            use_column = match.group(5)
            if repo in facts:
                seen.add(repo)
                new_line = "| [%s](https://github.com/%s) | %s | %s | %s |%s|" % (
                    repo,
                    repo,
                    facts[repo]["desc"],
                    facts[repo]["lic"],
                    facts[repo]["rel"],
                    use_column,
                )
                if new_line != line:
                    updated += 1
                line = new_line
        out.append(line)

    with open("README.md", "w", encoding="utf-8") as handle:
        handle.write("\n".join(out))

    missing = [repo for repo in repos if repo not in seen]
    print("repos=%d rows_updated=%d missing_rows=%d" % (len(repos), updated, len(missing)))
    if missing:
        print("in repos.txt but not in a README table: " + ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
