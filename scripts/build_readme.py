#!/usr/bin/env python3
"""Generate README.md (English default) and README.zh-CN.md from data/events.json."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "events.json"
PAGES_URL = "https://redabraham.github.io/byd-2026-negative-news/"


def esc_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def format_sources(ev: dict, lang: str) -> str:
    parts = [f"[{s['label']}]({s['url']})" for s in ev.get("sources", [])]
    if ev.get("archive"):
        label = "存档" if lang == "zh" else "Archive"
        arch_path = ev["archive"].replace("README.md", "README.zh-CN.md") if lang == "zh" else ev["archive"]
        parts.append(f"[{label}]({arch_path})")
    return " · ".join(parts) if parts else "—"


def format_tags(ev: dict, lang: str) -> str:
    names = {
        "en": {"quality": "Quality", "human_rights": "Human Rights", "unverified": "Unverified"},
        "zh": {"quality": "质量", "human_rights": "人权", "unverified": "待核实"},
    }[lang]
    tags = [names[t] for t in ev.get("tags", []) if t in names]
    if ev.get("verified") is False:
        tags.append(names["unverified"])
    return ", ".join(tags) if tags else "—"


def build_en(events: list[dict]) -> str:
    q = sum("quality" in e["tags"] for e in events)
    hr = sum("human_rights" in e["tags"] for e in events)
    counts = Counter(e["date"][:7] for e in events)
    month_line = " · ".join(f"{m}: {counts[m]}" for m in sorted(counts))

    rows = []
    for ev in events:
        title = esc_cell(ev["title_en"])
        rows.append(
            f"| `{ev['date']}` | {title} | {format_tags(ev, 'en')} | {format_sources(ev, 'en')} |"
        )

    return "\n".join([
        "# BYD 2026 Negative News Archive",
        "",
        "[**English**](README.md) | [中文](README.zh-CN.md)",
        "",
        f"> **Interactive Timeline (GitHub Pages):** [{PAGES_URL}]({PAGES_URL})  ",
        "> Hover over any timeline node for event details, click to jump to the original source, filter by **Quality** / **Human Rights**, and switch between **EN / 中文**.",
        "",
        "## Overview",
        "",
        f"- **Total events:** {len(events)} (Apr–Dec 2026)",
        f"- **Tagged counts:** Quality ({q}) · Human Rights ({hr})",
        f"- **Monthly breakdown:** {month_line}",
        "",
        "> **Disclaimer:** All entries are compiled from public media reports, regulatory notices, and archived social posts for reference. Entries marked **Unverified** have not been confirmed by officials or authoritative media outlets.",
        "",
        "## Repository Structure",
        "",
        "```text",
        "byd-2026-negative-news/",
        "├── index.html                  # Interactive bilingual timeline (GitHub Pages)",
        "├── data/events.json            # Single source of truth (EN + ZH structured data)",
        "├── scripts/build_readme.py     # Generates README.md and README.zh-CN.md",
        "├── README.md                   # English README (default)",
        "├── README.zh-CN.md             # Chinese README",
        "└── archives/                   # Saved source notes & screenshots",
        "```",
        "",
        "## Chronological Timeline",
        "",
        "| Date | Event | Tags | Sources |",
        "| --- | --- | --- | --- |",
        *rows,
        "",
        "## Archived Evidence",
        "",
        "- [2026-12-21_比亚迪员工贾兆虎事件存档](archives/2026-12-21_比亚迪员工贾兆虎事件存档/README.md) — public information, source notes, and screenshots (unverified).",
        "",
        "## License",
        "",
        "This repository's original compilation and code are licensed under the [MIT License](LICENSE). Copyright for linked news articles and archived screenshots remains with their respective publishers or authors.",
        "",
    ])


def build_zh(events: list[dict]) -> str:
    q = sum("quality" in e["tags"] for e in events)
    hr = sum("human_rights" in e["tags"] for e in events)
    counts = Counter(e["date"][:7] for e in events)
    month_line = " · ".join(f"{m}: {counts[m]}" for m in sorted(counts))

    rows = []
    for ev in events:
        title = esc_cell(ev["title_zh"])
        rows.append(
            f"| `{ev['date']}` | {title} | {format_tags(ev, 'zh')} | {format_sources(ev, 'zh')} |"
        )

    return "\n".join([
        "# 比亚迪 2026 负面新闻记录",
        "",
        "[English](README.md) | [**中文**](README.zh-CN.md)",
        "",
        f"> **交互式时间线（GitHub Pages）：** [{PAGES_URL}?lang=zh]({PAGES_URL}?lang=zh)  ",
        "> 支持鼠标悬停节点查看详情、点击跳转原文链接、按 **质量 / 人权** 标签筛选、月份分布图跳转，以及 **EN / 中文** 实时切换（默认英文）。",
        "",
        "## 概览",
        "",
        f"- **收录总数：** {len(events)} 条（2026年4月 – 12月）",
        f"- **标签统计：** 质量（{q}）· 人权（{hr}）",
        f"- **月份分布：** {month_line}",
        "",
        "> **免责声明：** 本仓库内容整理自公开媒体报道、监管通报及社交媒体存档，仅供查阅记录。标注为「待核实」的条目尚无官方或权威媒体证实。",
        "",
        "## 仓库结构",
        "",
        "```text",
        "byd-2026-negative-news/",
        "├── index.html                  # 交互式双语时间线网页（GitHub Pages）",
        "├── data/events.json            # 唯一数据源（中英文结构化 JSON）",
        "├── scripts/build_readme.py     # 自动生成中英文 README",
        "├── README.md                   # 英文版说明（默认）",
        "├── README.zh-CN.md             # 中文版说明",
        "└── archives/                   # 事件公开信源与截图存档",
        "```",
        "",
        "## 时间线汇总（正序）",
        "",
        "| 日期 | 事件标题 | 标签 | 来源 |",
        "| --- | --- | --- | --- |",
        *rows,
        "",
        "## 本地存档",
        "",
        "- [2026-12-21_比亚迪员工贾兆虎事件存档](archives/2026-12-21_比亚迪员工贾兆虎事件存档/README.zh-CN.md) — 公开信息、消息源记录与截图存档（待核实）。",
        "",
        "## 许可说明",
        "",
        "仓库本身的整理脚本与网页代码采用 [MIT License](LICENSE)。所引用新闻报道、链接及存档截图的版权归原作者或原媒体所有。",
        "",
    ])


def main() -> None:
    events = json.loads(DATA.read_text(encoding="utf-8"))
    (ROOT / "README.md").write_text(build_en(events), encoding="utf-8")
    (ROOT / "README.zh-CN.md").write_text(build_zh(events), encoding="utf-8")
    print(f"Generated README.md and README.zh-CN.md ({len(events)} events)")


if __name__ == "__main__":
    main()
