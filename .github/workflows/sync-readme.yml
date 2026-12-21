import json
import os
import re
import urllib.request
from datetime import datetime, timedelta, timezone

USERNAME = "AbdullahMahiOfficial"
TOKEN = os.environ.get("GITHUB_TOKEN")

# যে রিপোজিটরিগুলো প্রজেক্ট টেবিলে দেখাতে চান না
IGNORED_REPOS = {
    USERNAME.lower(),
    "portfolio-2.2",
    "updateportfoliosite",
}

# চাইলে এখানে কোনো রিপোর জন্য নিজের পছন্দমতো টাইটেল লিখে দিতে পারেন
# উদাহরণ: "repo-name": "আপনার পছন্দের প্রফেশনাল নাম"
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
    # ১. যদি CUSTOM_TITLES-এ আপনি নাম লিখে রাখেন, সেটি দেখাবে
    if name_lower in CUSTOM_TITLES:
        return CUSTOM_TITLES[name_lower]

    # ২. না থাকলে রিপোর About -> Description ব্যবহার করবে
    desc = (repo.get("description") or "").strip()
    if desc and len(desc) <= 95:
        return desc

    # ৩. তাও না থাকলে রিপোর নামের হাইফেন/আন্ডারস্কোর সরিয়ে প্রফেশনাল নাম বানাবে
    words = re.sub(r"[-_]+", " ", repo["name"]).strip().split()
    return " ".join(ACRONYMS.get(w.lower(), w.capitalize()) for w in words)


def build_table(repos):
    visible = [
        r for r in repos
        if not r.get("private") and r["name"].lower() not in IGNORED_REPOS
    ]
    if not visible:
        return 0, "_No public projects available yet._"

    lines = [
        "| # | Project Title | Year | Status |",
        "|:-:|:---|:---:|:---:|",
    ]
    for idx, repo in enumerate(visible, start=1):
        num = f"{idx:02d}"
        title = format_title(repo)
        year = (repo.get("pushed_at") or repo.get("updated_at") or "")[:4]
        lines.append(f"| {num} | **[{title}]({repo['html_url']})** | {year} | 🟢 Live |")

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

    # প্রতিদিনের বাংলাদেশ সময় অনুযায়ী তারিখ (স্বয়ংক্রিয়ভাবে বদলাবে)
    dhaka_date = datetime.now(timezone(timedelta(hours=6))).strftime("%d %b %Y")
    stats_md = f"**Total Public Projects:** `{total_count}` · **Last Updated:** `{dhaka_date}`"

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    readme = replace_block(readme, "<!-- STATS_START -->", "<!-- STATS_END -->", stats_md)
    readme = replace_block(readme, "<!-- REPOS_START -->", "<!-- REPOS_END -->", table_md)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
