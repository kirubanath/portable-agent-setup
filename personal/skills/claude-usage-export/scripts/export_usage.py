#!/usr/bin/env python3
"""Export a month (or a custom date range) of Claude Code and Codex usage from ccusage on this machine.

Writes, in the output folder:
  claude-YYYY-MM.json, codex-YYYY-MM.json   ccusage's own daily reports, unchanged
  usage-YYYY-MM.json                        checked summary of both tools and their combined total
  claude-YYYY-MM.png, codex-YYYY-MM.png     one shareable card per tool
  usage-YYYY-MM.png                         both tools on one card
"""
import argparse
import calendar
from datetime import date, datetime, timedelta
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from zoneinfo import ZoneInfo

NAMES = {"claude": "Claude Code", "codex": "Codex"}
COLORS = {"claude": ("#AF482D", "#79311F"), "codex": ("#2F6E6A", "#1C4643")}
BG, INK, MUTED, FAINT, HATCH, HATCH_BG = "#FAF8F3", "#282B26", "#60645C", "#DBDDD4", "#D2D5CC", "#F0F0E9"
W, S = 1600, 2
WORKSPACE = Path(__file__).resolve().parents[3]


def check(condition, message):
    if not condition:
        raise SystemExit("Export failed: " + message)


def month_period(month, zone, today):
    month = month or today.strftime("%Y-%m")
    check(re.fullmatch(r"\d{4}-\d{2}", month), "--month must be YYYY-MM")
    start = date.fromisoformat(month + "-01")
    check(start <= today, "that month has not started")
    last = date(start.year, start.month, calendar.monthrange(start.year, start.month)[1])
    return start, min(last, today), last > today


def period(month, since, until, today):
    """(start, end, partial, tag). A month runs to today; --since/--until gives an exact range."""
    if not (since or until):
        start, end, partial = month_period(month, None, today)
        return start, end, partial, f"{start:%Y-%m}"
    check(not month, "use --month, or --since/--until, not both")
    check(since, "--until needs --since")
    end = until or today
    check(since <= end <= today, "the range must start on or before its end, and end no later than today")
    return since, end, False, f"{since:%Y-%m-%d}_to_{end:%Y-%m-%d}"


def days_between(start, end):
    return [start + timedelta(n) for n in range((end - start).days + 1)]


def ccusage(tool, start, end, zone):
    with tempfile.TemporaryDirectory() as tmp:
        config = Path(tmp) / "config.json"
        config.write_text("{}\n")  # an empty config keeps auto-discovered project or date defaults out
        # A plain SSH shell on a remote machine has no ~/.local/bin on its PATH, where ccusage is installed.
        program = shutil.which("ccusage") or next((p for p in (Path.home() / ".local/bin/ccusage", Path("/opt/homebrew/bin/ccusage"))
                                                    if p.is_file()), None)
        check(program, "ccusage is not installed (npm install -g ccusage)")
        args = [str(program), tool, "daily", "--config", str(config), "--since", f"{start:%Y%m%d}",
                "--until", f"{end:%Y%m%d}", "--timezone", zone, "--json"] + (["--breakdown"] if tool == "claude" else [])
        result = subprocess.run(args, capture_output=True, text=True, timeout=600)
    check(result.returncode == 0, f"ccusage {tool} daily failed; is ccusage installed (npm install -g ccusage)?")
    return json.loads(result.stdout)


def tokens_of(row):
    return row["inputTokens"] + row["outputTokens"] + row.get("cacheCreationTokens", 0) + row["cacheReadTokens"]


def normalize(tool, raw):
    """ccusage rows to one shape for both tools, checking every total along the way."""
    days = []
    for r in raw["daily"]:
        if tool == "claude":
            models = {m["modelName"]: {"tokens": tokens_of(m), "cost": m["cost"]} for m in r["modelBreakdowns"]}
            cost = r["totalCost"]
            check(math.isclose(sum(m["cost"] for m in models.values()), cost, abs_tol=0.01), f"{r['date']} model costs")
        else:  # ccusage prices Codex per day, not per model
            models = {n: {"tokens": m["totalTokens"], "cost": None, "fallbackPrice": m.get("isFallback", False)}
                      for n, m in r["models"].items()}
            cost = r["costUSD"]
        row = {"date": r["date"], "input": r["inputTokens"], "output": r["outputTokens"],
               "cacheWrite": r.get("cacheCreationTokens", 0), "cacheRead": r["cacheReadTokens"],
               "reasoning": r.get("reasoningOutputTokens") if tool == "codex" else None,
               "total": r["totalTokens"], "cost": cost, "models": models}
        check(tokens_of(r) == row["total"], f"{tool} {r['date']}: token types do not add up")
        check(sum(m["tokens"] for m in models.values()) == row["total"], f"{tool} {r['date']}: model tokens do not add up")
        days.append(row)
    totals = raw["totals"]
    check(sum(d["total"] for d in days) == totals["totalTokens"], f"{tool}: daily tokens do not match the total")
    check(math.isclose(sum(d["cost"] for d in days), totals.get("totalCost", totals.get("costUSD")), abs_tol=0.01),
          f"{tool}: daily cost does not match the total")
    return days


