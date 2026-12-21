import json
import os
import re
import urllib.request
from datetime import datetime, timedelta, timezone

USERNAME = "AbdullahMahiOfficial"
TOKEN = os.environ.get("GITHUB_TOKEN")

# যে রিপোজিটরিগুলো প্রজেক্ট টেবিলে দেখাতে চান না (যেমন প্রোফাইল রেপো বা পার্সোনাল সাইট)
IGNORED_REPOS = {
    USERNAME.lower(),
    "portfolio-2.2",
    "updateportfoliosite",
}

# হাইফেন থেকে স্পেস করার পর যে শব্দগুলো সঠিকভাবে বড় হাতের বা ফরম্যাটেড থাকা উচিত
ACRONYMS = {
    "aks": "AKS",
    "k8s": "K8s",
    "ha": "HA",
    "hpa": "HPA",
    "ci": "CI",
    "cd": "CD",
    "iac": "IaC",
    "dr": "DR",
    "api": "API",
    "sql": "SQL",
    "postgresql": "PostgreSQL",
    "mysql": "MySQL",
    "gpu": "GPU",
    "cpu": "CPU",
    "llm": "LLM",
    "vllm": "vLLM",
    "keda": "KEDA",
    "dcgm": "DCGM",
    "ebpf": "eBPF",
    "opa": "OPA",
    "gitops": "GitOps",
    "devsecops": "DevSecOps",
    "devops": "DevOps",
    "sre": "SRE",
    "finops": "FinOps",
    "aws": "AWS",
    "gcp": "GCP",
    "acr": "ACR",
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
    # About -> Description দেওয়া থাকলে সেটিই ব্যবহার করবে
    desc = (repo.get("description") or "").strip()
    if desc and len(desc) <= 95:
        return desc

    # Description না থাকলে রিপোজিটরির নাম থেকে হাইফেন/আন্ডারস্কোর সরিয়ে প্রফেশনাল টাইটেল বানাবে
    raw = re.sub(r"[-_]+", " ", repo["name"]).strip()
    words = raw.split()
    formatted = []
    for w in words:
        lower = w.lower()
        if lower in ACRONYMS:
            formatted.append(ACRONYMS[lower])
        else:
            formatted.append(w.capitalize())
    return " ".join(formatted)


def format_stack(repo):
    topics = repo.get("topics") or []
    lang = repo.get("language")
    tags = []

    for t in topics[:4]:
        lower = t.lower()
        if lower in ACRONYMS:
            tags.append(f"`{ACRONYMS[lower]}`")
        else:
            tags.append(f"`{t.replace('-', ' ').title()}`")

    if lang and lang.lower() not in [t.lower() for t in topics]:
        tags.append(f"`{lang}`")

    return " · ".join(tags[:5]) if tags else "`Cloud / DevOps`"


def build_table(repos):
    visible = [
        r for r in repos
        if not r.get("private") and r["name"].lower() not in IGNORED_REPOS
    ]

    if not visible:
        return 0, "_No public projects available yet._"

    lines = [
        "| # | Project Title | Core Stack | Last Updated | Status |",
        "|:-:|:---|:---|:---:|:---:|",
    ]

    for idx, repo in enumerate(visible, start=1):
        num = f"{idx:02d}"
        title = format_title(repo)
        title_cell = f"**[{title}]({repo['html_url']})**"
        stack_cell = format_stack(repo)
        updated = (repo.get("pushed_at") or repo.get("updated_at") or "")[:10]
        status_cell = "🟢 Live"
        lines.append(f"| {num} | {title_cell} | {stack_cell} | {updated} | {status_cell} |")

    return len(visible), "\n".join(lines)


def replace_block(content, start_marker, end_marker, replacement):
    pattern = re.compile(
        rf"({re.escape(start_marker)})(.*?)({re.escape(end_marker)})",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Markers not found: {start_marker} .. {end_marker}")
    return pattern.sub(
        lambda match: f"{match.group(1)}\n{replacement}\n{match.group(3)}",
        content,
        count=1,
    )


def main():
    repos = fetch_public_repos()
    total_count, table_md = build_table(repos)

    dhaka_date = datetime.now(timezone(timedelta(hours=6))).strftime("%d %b %Y")
    stats_md = f"**Total Public Projects:** `{total_count}` · **Last Updated:** `{dhaka_date}`"

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    stats_markers = ("<!-- STATS_START -->", "<!-- STATS_END -->")
    repos_markers = ("<!-- REPOS_START -->", "<!-- REPOS_END -->")
    date_markers = ("<!-- DATE_START -->", "<!-- DATE_END -->")
    extra_markers = ("<!-- EXTRA_START -->", "<!-- EXTRA_END -->")

    if all(marker in readme for marker in (*stats_markers, *repos_markers)):
        readme = replace_block(readme, *stats_markers, stats_md)
        readme = replace_block(readme, *repos_markers, table_md)
    elif all(marker in readme for marker in (*date_markers, *extra_markers)):
        date_md = f"<sub>🔄 Auto-Synced: {dhaka_date}</sub>"
        readme = replace_block(readme, *date_markers, date_md)
        readme = replace_block(readme, *extra_markers, table_md)
    else:
        raise ValueError("README does not contain a supported set of update markers")

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
