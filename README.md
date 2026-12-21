# 1. Go to your profile repo folder
cd "$HOME\AbdullahMahiOfficial"   # change if your local folder is elsewhere
git checkout main
git pull origin main

# 2. Ensure folders exist
New-Item -ItemType Directory -Force -Path "scripts", ".github\workflows" | Out-Null

# 3. Write README.md (with existing public repos populated immediately)
@'
<div align="center">

# Abdullah Al Mamun

### **Cloud, DevOps & SRE Engineer | Azure • Kubernetes • Terraform • Hybrid Infrastructure**

*Designing production-grade, resilient, and cost-efficient cloud architectures and automated delivery pipelines.*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/abdullahmahiofficial/)
[![Portfolio](https://img.shields.io/badge/Portfolio-FF6B6B?style=for-the-badge&logo=firefox&logoColor=white)](https://abdullahmahiofficial.com/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AbdullahMahiOfficial)

</div>

---

## 🏗️ Production Projects & Engineering Portfolio

<!-- STATS_START -->
**Total Public Projects:** `3` · **Last Updated:** `22 Dec 2026`
<!-- STATS_END -->

<!-- REPOS_START -->
| # | Project Title | Core Stack | Last Updated | Status |
|:-:|:---|:---|:---:|:---:|
| 01 | **[AKS PostgreSQL 16 HA Cluster with Patroni & pgBackRest](https://github.com/AbdullahMahiOfficial/aks-postgresql-ha-patroni)** | `AKS` · `Terraform` · `Patroni` · `pgBackRest` · `HCL` | 2026 | 🟢 Live |
| 02 | **[Kubernetes Microservices HPA Autoscaling](https://github.com/AbdullahMahiOfficial/k8s-microservices-hpa-autoscaling)** | `Kubernetes` · `HPA` · `Metrics Server` · `Shell` | 2025 | 🟢 Live |
| 03 | **[Portfolio 1.1](https://github.com/AbdullahMahiOfficial/Portfolio-1.1)** | `TypeScript` | 2026 | 🟢 Live |
<!-- REPOS_END -->

---

## 🛠️ Core Technical Stack

### ☁️ Cloud Platforms
<div align="center">

![Microsoft Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoft-azure&logoColor=white)
![Amazon AWS](https://img.shields.io/badge/AWS-FF9900?style=for-the-badge&logo=amazon-aws&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white)
![Huawei Cloud](https://img.shields.io/badge/Huawei_Cloud-FF0000?style=for-the-badge&logo=huawei&logoColor=white)

</div>

### 🐳 Containers, Orchestration & Observability
<div align="center">

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)

</div>

### 🔄 IaC, GitOps & CI/CD
<div align="center">

![Terraform](https://img.shields.io/badge/Terraform-623CE4?style=for-the-badge&logo=terraform&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)
![GitLab CI](https://img.shields.io/badge/GitLab_CI-FCA121?style=for-the-badge&logo=gitlab&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=for-the-badge&logo=ansible&logoColor=white)

</div>

### 💾 Databases & Hybrid Identity
<div align="center">

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Microsoft 365](https://img.shields.io/badge/Microsoft_365-0078D4?style=for-the-badge&logo=microsoft-365&logoColor=white)
![Entra ID](https://img.shields.io/badge/Entra_ID-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)
![Active Directory](https://img.shields.io/badge/Active_Directory-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)

</div>

### 🖥️ OS & Scripting
<div align="center">

![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Windows Server](https://img.shields.io/badge/Windows_Server-0078D4?style=for-the-badge&logo=windows&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

</div>

---

<div align="center">

### 🌟 Open to Senior Cloud, DevOps & SRE Opportunities

**[LinkedIn](https://www.linkedin.com/in/abdullahmahiofficial/) · [Portfolio](https://abdullahmahiofficial.com/) · [All Repositories](https://github.com/AbdullahMahiOfficial?tab=repositories)**

</div>
'@ | Set-Content -Path "README.md" -Encoding UTF8

# 4. Write scripts/update_readme.py
@'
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
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "github-profile-sync"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

def format_title(repo):
    desc = (repo.get("description") or "").strip()
    if desc and len(desc) <= 95:
        return desc
    words = re.sub(r"[-_]+", " ", repo["name"]).strip().split()
    return " ".join(ACRONYMS.get(w.lower(), w.capitalize()) for w in words)

def format_stack(repo):
    topics = repo.get("topics") or []
    lang = repo.get("language")
    tags = [f"`{ACRONYMS.get(t.lower(), t.replace('-', ' ').title())}`" for t in topics[:4]]
    if lang and lang.lower() not in [t.lower() for t in topics]:
        tags.append(f"`{lang}`")
    return " · ".join(tags[:5]) if tags else "`Cloud / DevOps`"

def build_table(repos):
    visible = [r for r in repos if not r.get("private") and r["name"].lower() not in IGNORED_REPOS]
    if not visible:
        return 0, "_No public projects available yet._"
    lines = [
        "| # | Project Title | Core Stack | Last Updated | Status |",
        "|:-:|:---|:---|:---:|:---:|",
    ]
    for idx, repo in enumerate(visible, start=1):
        num = f"{idx:02d}"
        title = format_title(repo)
        stack = format_stack(repo)
        updated = (repo.get("pushed_at") or repo.get("updated_at") or "")[:10]
        lines.append(f"| {num} | **[{title}]({repo['html_url']})** | {stack} | {updated} | 🟢 Live |")
    return len(visible), "\n".join(lines)

def replace_block(content, start_marker, end_marker, replacement):
    pattern = re.compile(rf"({re.escape(start_marker)})(.*?)({re.escape(end_marker)})", re.DOTALL)
    if not pattern.search(content):
        raise ValueError(f"Markers not found: {start_marker} .. {end_marker}")
    return pattern.sub(rf"\1\n{replacement}\n\3", content, count=1)

def main():
    repos = fetch_public_repos()
    total_count, table_md = build_table(repos)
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
'@ | Set-Content -Path "scripts\update_readme.py" -Encoding UTF8

# 5. Write .github/workflows/update-profile.yml
@'
name: Sync Profile Projects

on:
  schedule:
    - cron: "0 */6 * * *"
  workflow_dispatch:
  push:
    branches: [main]
    paths:
      - "scripts/update_readme.py"
      - ".github/workflows/update-profile.yml"

permissions:
  contents: write

jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Update README
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: python scripts/update_readme.py
      - name: Commit and push changes
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add README.md
          git diff --cached --quiet || (git commit -m "chore: update profile projects table" && git push)
'@ | Set-Content -Path ".github\workflows\update-profile.yml" -Encoding UTF8

# 6. Test script locally (optional, verifies GitHub API sync before pushing)
python scripts\update_readme.py

# 7. Commit and push
git add README.md scripts\update_readme.py .github\workflows\update-profile.yml
git commit -m "feat: sync public repositories in profile README"
git push origin main
