def build_table(repos):
    visible = [
        r for r in repos
        if not r.get("private") and r["name"].lower() not in IGNORED_REPOS
    ]
    if not visible:
        return 0, "_No public projects available yet._"

    rows = [
        '<table width="100%">',
        "  <thead>",
        "    <tr>",
        '      <th align="center" width="6%">#</th>',
        '      <th align="left" width="68%">Project Title</th>',
        '      <th align="center" width="12%">Year</th>',
        '      <th align="center" width="14%">Status</th>',
        "    </tr>",
        "  </thead>",
        "  <tbody>",
    ]

    for idx, repo in enumerate(visible, start=1):
        num = f"{idx:02d}"
        title = format_title(repo)
        year = (repo.get("pushed_at") or repo.get("updated_at") or "")[:4]
        rows.extend([
            "    <tr>",
            f'      <td align="center">{num}</td>',
            f'      <td><a href="{repo["html_url"]}"><strong>{title}</strong></a></td>',
            f'      <td align="center">{year}</td>',
            '      <td align="center">🟢 Live</td>',
            "    </tr>",
        ])

    rows.extend([
        "  </tbody>",
        "</table>",
    ])

    return len(visible), "\n".join(rows)