def summarize(tool, days, start, end):
    keys = ("input", "output", "cacheWrite", "cacheRead", "total")
    models = {}
    for d in days:
        for name, m in d["models"].items():
            agg = models.setdefault(name, {"model": name, "tokens": 0, "cost": 0.0 if m["cost"] is not None else None,
                                           "fallbackPrice": False})
            agg["tokens"] += m["tokens"]
            if m["cost"] is not None:
                agg["cost"] += m["cost"]
            agg["fallbackPrice"] |= m.get("fallbackPrice", False)
    seen = {d["date"] for d in days}
    return {"tool": NAMES[tool], "startDate": start.isoformat(), "endDate": end.isoformat(),
            "totalTokens": sum(d["total"] for d in days), "costUSD": round(sum(d["cost"] for d in days), 2),
            "tokens": {k: sum(d[k] for d in days) for k in keys[:-1]}
            | ({"reasoningInOutput": sum(d["reasoning"] or 0 for d in days)} if tool == "codex" else {}),
            "daysWithUsage": len(days),
            "datesWithoutUsage": [d.isoformat() for d in days_between(start, end) if d.isoformat() not in seen],
            "models": sorted(models.values(), key=lambda m: -m["tokens"]), "daily": days}


def build(raw_claude, raw_codex, start, end, partial, zone, codex_until, generated, tag=None):
    claude = summarize("claude", normalize("claude", raw_claude), start, end)
    codex_days = normalize("codex", raw_codex)
    codex_end = min(end, codex_until) if codex_until else end
    kept = [d for d in codex_days if d["date"] <= codex_end.isoformat()]
    dropped = [d for d in codex_days if d["date"] > codex_end.isoformat()]
    codex = summarize("codex", kept, start, codex_end)
    if codex_until:
        all_tokens = sum(d["total"] for d in codex_days)
        codex["leftOut"] = {"after": codex_end.isoformat(), "dates": [d["date"] for d in dropped],
                            "tokens": sum(d["total"] for d in dropped), "costUSD": round(sum(d["cost"] for d in dropped), 2),
                            "shareOfCodexTokens": round(sum(d["total"] for d in dropped) / all_tokens, 4) if all_tokens else 0}
    by_day = {}
    for key, s in (("claudeCode", claude), ("codex", codex)):
        for d in s["daily"]:
            by_day.setdefault(d["date"], {"date": d["date"], "claudeCode": 0, "codex": 0})[key] = d["total"]
    daily = [dict(v, total=v["claudeCode"] + v["codex"]) for _, v in sorted(by_day.items())]
    return {"period": tag or f"{start:%Y-%m}", "month": f"{start:%Y-%m}", "startDate": start.isoformat(), "endDate": end.isoformat(), "monthToDate": partial,
            "timezone": zone, "generatedAt": generated.isoformat(), "source": "ccusage daily reports on this machine",
            "costNote": "Estimated at API list prices by ccusage; not billed spend",
            "combined": {"totalTokens": claude["totalTokens"] + codex["totalTokens"],
                         "costUSD": round(claude["costUSD"] + codex["costUSD"], 2), "daily": daily},
            "claudeCode": claude, "codex": codex}


# ---------- drawing ----------

