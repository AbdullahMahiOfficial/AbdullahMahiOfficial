import html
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
        return '<p align="center"><em>No public projects available yet.</em></p>'

    rows = [
        "<table>",
        "  <thead>",
        "    <tr>",
        '      <th align="left">Project Title</th>',
        '      <th align="center">Year</th>',
        '      <th align="center">Status</th>',
        "    </tr>",
        "  </thead>",
        "  <tbody>",
    ]

    for repo in visible:
        safe_title = html.escape(format_title(repo))
        year = (repo.get("pushed_at") or repo.get("updated_at") or "")[:4]
        rows.extend([
            "    <tr>",
            f'      <td><a href="{repo["html_url"]}"><strong>{safe_title}</strong></a></td>',
            f'      <td align="center">{year}</td>',
            '      <td align="center">🟢 Live</td>',
            "    </tr>",
        ])

    rows.extend([
        "  </tbody>",
        "</table>",
    ])
    return "\n".join(rows)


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
    table_md = build_table(repos)

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    # পুরনো STATS ব্লক থাকলে তাও মুছে ফেলবে
    readme = re.sub(
        r"<!-- STATS_START -->.*?<!-- STATS_END -->\s*",
        "",
        readme,
        flags=re.DOTALL,
    )
    readme = replace_block(readme, "<!-- REPOS_START -->", "<!-- REPOS_END -->", table_md)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
