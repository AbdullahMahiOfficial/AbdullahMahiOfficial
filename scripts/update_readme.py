import html
import json
import os
import re
import urllib.request
from datetime import datetime, timedelta, timezone

USERNAME = "AbdullahMahiOfficial"
TOKEN = os.environ.get("GITHUB_TOKEN")

IGNORED_REPOS = {
    USERNAME.lower(),
    "portfolio-2.2",
    "updateportfoliosite",
}

CUSTOM_TITLES = {
    "aks-postgresql-ha-patroni": "AKS PostgreSQL 16 HA Cluster with Patroni & pgBackRest",
    "k8s-microservices-hpa-autoscaling": "Kubernetes Microservices HPA Autoscaling",
    "portfolio-1.1": "Portfolio 1.1",
}

ACRONYMS = {
    "aks": "AKS", "k8s": "K8s", "ha": "HA", "hpa": "HPA", "ci": "CI", "cd": "CD",
    "iac": "IaC", "dr": "DR", "api": "API", "sql": "SQL", "postgresql": "PostgreSQL",
    "mysql": "MySQL", "gpu": "GPU", "cpu": "CPU", "llm": "LLM", "vllm": "vLLM",
    "keda": "KEDA", "dcgm": "DCGM", "ebpf": "eBPF", "opa": "OPA", "gitops": "GitOps",
    "devsecops": "DevSecOps", "devops": "DevOps", "sre": "SRE", "finops": "FinOps",
    "aws": "AWS", "gcp": "GCP", "acr": "ACR",
}


def fetch_public_repos():
    url = f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=public&sort=pushed"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "github-profile-sync",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_title(repo):
    name_lower = repo["name"].lower()
    if name_lower in CUSTOM_TITLES:
        return CUSTOM_TITLES[name_lower]

    desc = (repo.get("description") or "").strip()
    if desc and len(desc) <= 95:
        return desc

    words = re.sub(r"[-_]+", " ", repo["name"]).strip().split()
    return " ".join(ACRONYMS.get(w.lower(), w.capitalize()) for w in words)


def build_table(repos):
    visible = [
        r for r in repos
        if not r.get("private") and r["name"].lower() not in IGNORED_REPOS
    ]
    if not visible:
        return 0, '<p align="center"><em>No public projects available yet.</em></p>'

    # GitHub-এ টেবিলের প্রস্থ সমান ও লম্বা রাখতে হেডারে স্পেসিং রাখা হয়েছে
    title_spacer = "&nbsp;" * 80
    year_spacer = "&nbsp;" * 6
    status_spacer = "&nbsp;" * 6

    lines = [
        f"| Project Title{title_spacer} | {year_spacer}Year{year_spacer} | {status_spacer}Status{status_spacer} |",
        "|:---|:---:|:---:|",
    ]

    for repo in visible:
        safe_title = html.escape(format_title(repo))
        year = (repo.get("pushed_at") or repo.get("updated_at") or "")[:4]
        lines.append(
            f'| <a href="{repo["html_url"]}"><strong>{safe_title}</strong></a> | {year} | 🟢 Live |'
        )

    return len(visible), "\n".join(lines)


def replace_block(content, start_marker, end_marker, replacement):
    pattern = re.compile(
        rf"({re.escape(start_marker)})(.*?)({re.escape(end_marker)})",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Markers not found: {start_marker} .. {end_marker}")
    return pattern.sub(rf"\1\n{replacement}\n\3", content, count=1)


def main():
    repos = fetch_public_repos()
    total_count, table_md = build_table(repos)

    dhaka_date = datetime.now(timezone(timedelta(hours=6))).strftime("%d %b %Y")
    stats_md = (
        '<p align="center">'
        f"<strong>Total Public Projects:</strong> <code>{total_count}</code> · "
        f"<strong>Last Updated:</strong> <code>{dhaka_date}</code>"
        "</p>"
    )

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    readme = replace_block(readme, "<!-- STATS_START -->", "<!-- STATS_END -->", stats_md)
    readme = replace_block(readme, "<!-- REPOS_START -->", "<!-- REPOS_END -->", table_md)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