FONTS = {"regular": ["/System/Library/Fonts/Supplemental/Arial.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
                     "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
         "bold": ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
         "serif": ["/System/Library/Fonts/Supplemental/Georgia.ttf", "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
                   "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"]}


class Canvas:
    def __init__(self, height):
        from PIL import Image, ImageDraw
        self.h, self.im = height, Image.new("RGB", (W * S, height * S), BG)
        self.d, self.fonts = ImageDraw.Draw(self.im), {}

    def font(self, size, style):
        from PIL import ImageFont
        if (size, style) not in self.fonts:
            path = next((p for p in FONTS[style] if Path(p).is_file()), None)
            self.fonts[size, style] = ImageFont.truetype(path, size * S) if path else ImageFont.load_default(size=size * S)
        return self.fonts[size, style]

    def text(self, x, y, value, size, color=INK, style="regular", anchor="la", maxwidth=1400):
        while size > 12 and self.d.textlength(value, font=self.font(size, style)) > maxwidth * S:
            size -= 1  # shrink rather than clip when a font runs wider
        box = self.d.textbbox((x * S, y * S), value, font=self.font(size, style), anchor=anchor)
        check(box[0] >= 0 and box[2] <= W * S and box[3] <= self.h * S, f"label off the image: {value}")
        self.d.text((x * S, y * S), value, fill=color, font=self.font(size, style), anchor=anchor)

    def rect(self, box, fill, outline=None):
        self.d.rectangle(tuple(round(v * S) for v in box), fill=fill, outline=outline, width=S)

    def line(self, points, fill=FAINT):
        self.d.line([(round(x * S), round(y * S)) for x, y in points], fill=fill, width=S)

    def dot(self, x, y, color):
        self.d.ellipse(((x - 10) * S, (y - 10) * S, (x + 10) * S, (y + 10) * S), fill=color)

    def save(self, path, height):
        from PIL import Image
        self.im.crop((0, 0, W * S, height * S)).resize((W, height), Image.Resampling.LANCZOS).save(path, optimize=True, dpi=(160, 160))


def short(n):
    for scale, unit in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if n >= scale:
            return f"{n / scale:.2f}{unit}"
    return str(n)


def model_name(name):
    parts = name.split("-")
    if parts[0] == "claude" and len(parts) > 2:
        return parts[1].title() + " " + ".".join(p for p in parts[2:] if not re.fullmatch(r"\d{8}", p))
    if parts[0] == "gpt" and len(parts) > 1:
        return " ".join(["GPT-" + parts[1]] + [p.title() for p in parts[2:]])
    return name


def day_label(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d:%B}"


def header(c, tools, title_tag, title, report, subtitle):
    for i, tool in enumerate(tools):
        c.dot(111 + i * 26, 93, COLORS[tool][0])
    c.text(113 + len(tools) * 26, 72, title_tag, 31, style="bold")
    c.text(1500, 78, report, 24, MUTED, anchor="ra", maxwidth=600)
    c.text(100, 155, title, 96, style="serif")
    c.text(103, 289, subtitle, 27, MUTED)


def hero(c, total, note, cost, cost_lines):
    c.text(102, 378, "TOTAL TOKENS, INCLUDING CACHE", 26, MUTED, "bold")
    c.text(94, 421, short(total), 152, style="bold", maxwidth=880)
    c.text(104, 605, note, 31, MUTED, maxwidth=880)
    c.line([(1020, 389), (1020, 635)])
    c.text(1090, 378, "ESTIMATED COST", 26, MUTED, "bold", maxwidth=400)
    c.text(1086, 425, f"${cost:,.0f}", 92, style="bold", maxwidth=400)
    for i, line in enumerate(cost_lines):
        c.text(1092, 548 + i * 40 + (3 if i else 0), line, 28 if i == 0 else 25, INK if i == 0 else MUTED, maxwidth=420)
    c.line([(100, 691), (1500, 691)])


def chart(c, y, series, start, end, legend):
    """series: [(tool, {day number within the period, from 1: tokens})], stacked in order. Returns the next free y."""
    last_day = (end - start).days + 1
    when = lambda n: start + timedelta(n - 1)
    totals = {d: sum(s.get(d, 0) for _, s in series) for d in range(1, last_day + 1)}
    peak_day = max(totals, key=totals.get)
    peak = totals[peak_day]
    c.text(100, y, "Daily token usage", 43, style="bold")
    c.text(102, y + 62, "Tokens, including cache", 27, MUTED)
    c.text(1500, y + 60, f"Peak {short(peak)}  ·  {when(peak_day).day} {when(peak_day):%b}" if peak else "No usage", 27, MUTED, anchor="ra", maxwidth=650)
    left, right, top, bottom = 192, 1484, y + 147, y + 483
    step, width = (right - left) / last_day, min(31, (right - left) / last_day * 0.66)
    scale, unit = next(((s, u) for s, u in ((1e9, "B"), (1e6, "M"), (1e3, "K")) if peak >= s), (1, ""))
    upper = max(1, math.ceil(peak / scale))
    ticks = upper if upper <= 5 else 4
    for day in (d for d, t in totals.items() if t == 0):
        cx = left + (day - 0.5) * step
        x0, x1 = cx - width / 2, cx + width / 2
        c.rect((x0, top, x1, bottom), HATCH_BG)
        for yy in range(int(top), int(bottom) + 18, 18):
            xa, ya, xb, yb = x0, yy, x1, yy - (x1 - x0)
            if ya > bottom:
                xa, ya = xa + ya - bottom, bottom
            if yb < top:
                xb, yb = xb - (top - yb), top
            if xa <= xb:
                c.line([(xa, ya), (xb, yb)], HATCH)
    for i in range(ticks + 1):
        yy = bottom - i / ticks * (bottom - top)
        c.line([(left, yy), (right, yy)])
        c.text(166, yy, f"{i * upper / ticks:g}{unit}", 25, MUTED, anchor="rm", maxwidth=150)
    single = len(series) == 1
    for day in range(1, last_day + 1):
        cx, base = left + (day - 0.5) * step, bottom
        for tool, values in series:
            h = values.get(day, 0) / scale / upper * (bottom - top)
            if h:
                color = COLORS[tool][1] if single and day == peak_day else COLORS[tool][0]
                c.rect((cx - width / 2, base - h, cx + width / 2, base), color)
                base -= h
    c.line([(left, top), (left, bottom)], MUTED)
    c.line([(left, bottom), (right, bottom)], MUTED)
    if last_day <= 14:
        marks = range(1, last_day + 1)
    else:
        marks = sorted({n for n in range(1, last_day + 1) if when(n).day in (1, 5, 10, 15, 20, 25) and n < last_day - 1} | {last_day})
    for day in marks:
        d = when(day)
        label = f"{d.day} {d:%b}" if last_day <= 14 or d.day == 1 and day > 1 else str(d.day)
        c.text(left + (day - 0.5) * step, bottom + 22, label, 25, MUTED, anchor="ma")
    ly = bottom + 78
    c.rect((102, ly + 4, 124, ly + 26), HATCH_BG, outline=HATCH)
    c.line([(103, ly + 24), (122, ly + 5)], HATCH)
    c.text(141, ly, legend["hatched"], 26, MUTED, maxwidth=800)
    if not single:
        x = 1500
        for tool, _ in reversed(series):
            x -= c.d.textlength(NAMES[tool], font=c.font(26, "regular")) / S
            c.text(x, ly, NAMES[tool], 26, MUTED)
            c.rect((x - 34, ly + 4, x - 12, ly + 26), COLORS[tool][0])
            x -= 70
    c.line([(100, ly + 77), (1500, ly + 77)])
    return ly + 118


def tool_card(s, tool, meta, path):
    start, end = date.fromisoformat(s["startDate"]), date.fromisoformat(s["endDate"])
    c = Canvas(2200)
    report = f"1 TO {end.day} {end:%B}".upper() if "leftOut" in s and meta["isMonth"] else meta["report"]
    header(c, [tool], NAMES[tool].upper(), meta["title"], report, f"{meta['span']}  ·  {meta['zone']}")
    fallback = [model_name(m["model"]) for m in s["models"] if m["fallbackPrice"]]
    hero(c, s["totalTokens"], f"{s['totalTokens']:,} tokens  ·  {s['daysWithUsage']} days with usage", s["costUSD"],
         ["at API list prices", "Not billed spend"] + ([f"{', '.join(fallback)} priced by ccusage's fallback"] if fallback else []))
    days = {(date.fromisoformat(d["date"]) - start).days + 1: d["total"] for d in s["daily"]}
    y = chart(c, 735, [(tool, days)], start, end, {"hatched": f"Hatched dates: no {NAMES[tool]} usage recorded."})
    c.text(100, y, "Token breakdown", 40, style="bold")
    cells = [("INPUT", s["tokens"]["input"]), ("OUTPUT, INCLUDING REASONING" if tool == "codex" else "OUTPUT", s["tokens"]["output"]),
             ("CACHED INPUT" if tool == "codex" else "CACHE WRITE", s["tokens"]["cacheRead" if tool == "codex" else "cacheWrite"]),
             ("OF WHICH REASONING", s["tokens"]["reasoningInOutput"]) if tool == "codex" else ("CACHE READ", s["tokens"]["cacheRead"])]
    for (label, value), (x, dy) in zip(cells, ((103, 80), (843, 80), (103, 195), (843, 195))):
        c.text(x, y + dy, label, 24, MUTED, "bold", maxwidth=650)
        c.text(x - 2, y + dy + 39, f"{value:,}", 44, style="bold", maxwidth=650)
    y += 328
    c.line([(100, y), (1500, y)])
    shown = [m for m in s["models"] if m["tokens"] >= 0.001 * s["totalTokens"]][:4]
    c.text(100, y + 41, "By model", 40, style="bold")
    span = 1400 / max(len(shown), 3)
    for i, m in enumerate(shown):
        x = 103 + i * span
        c.text(x, y + 121, model_name(m["model"]).upper(), 24, MUTED, "bold", maxwidth=span - 30)
        c.text(x - 2, y + 160, f"${m['cost']:,.0f}" if m["cost"] is not None else short(m["tokens"]), 44, style="bold", maxwidth=span - 30)
        c.text(x, y + 218, f"{short(m['tokens'])} tokens" if m["cost"] is not None else "tokens", 26, MUTED, maxwidth=span - 30)
    y += 283
    c.line([(100, y), (1500, y)])
    note = (f"After {day_label(s['leftOut']['after'])}, {s['leftOut']['shareOfCodexTokens']:.1%} of Codex use is left out"
            if s.get("leftOut", {}).get("tokens") else meta["stamp"])
    c.text(103, y + 30, f"Source: ccusage  ·  {NAMES[tool]} only  ·  {note}", 25, MUTED)
    c.save(path, y + 105)


def combined_card(u, meta, path):
    start, end = date.fromisoformat(u["startDate"]), date.fromisoformat(u["endDate"])
    cl, cx = u["claudeCode"], u["codex"]
    c = Canvas(3000)
    cut = cx.get("leftOut") and cx["endDate"] < u["endDate"]
    sub = f"{meta['span']}  ·  {meta['zone']}" + (f"  ·  Codex to {day_label(cx['endDate'])}" if cut else "")
    header(c, ["claude", "codex"], "CLAUDE CODE + CODEX", meta["title"], meta["report"], sub)
    hero(c, u["combined"]["totalTokens"], f"{u['combined']['totalTokens']:,} tokens", u["combined"]["costUSD"],
         ["at API list prices", "Not billed spend"])
    for i, (tool, s) in enumerate((("claude", cl), ("codex", cx))):
        x = 103 + i * 740
        c.dot(x + 8, 752, COLORS[tool][0])
        c.text(x + 30, 738, NAMES[tool].upper(), 24, MUTED, "bold")
        c.text(x - 2, 778, f"{short(s['totalTokens'])} tokens", 56, style="bold", maxwidth=640)
        c.text(x, 858, f"${s['costUSD']:,.0f}  ·  {s['daysWithUsage']} days with usage", 28, MUTED, maxwidth=640)
    c.line([(100, 935), (1500, 935)])
    series = [(t, {(date.fromisoformat(d["date"]) - start).days + 1: d["total"] for d in s["daily"]}) for t, s in (("claude", cl), ("codex", cx))]
    y = chart(c, 979, series, start, end, {"hatched": "Hatched dates: no usage recorded."})
    c.text(100, y, "Token breakdown", 40, style="bold")
    cols = [(1010, "CLAUDE CODE"), (1255, "CODEX"), (1500, "TOTAL")]
    for x, label in cols:
        c.text(x, y + 80, label, 24, MUTED, "bold", anchor="ra")
    rows = [("Input", "input", "input"), ("Output", "output", "output"),
            ("Cache write", "cacheWrite", "cacheWrite"), ("Cache read", "cacheRead", "cacheRead")]
    yy = y + 136
    for label, k1, k2 in rows:
        a, b = cl["tokens"][k1], cx["tokens"][k2]
        c.text(103, yy, label, 30)
        for (x, _), v in zip(cols, (a, b, a + b)):
            c.text(x, yy, f"{v:,}" if v else "–", 30, style="bold", anchor="ra", maxwidth=235)
        yy += 56
    c.line([(103, yy - 8), (1500, yy - 8)])
    c.text(103, yy + 6, "Total", 30, style="bold")
    for (x, _), v in zip(cols, (cl["totalTokens"], cx["totalTokens"], u["combined"]["totalTokens"])):
        c.text(x, yy + 6, f"{v:,}", 30, style="bold", anchor="ra", maxwidth=235)
    y = yy + 92
    c.line([(100, y), (1500, y)])
    c.text(100, y + 41, "By model", 40, style="bold")
    for i, (tool, s) in enumerate((("claude", cl), ("codex", cx))):
        x0, x1 = 103 + i * 740, 760 + i * 740
        c.text(x0, y + 121, NAMES[tool].upper(), 24, MUTED, "bold")
        for j, m in enumerate([m for m in s["models"] if m["tokens"] >= 0.001 * s["totalTokens"]][:4]):
            ry = y + 171 + j * 52
            c.text(x0, ry, model_name(m["model"]), 29, maxwidth=300)
            c.text(x1, ry, f"{short(m['tokens'])}" + (f"  ·  ${m['cost']:,.0f}" if m["cost"] is not None else ""),
                   29, style="bold", anchor="ra", maxwidth=330)
    y += 171 + 4 * 52 + 20
    c.line([(100, y), (1500, y)])
    c.text(103, y + 30, f"Source: ccusage  ·  Costs at API list prices, not billed spend  ·  {meta['stamp']}", 25, MUTED)
    if cut and cx["leftOut"]["tokens"]:
        c.text(103, y + 70, f"Codex after {day_label(cx['endDate'])} is left out: {cx['leftOut']['shareOfCodexTokens']:.1%} of its tokens, "
               f"${cx['leftOut']['costUSD']:,.0f}.", 25, MUTED)
        y += 40
    c.save(path, y + 105)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--month", help="YYYY-MM; default this month (month to date)")
    p.add_argument("--since", type=date.fromisoformat, help="YYYY-MM-DD; start of a custom range (instead of --month)")
    p.add_argument("--until", type=date.fromisoformat, help="YYYY-MM-DD; end of a custom range, default today")
    p.add_argument("--timezone", default="Asia/Kolkata")
    p.add_argument("--codex-until", type=date.fromisoformat, help="YYYY-MM-DD; leave out Codex use after this date")
    p.add_argument("--output-dir", type=Path, help="default: <workspace>/tmp/usage/<month>")
    p.add_argument("--render-only", action="store_true", help="redraw from claude-/codex-<month>.json already in the output folder")
    a = p.parse_args(argv)
    zone = ZoneInfo(a.timezone)
    today = datetime.now(zone).date()
    start, end, partial, tag = period(a.month, a.since, a.until, today)
    out = a.output_dir or WORKSPACE / "tmp" / "usage" / tag
    out.mkdir(parents=True, exist_ok=True)
    raw_paths = {t: out / f"{t}-{tag}.json" for t in NAMES}
    if a.render_only:
        check(all(f.is_file() for f in raw_paths.values()), f"--render-only needs claude- and codex-{tag}.json in {out}")
        generated = datetime.fromtimestamp(raw_paths["claude"].stat().st_mtime, zone)
        partial = partial or generated.date() < end
        end = min(end, generated.date())
    else:
        generated = datetime.now(zone)
        for tool, f in raw_paths.items():
            f.write_text(json.dumps(ccusage(tool, start, end, a.timezone), indent=2) + "\n")
    raw = {t: json.loads(f.read_text()) for t, f in raw_paths.items()}
    u = build(raw["claude"], raw["codex"], start, end, partial, a.timezone, a.codex_until, generated, tag)
    (out / f"usage-{tag}.json").write_text(json.dumps(u, indent=2) + "\n")
    is_month = tag == f"{start:%Y-%m}"
    meta = {"zone": a.timezone, "isMonth": is_month,
            "title": f"{start:%B %Y}" if is_month else f"{start.day} {start:%b} – {end.day} {end:%b}",
            "span": f"1–{end.day} {start:%B %Y}" if is_month else f"{start.day} {start:%b} – {end.day} {end:%b %Y}",
            "report": ("MONTH TO DATE" if partial else "MONTHLY REPORT") if is_month else "CUSTOM RANGE",
            "stamp": f"Records to {generated.day} {generated:%B}, {generated:%H:%M} {generated.tzname()}"}
    tool_card(u["claudeCode"], "claude", meta, out / f"claude-{tag}.png")
    tool_card(u["codex"], "codex", meta, out / f"codex-{tag}.png")
    combined_card(u, meta, out / f"usage-{tag}.png")
    print(json.dumps({"folder": str(out), "claudeCode": [u["claudeCode"]["totalTokens"], u["claudeCode"]["costUSD"]],
                      "codex": [u["codex"]["totalTokens"], u["codex"]["costUSD"]],
                      "combined": [u["combined"]["totalTokens"], u["combined"]["costUSD"]]}))


if __name__ == "__main__":
    sys.exit(main())
