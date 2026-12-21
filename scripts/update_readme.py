import os
import re
import json
import urllib.request
from datetime import datetime, timezone, timedelta

USERNAME = "AbdullahMahiOfficial"
TOKEN = os.environ.get("GITHUB_TOKEN")

CORE_PROJECTS = [
    {
        "num": "01",
        "title": "End-to-End DevSecOps & GitOps Automation Platform on Kubernetes",
        "keywords": ["devsecops", "gitops-automation", "gitops-k8s"],
        "default_stack": "`Kubernetes` · `GitOps` · `Trivy` · `SonarQube`",
        "fallback_status": "🟡 Uploading Soon",
    },
    {
        "num": "02",
        "title": "High-Availability PostgreSQL 16 Cluster on AKS",
        "keywords": ["pg-ha-aks"],
        "default_stack": "`Terraform` · `AKS` · `Patroni` · `pgBackRest`",
        "fallback_status": "⚪ Planned",
    },
    {
        "num": "03",
        "title": "Kubernetes Autoscaling Optimization for Microservices",
        "keywords": ["kubernetes-autoscaling", "autoscaling"],
        "default_stack": "`Kubernetes` · `HPA` · `Shell` · `Microservices`",
        "fallback_status": "⚪ Planned",
    },
]

GPU_PROJECTS = [
    {"num": "01", "title": "Zero-Scale AI Gateway (vLLM + KEDA)", "keywords": ["zero-scale-ai", "vllm", "keda"], "default_stack": "Serverless GPU inference & scale-to-zero FinOps", "fallback_status": "🟡 In Progress"},
    {"num": "02", "title": "Self-Healing GPU Cluster (DCGM + Auto-Evac)", "keywords": ["self-healing-gpu", "dcgm"], "default_stack": "Automated hardware failure detection & node draining", "fallback_status": "⚪ Planned"},
    {"num": "03", "title": "GitOps LLM Fine-Tuning Pipeline (Argo)", "keywords": ["llm-fine-tuning", "argo-llm", "fine-tuning"], "default_stack": "Automated MLOps & zero-downtime model rollout", "fallback_status": "⚪ Planned"},
    {"num": "04", "title": "FinOps & Carbon Footprint Dashboard (OpenCost)", "keywords": ["opencost", "finops-gpu", "carbon-footprint"], "default_stack": "Real-time GPU cost & ESG/CO₂ tracking per workload", "fallback_status": "⚪ Planned"},
    {"num": "05", "title": "Zero-Trust Microservices with eBPF & Cilium", "keywords": ["cilium", "ebpf", "zero-trust"], "default_stack": "Kernel-level networking, mTLS & pod security", "fallback_status": "⚪ Planned"},
    {"num": "06", "title": "High-Throughput Data Engineering for AI (Alluxio)", "keywords": ["alluxio", "gpu-caching"], "default_stack": "Distributed GPU caching to eliminate data bottlenecks", "fallback_status": "⚪ Planned"},
    {"num": "07", "title": "GitOps Governance & Policy-As-Code (OPA / Kyverno)", "keywords": ["kyverno", "opa", "policy-as-code"], "default_stack": "Automated security & compliance guardrails", "fallback_status": "⚪ Planned"},
    {"num": "08", "title": "Multi-Region Active-Active DR Architecture", "keywords": ["multi-region", "active-active-dr"], "default_stack": "Global traffic routing & zero-downtime failover", "fallback_status": "⚪ Planned"},
    {"num": "09", "title": "Chaos Engineering & Litmus Chaos Playground", "keywords": ["litmus", "chaos-engineering"], "default_stack": "Automated fault injection & resilience validation", "fallback_status": "⚪ Planned"},
    {"num": "10", "title": "Event-Driven Microservices with Apache Kafka", "keywords": ["kafka", "event-driven"], "default_stack": "High-throughput asynchronous streaming pipeline", "fallback_status": "⚪ Planned"},
]


def fetch_repos():
    url = f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=public"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-updater"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def find_repo(repos, keywords):
    for repo in repos:
        name = repo["name"].lower()
        for kw in keywords:
            if kw in name:
                return repo
    return None


def build_stack(repo, default_stack):
    topics = repo.get("topics") or []
    lang = repo.get("language")
    items = [f"`{t}`" for t in topics[:4]]
    if not items and lang:
        items.append(f"`{lang}`")
    return " · ".join(items) if items else default_stack


def build_table(projects, repos, col2_header, col3_header):
    lines = [
        f"| # | {col2_header} | {col3_header} | Status |",
        "|:-:|:---|:---|:---:|",
    ]
    for p in projects:
        repo = find_repo(repos, p["keywords"])
        if repo:
            title_cell = f"**[{p['title']}]({repo['html_url']})**"
            stack_cell = build_stack(repo, p["default_stack"])
            status_cell = "🟢 Live"
        else:
            title_cell = f"**{p['title']}**"
            stack_cell = p["default_stack"]
            status_cell = p["fallback_status"]
        lines.append(f"| {p['num']} | {title_cell} | {stack_cell} | {status_cell} |")
    return "\n".join(lines)


def replace_section(content, start_marker, end_marker, replacement):
    pattern = re.compile(rf"({re.escape(start_marker)})(.*?)({re.escape(end_marker)})", re.DOTALL)
    return pattern.sub(rf"\1\n{replacement}\n\3", content)


def main():
    repos = fetch_repos()
    dhaka_time = datetime.now(timezone(timedelta(hours=6))).strftime("%d %b %Y, %I:%M %p BST")
    date_line = f"<sub>🔄 Auto-Synced: **{dhaka_time}** · Live Status powered by GitHub Actions</sub>"

    core_table = build_table(CORE_PROJECTS, repos, "Project Title", "Core Stack")
    gpu_table = build_table(GPU_PROJECTS, repos, "Project Name", "Core Focus / Stack")

    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    readme = replace_section(readme, "<!-- DATE_START -->", "<!-- DATE_END -->", date_line)
    readme = replace_section(readme, "<!-- CORE_START -->", "<!-- CORE_END -->", core_table)
    readme = replace_section(readme, "<!-- GPU_START -->", "<!-- GPU_END -->", gpu_table)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
