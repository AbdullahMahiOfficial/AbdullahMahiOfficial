def build_table(repos):
    visible = [
        r for r in repos
        if not r.get("private") and r["name"].lower() not in IGNORED_REPOS
    ]
    if not visible:
        return 0, '<p align="center"><em>No public projects available yet.</em></p>'

    # GitHub-এ টেবিল ফুল-উইডথ রাখার জন্য হেডারে অদৃশ্য স্পেসিং (width lock)
    title_pad = "&nbsp;" * 68
    year_pad = "&nbsp;" * 6
    status_pad = "&nbsp;" * 6

    lines = [
        f"| Project Title {title_pad} | {year_pad}Year{year_pad} | {status_pad}Status{status_pad} |",
        "|:---|:---:|:---:|",
    ]

    for repo in visible:
        title = format_title(repo)
        year = (repo.get("pushed_at") or repo.get("updated_at") or "")[:4]
        lines.append(
            f"| **[{title}]({repo['html_url']})** | {year} | 🟢 Live |"
        )

    return len(visible), "\n".join(lines)
