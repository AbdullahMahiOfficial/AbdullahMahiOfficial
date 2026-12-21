import html
import json
import os
import re
import textwrap
import urllib.request
from pathlib import Path

USERNAME = "AbdullahMahiOfficial"
TOKEN = os.environ.get("GITHUB_TOKEN")
SVG_PATH = Path("assets/projects.svg")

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


def fetch_public_repos() -> list[dict]:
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

    return repos


def format_title(repo: dict) -> str:
    name_lower = repo["name"].lower()
    if name_lower in CUSTOM_TITLES:
        return CUSTOM_TITLES[name_lower]

    desc = (repo.get("description") or "").strip()
    if desc and len(desc) <= 95:
        return desc

    words = re.sub(r"[-_]+", " ", repo["name"]).strip().split()
    return " ".join(ACRONYMS.get(w.lower(), w.capitalize()) for w in words)


def build_svg(visible_repos: list[dict]) -> str:
    width = 1200
    header_h = 62
    single_row_h = 68
    double_row_h = 88

    col_title_x = 30
    col_year_line = 880
    col_status_line = 1030
    col_year_x = 955
    col_status_x = 1115

    prepared = []
    for repo in visible_repos:
        raw_title = format_title(repo)
        lines = textwrap.wrap(raw_title, width=58)[:2]
        row_h = double_row_h if len(lines) > 1 else single_row_h
        ts = repo.get("pushed_at") or repo.get("updated_at") or ""
        year = ts[:4] if len(ts) >= 4 else "—"
        prepared.append((lines, repo["html_url"], year, row_h))

    total_body_h = sum(item[3] for item in prepared) if prepared else single_row_h
    height = header_h + total_body_h + 2

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {width} {height}" role="img" aria-label="Production Projects">',
        "  <style>",
        "    .bg { fill: #0d1117; stroke: #30363d; stroke-width: 1.5; }",
        "    .hdr { fill: #161b22; }",
        "    .line { stroke: #21262d; stroke-width: 1.2; }",
        "    .th { fill: #e6edf3; font: 700 22px -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif; }",
        "    .title { fill: #58a6ff; font: 600 21px -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif; }",
        "    .meta { fill: #c9d1d9; font: 600 20px -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif; }",
        "    .live { fill: #3fb950; font: 600 20px -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif; }",
        "    .dot { fill: #3fb950; }",
        "  </style>",
        f'  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="10" class="bg"/>',
        f'  <rect x="1" y="1" width="{width - 2}" height="{header_h}" rx="10" class="hdr"/>',
        f'  <line x1="1" y1="{header_h}" x2="{width - 1}" y2="{header_h}" class="line"/>',
        f'  <line x1="{col_year_line}" y1="1" x2="{col_year_line}" y2="{height - 1}" class="line"/>',
        f'  <line x1="{col_status_line}" y1="1" x2="{col_status_line}" y2="{height - 1}" class="line"/>',
        f'  <text x="{col_title_x}" y="40" class="th">Project Title</text>',
        f'  <text x="{col_year_x}" y="40" text-anchor="middle" class="th">Year</text>',
        f'  <text x="{col_status_x}" y="40" text-anchor="middle" class="th">Status</text>',
    ]

    if not prepared:
        y_mid = header_h + (single_row_h / 2) + 7
        parts.append(f'  <text x="{col_title_x}" y="{y_mid}" class="meta">No public projects available yet.</text>')
    else:
        y_top = header_h
        for i, (lines, url, year, row_h) in enumerate(prepared):
            safe_url = html.escape(url, quote=True)
            y_mid = y_top + (row_h / 2) + 7

            if i > 0:
                parts.append(f'  <line x1="1" y1="{y_top}" x2="{width - 1}" y2="{y_top}" class="line"/>')

            if len(lines) == 1:
                parts.extend([
                    f'  <a href="{safe_url}">',
                    f'    <text x="{col_title_x}" y="{y_mid}" class="title">{html.escape(lines[0])}</text>',
                    "  </a>",
                ])
            else:
                y_line1 = y_top + 34
                y_line2 = y_top + 64
                parts.extend([
                    f'  <a href="{safe_url}">',
                    f'    <text x="{col_title_x}" y="{y_line1}" class="title">{html.escape(lines[0])}</text>',
                    f'    <text x="{col_title_x}" y="{y_line2}" class="title">{html.escape(lines[1])}</text>',
                    "  </a>",
                ])

            parts.extend([
                f'  <text x="{col_year_x}" y="{y_mid}" text-anchor="middle" class="meta">{year}</text>',
                f'  <circle cx="{col_status_x - 32}" cy="{y_mid - 7}" r="6" class="dot"/>',
                f'  <text x="{col_status_x + 8}" y="{y_mid}" text-anchor="middle" class="live">Live</text>',
            ])
            y_top += row_h

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def replace_block(content: str, start_marker: str, end_marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"({re.escape(start_marker)})(.*?)({re.escape(end_marker)})",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Markers not found: {start_marker} .. {end_marker}")
    return pattern.sub(rf"\1\n{replacement}\n\3", content, count=1)


def main() -> None:
    repos = fetch_public_repos()
    visible = [
        r for r in repos
        if not r.get("private") and r["name"].lower() not in IGNORED_REPOS
    ]

    SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
    SVG_PATH.write_text(build_svg(visible), encoding="utf-8")

    table_md = '<img src="assets/projects.svg" width="100%" alt="Production Projects" />'

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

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
