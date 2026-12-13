"""Refresh README figures with Python 3.9+ (standard library only)."""
from calendar import month_abbr
from math import ceil, floor, log10
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
import re
from xml.sax.saxutils import escape
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
today = datetime.now(ZoneInfo("Asia/Shanghai"))
current = today.year * 12 + today.month - 1
titles = defaultdict(list)
seen = set()
methods = ("Agent Uses Robot", "Agent Controls Policies", "Agent Trains Robot", "Agent Learns to Be Robot")
tasks = ("Manipulation", "Locomotion & Navigation", "Loco-Manipulation", "Interaction & Collaboration")
monthly_methods = defaultdict(Counter)
monthly_tasks = defaultdict(Counter)
method_sizes = Counter()
tagged_papers = 0
task_counts = Counter()
section = None
lines = (ROOT / "README.md").read_text().splitlines()
for index, line in enumerate(lines):
    if line.startswith("## "):
        section = line[3:]
    match = re.match(r"^- 🌟?\[[^\]]*?(20\d\d)\.(\d\d)(?:\.\d\d)?\]\(([^)]+)\), (.+)", line)
    if match:
        year, month, url, title = match.groups()
        if url not in seen:
            period = int(year) * 12 + int(month) - 1
            titles[period].append(title.split(", [")[0])
            seen.add(url)
            if section in methods:
                method_sizes[section] += 1
                monthly_methods[period][section] += 1
            tag_line = lines[index + 1].strip() if index + 1 < len(lines) else ""
            if tag_line in ("**Evaluation**", "**Survey scope**"):
                continue
            tag = re.fullmatch(r"\*\*Task · (.+)\*\*", tag_line)
            if not tag:
                raise ValueError(f"Missing task or evaluation label for {url}")
            families = set(tag[1].split(" + "))
            if not families.issubset(tasks):
                raise ValueError(f"Unknown task family for {url}: {families.difference(tasks)}")
            tagged_papers += 1
            task_counts.update(families)
            monthly_tasks[period].update(families)


# Embedded SVGs follow the reader's color scheme without a second set of assets.
palette = {
    "paper": ("#f7f9f9", "#101a21"), "ink": ("#152f39", "#edf5f6"),
    "muted": ("#51666e", "#a6bdc5"), "grid": ("#dce5e6", "#293b45"),
    "teal": ("#00786f", "#5dd5c1"), "bar": ("#85c9be", "#307e78"),
    "accent": ("#ad491e", "#ffac73"),
}


def label(x, y, value, size=16, color="ink", anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" font-size="{size}" class="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, color):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" class="{color}"/>'


def curve(points, width, radius):
    coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    x, y = points[-1]
    return (f'<polyline points="{coords}" fill="none" class="line" stroke-width="{width}" '
            f'stroke-linejoin="round" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y:.2f}" r="{radius}" class="teal"/>')


def save(name, height, title, elements):
    def styles(mode):
        return "".join(f".{k}{{fill:{v[mode]}}}" for k, v in palette.items()) + (
            ".line{stroke:" + palette["teal"][mode] + "}")
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" '
        f'viewBox="0 0 900 {height}" font-family="Arial, sans-serif">',
        f'<title>{escape(title)}</title>',
        '<style>' + styles(0) + '@media (prefers-color-scheme:dark){' + styles(1) + '}</style>',
        rect(0, 0, 900, height, "paper"), label(30, 42, title, 25, weight=700),
        *elements, "</svg>",
    ]
    (ROOT / "assets" / name).write_text("\n".join(svg) + "\n")


def month_name(m):
    return f"{month_abbr[m % 12 + 1]} {m // 12}"


def publications():
    months = range(current - 11, current + 1)
    counts = [len(titles[m]) for m in months]
    averages = [sum(len(titles[k]) for k in range(m-2, m+1)) / 3 for m in months[:-1]]
    target = max(1, max(counts + averages) / 4)
    unit = 10 ** floor(log10(target))
    step = next(n * unit for n in (1, 2, 3, 4, 5, 6, 8, 10) if n * unit >= target)
    scale = 182 / (4 * step)
    chart = [
        label(870, 41, f"{len(seen):,} dated entries in total", 17, "muted", "end"),
        rect(31, 66, 13, 13, "bar"), label(53, 78, "Monthly count", 16, "muted"),
        curve([(214, 72), (241, 72)], 3, 4), label(254, 78, "3-month trailing average", 16, "muted"),
        label(870, 78, f"{month_name(current)} is partial", 16, "accent", "end"),
    ]
    for i in range(5):
        y = 292 - i * step * scale
        chart.extend([label(56, y+5, i*step, 14, "muted", "end"), rect(69, y, 800, 1, "grid")])
    for i, (month, count) in enumerate(zip(months, counts)):
        x = 103 + 66*i
        color = "accent" if month == current else "ink"
        chart.extend([
            rect(x-18, 292-count*scale, 36, count*scale, "accent" if month == current else "bar"),
            label(x, 319, month_abbr[month % 12 + 1], 15, "muted", "middle"),
            label(x, 344, count, 18, color, "middle", 700),
        ])
    chart.append(curve([(103 + 66*i, 292 - value*scale) for i, value in enumerate(averages)], 4, 5))
    save("monthly.svg", 367, "Publications by month", chart)


