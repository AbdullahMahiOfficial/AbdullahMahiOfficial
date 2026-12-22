import json
import os
import re
import urllib.request

USERNAME = "AbdullahMahiOfficial"
TOKEN = os.environ.get("GITHUB_TOKEN")

IGNORED_REPOS = {
    USERNAME.lower(),
    "portfolio-2.2",
    "updateportfoliosite",
}

# যে প্রজেক্টগুলোর লিংক/টাইটেল আপনি নিজে সেট করে রেখেছেন
MANUAL_PROJECTS = [
    (
        "AKS PostgreSQL 16 HA Cluster with Patroni & pgBackRest",
        "https://github.com/AbdullahMahiOfficial/aks-postgresql-ha-patroni",
        "aks-postgresql-ha-patroni",
        "2026",
        "🟢 Live",
    ),
    (
        "Portfolio 1.1",
        "https://github.com/AbdullahMahiOfficial/Portfolio-1.1",
        "portfolio-1.1",
        "2026",
        "🟢 Live",
    ),
    (
        "Kubernetes Microservices HPA Autoscaling",
        "https://github.com/AbdullahMahiOfficial/k8s-microservices-hpa-autoscaling",
        "k8s-microservices-hpa-autoscaling",
        "2025",
        "🟢 Live",
    ),
]

# ভবিষ্যতে একে একে যোগ করার জন্য খালি স্লট (চাইলে বাড়াতে বা কমাতে পারেন)
EMPTY_SLOTS = 3


def fetch_public_repo_map() -> dict[str, dict]:
    repos: list[dict] = []
    page = 1

    while True:
        url = (
            f"https://api.github.com/users/{USERNAME}/repos"
            f"?per_page=100&page={page}&type=public&sort=pushed"
        )
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "github-profile-sync",
        }
        if TOKEN:
            headers["Authorization"] = f"Bearer {TOKEN}"

        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            batch = json.loads(resp.read().decode("utf-8"))

        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    return {
        r["name"].lower(): r
        for r in repos
        if not r.get("private") and r["name"].lower() not in IGNORED_REPOS
    }


def build_markdown_table(repo_map: dict[str, dict]) -> str:
    rows = [
        "| Project Title | Year | Status |",
        "|:---|:---:|:---:|",
    ]

    for title, url, repo_key, default_year, status in MANUAL_PROJECTS:
        repo = repo_map.get(repo_key.lower())
        if repo:
            ts = repo.get("pushed_at") or repo.get("updated_at") or ""
            year = ts[:4] if len(ts) >= 4 else default_year
            final_url = repo.get("html_url") or url
        else:
            year = default_year
            final_url = url

        rows.append(f"| [{title}]({final_url}) | {year} | {status} |")

    for _ in range(EMPTY_SLOTS):
        rows.append("| &nbsp; | &nbsp; | &nbsp; |")

    return "\n".join(rows)


def replace_block(content: str, start_marker: str, end_marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"({re.escape(start_marker)})(.*?)({re.escape(end_marker)})",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Markers not found: {start_marker} .. {end_marker}")
    return pattern.sub(rf"\1\n{replacement}\n\3", content, count=1)


def main() -> None:
    repo_map = fetch_public_repo_map()
    table_md = build_markdown_table(repo_map)

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    readme = replace_block(readme, "<!-- REPOS_START -->", "<!-- REPOS_END -->", table_md)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
