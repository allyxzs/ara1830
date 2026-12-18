"""Core: museum day scheduling (pure, testable)."""


def demo_input():
    return {
        "start_hour": 9,
        "museums": [
            {"name": "History Museum", "open": 9, "close": 18, "visit_min": 150,
             "travel_min": 0, "ticket": 20, "timed": True},
            {"name": "Modern Art Gallery", "open": 10, "close": 20, "visit_min": 120,
             "travel_min": 25, "ticket": 18, "timed": False},
            {"name": "Science Museum", "open": 9.5, "close": 17.5, "visit_min": 120,
             "travel_min": 20, "ticket": 14, "timed": True},
        ],
    }


def fmt_hour(h):
    total = int(round(h * 60))
    return f"{total // 60}:{total % 60:02d}"


def plan(data):
    t = float(data.get("start_hour", 9))
    rows, warnings = [], []
    total_ticket = wait_total = visit_min_total = 0.0
    ok = missed = 0
    any_timed = tight = False
    for m in data.get("museums", []):
        t += float(m.get("travel_min", 0)) / 60
        entry = max(t, float(m["open"]))
        wait = entry - t
        wait_total += wait * 60
        exit_h = entry + float(m["visit_min"]) / 60
        visit_min_total += float(m["visit_min"])
        total_ticket += float(m.get("ticket", 0))
        any_timed = any_timed or bool(m.get("timed"))
        if exit_h > float(m["close"]):
            missed += 1
            rows.append([m["name"], fmt_hour(entry), fmt_hour(exit_h) + " ✗",
                         float(m.get("ticket", 0)), round(wait * 60)])
        else:
            ok += 1
            if float(m["close"]) - exit_h < 0.25:
                tight = True
            rows.append([m["name"], fmt_hour(entry), fmt_hour(exit_h),
                         float(m.get("ticket", 0)), round(wait * 60)])
        t = exit_h
    if missed:
        warnings.append("missed_close")
    if wait_total > 45:
        warnings.append("long_wait")
    if any_timed:
        warnings.append("timed_ticket")
    if tight:
        warnings.append("tight")
    visit_hours = round(visit_min_total / 60, 2)
    if missed or visit_hours > 8:
        verdict = "overpacked"
    elif visit_hours > 5:
        verdict = "full"
    else:
        verdict = "relaxed"
    return {
        "stats": {
            "total_ticket": round(total_ticket, 2), "museums_ok": ok, "missed": missed,
            "finish": round(t, 2), "wait_min": round(wait_total),
            "visit_hours": visit_hours,
        },
        "verdict": verdict, "warnings": warnings, "rows": rows,
    }


def grafico_svg():
    """Deterministic timeline chart of the demo day."""
    data = demo_input()
    result = plan(data)
    bars = []
    t = float(data["start_hour"])
    for i, m in enumerate(data["museums"]):
        t += float(m["travel_min"]) / 60
        entry = max(t, float(m["open"]))
        x = 230 + (entry - 8) * 52
        w = float(m["visit_min"]) / 60 * 52
        y = 92 + i * 64
        color = "#d6c48f" if i % 2 == 0 else "#a78bfa"
        bars.append(
            f'<text x="40" y="{y + 22}" fill="#cbd5e1" font-size="17">{m["name"]}</text>'
            f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="32" rx="9" fill="{color}"/>'
            f'<text x="{x + w + 10:.0f}" y="{y + 22}" fill="#eef4ff" font-size="16" '
            f'font-weight="700">{fmt_hour(entry)}-{fmt_hour(entry + float(m["visit_min"]) / 60)}</text>')
        t = entry + float(m["visit_min"]) / 60
    _ = result
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 360">'
        '<rect width="900" height="360" rx="24" fill="#0a1020"/>'
        '<text x="40" y="52" fill="#eef4ff" font-size="26" font-weight="800" '
        'font-family="sans-serif">ARA 1830 — demo museum timeline</text>'
        '<g font-family="sans-serif">' + "".join(bars) + "</g></svg>\n")


def demo_text():
    r = plan(demo_input())
    lines = ["ARA 1830 — Museum Day Planner (demo, 2026-12-18)"]
    for row in r["rows"]:
        lines.append(f"- {row[0]:22s} {row[1]}-{row[2]}  ticket {row[3]:.0f}")
    s = r["stats"]
    lines.append(f"{s['museums_ok']} museums · tickets {s['total_ticket']:.0f} · "
                 f"finish {fmt_hour(s['finish'])} · visit {s['visit_hours']} h")
    return "\n".join(lines)