def share_chart(filename, title, subtitle, categories, counts, history):
    total = sum(counts.values())
    months = range(current-12, current)
    elements = [
        label(30, 71, subtitle, 16, "muted"),
        label(30, 111, "Category", 15, "muted"),
        label(375, 111, "Count", 15, "muted", "end"),
        label(469, 111, "Share", 15, "muted", "end"),
        label(870, 111, f"{month_name(months[0])} – {month_name(months[-1])}", 15, "muted", "end"),
    ]
    for row, category in enumerate(sorted(categories, key=counts.__getitem__, reverse=True)):
        y = 150 + row * 54
        count = counts[category]
        share = count / total if total else 0
        elements.extend([
            rect(30, y-27, 840, 1, "grid"), label(30, y+6, category, 18),
            label(375, y+6, count, 18, anchor="end"),
            label(469, y+6, f"{share:.1%}", 18, "teal", "end", 700),
            rect(488, y-5, 174, 10, "grid"), rect(488, y-5, share*174, 10, "teal"),
        ])
        # A month with no observations has no share. Break the line at gaps.
        points = []
        for i, month in enumerate(months):
            n = sum(history[month].values())
            if n:
                points.append((708 + 14*i, y+17 - 40*history[month][category]/n))
            if points and (not n or month == months[-1]):
                elements.append(curve(points, 2.5, 3.5))
                points = []
    elements.append(label(30, 364, "Bars show all-time shares. Lines show monthly shares on the same 0–100% scale.", 15, "muted"))
    save(filename, 387, title, elements)


stop = set("for and the with from through towards toward based using via into under beyond its how can that are robot robots robotic robotics agent agents agentic embodied learning model models large language task tasks system systems framework approach new real world".split())
phrases = {"vision-language-action": "VLA", "vision-language": "vision-language", "world model": "world model", "multi-robot": "multi-robot", "long-horizon": "long-horizon"}
def terms(title):
    title = title.lower()
    for phrase, term in phrases.items():
        title = re.sub(r"\b" + phrase + r"s?\b", term.replace(" ", "_"), title)
    return {w for w in re.findall(r"[a-zA-Z][a-zA-Z_-]+", title) if len(w)>2 and w not in stop}


def title_terms():
    periods = []
    selected = set()
    for end in (current-6, current-3, current):
        batch = [t for m in range(end-3, end) for t in titles[m]]
        freq = Counter(w for t in batch for w in terms(t))
        selected.update(sorted(freq, key=lambda w: (-freq[w], w))[:7])
        periods.append((end, len(batch), freq))

    elements = [label(30, 72, "Share of titles mentioning each term in three consecutive periods", 16, "muted")]
    for i, (end, size, _) in enumerate(periods):
        x = 295 + 220*i
        elements.extend([label(x, 111, f"{month_name(end-3)} – {month_name(end-1)}", 16, anchor="middle", weight=700),
                         label(x, 134, f"{size} titles", 15, "muted", "middle")])

    words = sorted(selected, key=lambda w: (-periods[-1][2][w], w))
    peak = max((freq[w] / size for _, size, freq in periods if size for w in words), default=0)
    limit = max(1, ceil(peak*10)) / 10
    for row, word in enumerate(words):
        y = 166 + 34*row
        elements.extend([rect(30, y-18, 840, 1, "grid"), label(30, y+6, word.replace("_", " "), 16)])
        for i, (_, size, freq) in enumerate(periods):
            x = 205 + 220*i
            if size:
                share = freq[word] / size
                elements.extend([rect(x, y-5, 112, 10, "grid"),
                                 rect(x, y-5, 112*share/limit, 10, "teal"),
                                 label(x+174, y+6, f"{share:.1%}", 16, anchor="end")])
            else:
                elements.append(label(x+174, y+6, "–", anchor="end"))
    height = 210 + 34*len(words)
    elements.append(label(30, height-22, f"Top seven terms per period, excluding common field words. All bars use a 0–{limit:.0%} scale.", 15, "muted"))
    save("title-terms.svg", height, "Recurring title terms", elements)


publications()
share_chart("method-share.svg", "Methods",
            f"{sum(method_sizes.values()):,} papers · one primary method per paper",
            methods, method_sizes, monthly_methods)
share_chart("task-share.svg", "Tasks",
            f"{sum(task_counts.values()):,} tags across {tagged_papers:,} papers · each assigned task counts once per paper",
            tasks, task_counts, monthly_tasks)
title_terms()
