"""HTML for the public pages. Pure: it takes the view objects that scorecard.py
builds and returns strings, so it can be tested without a database.

The hexagon is drawn on the server as SVG, so the pages need no script for it.
A higher value means more documented criticism. Only aspects on realised
evidence are in the shape that counts toward the rating. A projected aspect is
drawn as a dashed ring and a star, and is never part of the number.
"""

import json
import math
from dataclasses import dataclass, field
from html import escape

from critisizer.schemas import (
    REVIEW_NOTE,
    AspectScoreOut,
    IndicatorOut,
    PolicyDetail,
)
from critisizer.ui_assets import PAGES_JS, POLICY_CSS, POLICY_JS, SITE_CSS, SITE_JS

SCOPE_NOTE = (
    "Scores are editorial and record negatives only; this is not a full "
    "evaluation of any policy. Higher means more documented criticism."
)
DISCLAIMER = f"{SCOPE_NOTE} {REVIEW_NOTE}."
NONE_FOUND = "No negative evidence found in the collected sources"

# Fixed order round the hexagon, clockwise from the top: (code, short label).
ORDER = (
    ("outcome_failure", "Outcome"),
    ("cost_waste", "Cost"),
    ("transparency_gap", "Transparency"),
    ("ground_level_harm", "Ground-level harm"),
    ("legal_challenges", "Legal"),
    ("equity_impact", "Equity"),
)
QUESTIONS = {
    "outcome_failure": "Did it fail to achieve what it set out to do?",
    "cost_waste": "What did it cost, and was money wasted?",
    "transparency_gap": "Was it developed and run in the open?",
    "ground_level_harm": "Who was hurt in practice?",
    "legal_challenges": "Did courts or the law push back?",
    "equity_impact": "Did the burden fall unevenly?",
}


@dataclass
class PageExtras:
    """Optional text that is not in the scoring data. Every field may be empty
    and the page then leaves that part out or falls back to what it has."""

    description: list[str] = field(default_factory=list)
    facts: list[tuple[str, str]] = field(default_factory=list)
    aims: list[tuple[str, str]] = field(default_factory=list)  # (text, source url)
    critique: list[str] = field(default_factory=list)
    aspect_summaries: dict[str, str] = field(default_factory=dict)
    summary_source_url: str | None = None


# ------------------------------------------------------------------ hexagon

CX, CY, R = 210, 190, 120


def _pos(index: int, value: float) -> tuple[float, float]:
    angle = -math.pi / 2 + index * math.pi / 3
    return CX + math.cos(angle) * R * value / 100, CY + math.sin(angle) * R * value / 100


def _pts(points: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def _value(aspect: AspectScoreOut | None) -> float | None:
    """Where an aspect sits on its axis, or None when it has no value."""
    if aspect is None:
        return None
    if aspect.status == "no_negative_evidence":
        return 0.0
    if aspect.status in ("scored", "projected"):
        return aspect.score
    return None


def hexagon_svg(aspects: list[AspectScoreOut], *, mini: bool = False) -> str:
    by_code = {a.code: a for a in aspects}
    found = [by_code.get(code) for code, _ in ORDER]
    values = [_value(a) for a in found]
    counted = [
        v if a is not None and a.status in ("scored", "no_negative_evidence") else None
        for a, v in zip(found, values, strict=True)
    ]

    out = []
    for level in (100, 75, 50, 25):
        css = "ring outer" if level == 100 else "ring"
        ring = _pts([_pos(i, level) for i in range(6)])
        out.append(f"<polygon points='{ring}' class='{css}'/>")

    # One shaded shape through all six corners: counted values, projected
    # values, and the 50 mark for aspects with no value. The dashed edge marks
    # the part that is not in the rating; solid segments sit on top of it.
    if sum(v is not None for v in counted) >= 3 or any(
        v is not None for v in values
    ) and sum(v is not None for v in values) >= 3:
        ring = _pts([_pos(i, v if v is not None else 50) for i, v in enumerate(values)])
        out.append(f"<polygon points='{ring}' class='proj-shape'/>")
    for i, v in enumerate(counted):
        nxt = counted[(i + 1) % 6]
        if v is not None and nxt is not None:
            (x1, y1), (x2, y2) = _pos(i, v), _pos((i + 1) % 6, nxt)
            out.append(
                f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' "
                "class='seg'/>"
            )

    for i, (code, short) in enumerate(ORDER):
        aspect = by_code.get(code)
        status = aspect.status if aspect else "unresolved"
        value = values[i]
        name = escape(aspect.name if aspect else short)
        if status == "scored" and value is not None:
            x, y = _pos(i, value)
            out.append(
                f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{6 if mini else 5}' class='pt'>"
                f"<title>{name}: {value:.0f}</title></circle>"
            )
        elif mini:
            pass
        elif status == "no_negative_evidence":
            out.append(
                f"<circle cx='{CX}' cy='{CY}' r='5' class='pt-clear'>"
                f"<title>{name}: checked, no negative evidence found</title></circle>"
            )
        elif status == "projected" and value is not None:
            x, y = _pos(i, value)
            out.append(
                f"<circle cx='{x:.1f}' cy='{y:.1f}' r='6' class='pt-proj'>"
                f"<title>{name}: projected {value:.0f}, not in the rating</title>"
                "</circle>"
            )
            if not mini:
                out.append(
                    f"<text x='{x:.1f}' y='{y - 12:.1f}' text-anchor='middle' "
                    "class='star'>*</text>"
                )
        else:
            x, y = _pos(i, 50)
            out.append(
                f"<circle cx='{x:.1f}' cy='{y:.1f}' r='5' class='pt-open'>"
                f"<title>{name}: not assessed yet</title></circle>"
            )
        if not mini:
            lx, ly = _pos(i, 100)
            dx, dy = math.cos(-math.pi / 2 + i * math.pi / 3), math.sin(
                -math.pi / 2 + i * math.pi / 3
            )
            tx = lx + dx * 16
            ty = ly + dy * 16 + (10 if dy > 0.5 else -4 if dy < -0.5 else 4)
            anchor = "start" if dx > 0.3 else "end" if dx < -0.3 else "middle"
            out.append(
                f"<text x='{tx:.1f}' y='{ty:.1f}' text-anchor='{anchor}' "
                f"class='lab'>{escape(short)}</text>"
            )

    box = "80 60 260 260" if mini else "0 0 420 380"
    css = "hex mini" if mini else "hex"
    return (
        f"<svg class='{css}' viewBox='{box}' role='img' "
        "aria-label='Hexagon of six aspects, one axis each'>"
        f"{''.join(out)}</svg>"
    )


# ------------------------------------------------------------------ pieces


def _href(url: str) -> str:
    return escape(url) if url.lower().startswith(("http://", "https://")) else "#"


def _evidence_html(indicator: IndicatorOut) -> str:
    out = []
    for ev in indicator.evidence:
        css = "excluded" if ev.excluded else ""
        quote = f"&ldquo;{escape(ev.quote)}&rdquo;" if ev.quote else ""
        outlet = f" &middot; {escape(ev.outlet)}" if ev.outlet else ""
        tag = " (excluded)" if ev.excluded else ""
        out.append(
            f"<blockquote class='{css}'>{quote}<cite>"
            f"<a href='{_href(ev.source_url)}' rel='noopener'>"
            f"{escape(ev.source_title)}</a>{outlet}{tag}</cite></blockquote>"
        )
    return "".join(out)


def _indicator_html(ind: IndicatorOut, *, projected: bool) -> str:
    head = f"<h4>{escape(ind.name)}"
    if not projected:
        head += f"<span>{ind.score:.0f}</span>"
    head += "</h4>"
    desc = f"<p>{escape(ind.description)}</p>" if ind.description else ""
    basis = ""
    if projected and ind.projection_source:
        basis = f"<p>The basis is {escape(ind.projection_source)}.</p>"
    return f"<div class='ind'>{head}{desc}{basis}{_evidence_html(ind)}</div>"


def _badge(aspect: AspectScoreOut) -> str:
    if aspect.status == "scored" and aspect.score is not None:
        return f"<div class='badge'>{aspect.score:.0f}</div>"
    if aspect.status == "no_negative_evidence":
        return "<div class='badge clear'>0</div>"
    if aspect.status == "projected" and aspect.score is not None:
        return f"<div class='badge dim'>{aspect.score:.0f}<sup>&#9733;</sup></div>"
    return "<div class='badge dim'>&ndash;</div>"


def _aspect_body(aspect: AspectScoreOut, summary: str | None) -> str:
    parts = []
    if summary:
        parts.append(f"<p class='why'>{escape(summary)}</p>")
    if aspect.status in ("scored", "projected"):
        parts.extend(
            _indicator_html(ind, projected=aspect.status == "projected")
            for ind in aspect.indicators
        )
    elif aspect.status == "no_negative_evidence":
        parts.append(f"<p class='why'>{NONE_FOUND}.</p>")
        if aspect.review_reason:
            parts.append(
                f"<p class='reason'>Reviewer note: {escape(aspect.review_reason)}</p>"
            )
    elif aspect.status == "too_early":
        if aspect.review_reason:
            parts.append(f"<p class='reason'>{escape(aspect.review_reason)}</p>")
        if aspect.review_date:
            parts.append(
                f"<p class='reason'>Look again: {aspect.review_date:%B %Y}.</p>"
            )
    else:
        parts.append("<p class='reason'>Not assessed yet.</p>")
    return "".join(parts)


def aspect_card(aspect: AspectScoreOut, summary: str | None = None) -> str:
    question = QUESTIONS.get(aspect.code, "")
    return (
        "<details class='aspect' open>"
        f"<summary><h3>{escape(aspect.name)}</h3>"
        f"<span class='q'>{escape(question)}</span>{_badge(aspect)}"
        "<span class='chev' aria-hidden='true'></span></summary>"
        f"<div class='body'>{_aspect_body(aspect, summary)}</div></details>"
    )


def _aspect_sort_key(aspect: AspectScoreOut) -> tuple[int, int]:
    rank = {
        "scored": 0,
        "no_negative_evidence": 1,
        "projected": 2,
        "too_early": 3,
        "unresolved": 4,
    }
    order = [code for code, _ in ORDER]
    index = order.index(aspect.code) if aspect.code in order else len(order)
    return rank.get(aspect.status, 5), index


def critique_html(view: PolicyDetail, extras: PageExtras) -> str:
    """The short overall critique. Written text when there is some; otherwise
    built from the reviewed findings, so it never says more than they do."""
    if extras.critique:
        body = "".join(f"<p>{escape(p)}</p>" for p in extras.critique)
        return body
    scored = [a for a in view.aspects if a.status == "scored" and a.score is not None]
    if not scored:
        return "<p>Nothing has been scored for this policy yet.</p>"
    rows = []
    for aspect in sorted(scored, key=lambda a: -(a.score or 0)):
        top = max(aspect.indicators, key=lambda i: i.score, default=None)
        text = ""
        if top is not None:
            text = top.description or top.name
        rows.append(
            f"<p><strong>{escape(aspect.name)} &middot; {aspect.score:.0f}.</strong> "
            f"{escape(text)}</p>"
        )
    return "".join(rows)


def _facts_html(view: PolicyDetail, extras: PageExtras) -> str:
    """Key facts: the written ones when there are any, else what is on record."""
    rows = [(escape(k), escape(v)) for k, v in extras.facts]
    if not rows:
        rows = [("Year", str(view.year))]
        if extras.summary_source_url:
            link = (
                f"<a href='{_href(extras.summary_source_url)}' rel='noopener'>"
                "Read the source</a>"
            )
            rows.append(("Source of this summary", link))
    return "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)


# ------------------------------------------------------------------ layout

CSS = """
:root {
  --bg: #0f1115; --surface: #171a21; --line: #2a2f3a; --fg: #e8eaee;
  --muted: #9aa3b2; --accent: #3fbf9a; --accent-soft: rgba(63, 191, 154, 0.22);
  --shape: rgba(63, 191, 154, 0.40); --clear: #6cb4ee;
  --head: "Space Grotesk", system-ui, sans-serif;
  --body: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  color-scheme: dark;
}
@media (prefers-color-scheme: light) {
  :root:not([data-theme="dark"]) {
    --bg: #f4f5f7; --surface: #ffffff; --line: #d9dde4; --fg: #14171c;
    --muted: #5b6575; --accent: #1f8f6b; --accent-soft: rgba(31, 143, 107, 0.16);
    --shape: rgba(31, 143, 107, 0.28); --clear: #1b6fb5; color-scheme: light;
  }
}
:root[data-theme="light"] {
  --bg: #f4f5f7; --surface: #ffffff; --line: #d9dde4; --fg: #14171c;
  --muted: #5b6575; --accent: #1f8f6b; --accent-soft: rgba(31, 143, 107, 0.16);
  --shape: rgba(31, 143, 107, 0.28); --clear: #1b6fb5; color-scheme: light;
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
body {
  margin: 0; background: var(--bg); color: var(--fg);
  font-family: var(--body); font-size: 15px; line-height: 1.6;
}
a { color: inherit; }
h1, h2, h3, h4 { font-family: var(--head); line-height: 1.15; margin: 0; }
.wrap { max-width: 1040px; margin: 0 auto; padding: 24px 16px 56px;
  display: grid; gap: 28px; }
.site { display: flex; justify-content: space-between; align-items: center;
  gap: 12px; color: var(--muted); font-size: 13px; }
.site a { text-decoration: none; }
.site .brand { font-family: var(--head); font-weight: 700; font-size: 16px;
  color: var(--fg); }
button { background: var(--surface); color: var(--fg); border: 1px solid var(--line);
  border-radius: 6px; padding: 4px 10px; font: inherit; font-size: 13px;
  cursor: pointer; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.head { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 24px;
  align-items: center; }
.head h1 { font-size: clamp(30px, 5vw, 44px); }
.head .yr { color: var(--muted); font-weight: 500; }
.head p { color: var(--muted); max-width: 65ch; margin: 10px 0 0; }
.minibox { display: grid; justify-items: center; gap: 2px; }
.miniscore { font-family: var(--head); font-weight: 700; font-size: 28px;
  line-height: 1; font-variant-numeric: tabular-nums; }
.miniscore.none { font-size: 14px; font-weight: 500; color: var(--muted); }
svg.hex.mini { width: 150px; height: 150px; }
@media (max-width: 520px) { svg.hex.mini { width: 100px; height: 100px; } }
.card { background: var(--surface); border: 1px solid var(--line);
  border-radius: 12px; padding: 20px; }
.card h2 { font-size: 22px; margin-bottom: 10px; }
.nutshell { display: grid; grid-template-columns: minmax(0, 2fr) minmax(0, 1fr);
  gap: 28px; }
.nutshell p { margin: 0 0 12px; max-width: 65ch; }
.card.nutshell { background: none; border: 0; border-radius: 0; position: relative;
  padding: 0; margin: 0 4px; gap: 0;
  --ext: max(0px, min(160px, calc((100vw - 100%) / 2 - 24px))); }
.card.nutshell::before, .card.nutshell::after { content: ""; position: absolute;
  left: calc(-1 * var(--ext)); right: calc(-1 * var(--ext)); height: 1px;
  background: var(--line); pointer-events: none; }
.card.nutshell::before { top: 0; }
.card.nutshell::after { bottom: 0; }
.card.nutshell > div { padding: 22px 28px 22px 0; }
.card.nutshell > .facts { padding: 22px 0 22px 28px;
  border-left: 1px solid var(--line); }
.card.nutshell .facts div:first-child { border-top: 0; padding-top: 0; }
.facts { margin: 0; display: grid; gap: 12px; align-content: start; font-size: 14px; }
.facts div { border-top: 1px solid var(--line); padding-top: 8px; }
.facts dt { color: var(--muted); font-size: 12px; text-transform: uppercase;
  letter-spacing: 0.06em; }
.facts dd { margin: 2px 0 0; }
.top { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  gap: 0; align-items: stretch; }
.top > .card { background: none; border: 0; border-radius: 0;
  padding: 20px 28px 20px 0; }
.top > .card + .card { border-left: 1px solid var(--line); padding: 20px 0 20px 28px; }
@media (max-width: 760px) {
  .top, .nutshell { grid-template-columns: minmax(0, 1fr); }
  .top > .card { padding-right: 0; }
  .card.nutshell > div { padding-right: 0; }
  .card.nutshell > .facts { border-left: 0; border-top: 1px solid var(--line);
    padding: 22px 0; }
  .top > .card + .card { border-left: 0; border-top: 1px solid var(--line);
    padding: 20px 0 0; }
}
.score .num { font-family: var(--head); font-weight: 700; font-size: 64px;
  line-height: 1; font-variant-numeric: tabular-nums; }
.score .num.none { font-size: 28px; color: var(--muted); font-weight: 500; }
.need { color: var(--muted); font-size: 13px; margin: 8px 0 0; }
.meter { margin-top: 14px; height: 6px; border-radius: 3px; background: var(--line);
  overflow: hidden; }
.meter i { display: block; height: 100%; background: var(--accent); }
.scale { display: flex; justify-content: space-between; color: var(--muted);
  font-size: 12px; margin-top: 6px; }
svg.hex { width: 100%; height: auto; display: block; }
svg.hex text { font-family: var(--body); fill: var(--fg); font-size: 12.5px;
  font-weight: 500; }
.ring { fill: none; stroke: var(--line); stroke-width: 1; }
.proj-shape { fill: var(--shape); stroke: var(--accent); stroke-width: 1.6;
  stroke-dasharray: 5 4; stroke-linejoin: round; }
.shape { fill: var(--shape); stroke: none; }
.shape.hollow { fill: none; }
.seg { stroke: var(--accent); stroke-width: 2.2; stroke-linecap: round; }
.seg-open { stroke: var(--accent); stroke-width: 1.6; stroke-dasharray: 4 4;
  stroke-linecap: round; opacity: .8; }
svg.hex text.star { fill: var(--accent); font-size: 20px; font-weight: 700; }
.mini .seg { stroke-width: 4; }
.mini .proj-shape { stroke-width: 3; }
.mini .ring { stroke-width: 1.5; }
.pt { fill: var(--accent); }
.pt-clear { fill: var(--bg); stroke: var(--clear); stroke-width: 2.2; }
.pt-open { fill: var(--bg); stroke: var(--muted); stroke-width: 1.6;
  stroke-dasharray: 3 3; }
.pt-proj { fill: none; stroke: var(--accent); stroke-width: 2;
  stroke-dasharray: 3 3; }
.critique p { margin: 0 0 12px; max-width: 65ch; }
.note { color: var(--muted); font-size: 13px; margin: 0; }
.sect-h { font-size: 22px; }
.desc { position: relative;
  --dext: max(0px, min(160px, calc((100vw - 100%) / 2 - 24px)));
  left: calc(min(4px, var(--dext)) - var(--dext)); }
.aspects { display: grid; gap: 0; grid-template-columns: minmax(0, 1fr);
  border-top: 1px solid var(--line); }
.aspects .starnote { grid-column: 1 / -1; }
.starnote { color: var(--muted); font-size: 12.5px; margin: 8px 16px 0; }
.aspect { border-bottom: 1px solid var(--line); }
.aspect > summary { list-style: none; cursor: pointer; padding: 14px 16px;
  display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 4px 14px;
  align-items: center; }
.aspect > summary::-webkit-details-marker { display: none; }
.chev { grid-row: 1 / span 2; grid-column: 1; justify-self: center; width: 9px;
  height: 9px; border-right: 2px solid var(--muted);
  border-bottom: 2px solid var(--muted); transform: translate(0, -3px) rotate(45deg);
  transition: transform 0.18s ease, border-color 0.18s ease; }
.aspect:not([open]) .chev { transform: translate(-2px, 0) rotate(-45deg); }
.aspect > summary:hover .chev { border-color: var(--accent); }
.aspect h3 { font-size: 17px; grid-column: 2; }
.aspect .q { color: var(--muted); font-size: 13px; grid-column: 2; }
.badge { font-family: var(--head); font-weight: 700; font-size: 22px;
  font-variant-numeric: tabular-nums; grid-row: 1 / span 2; grid-column: 3;
  text-align: right; }
.badge.dim { color: var(--muted); }
.badge.clear { color: var(--clear); }
.badge sup { font-size: 13px; margin-left: 2px; }
.body { padding: 0 16px 16px; display: grid; gap: 14px; }
.why { margin: 0; font-size: 14.5px; }
.reason { margin: 0; color: var(--muted); font-size: 14px; }
.ind { border-top: 1px solid var(--line); padding-top: 12px; display: grid; gap: 6px; }
.ind h4 { font-size: 15px; font-weight: 600; display: flex;
  justify-content: space-between; gap: 12px; }
.ind h4 span { color: var(--muted); font-variant-numeric: tabular-nums;
  font-weight: 500; }
.ind p { margin: 0; color: var(--muted); font-size: 14px; }
blockquote { margin: 0; padding-left: 12px; border-left: 2px solid var(--line);
  font-size: 13.5px; }
blockquote.excluded { text-decoration: line-through; opacity: 0.6; }
blockquote cite { display: block; font-style: normal; color: var(--muted);
  font-size: 12px; margin-top: 2px; }
.aims { margin: 0; padding-left: 18px; display: grid; gap: 14px; }
.aims a { color: var(--muted); font-size: 13px; }
.foot { color: var(--muted); font-size: 13px; border-top: 1px solid var(--line);
  padding-top: 16px; display: flex; gap: 8px 24px; flex-wrap: wrap; }
.tag { border: 1px solid var(--line); border-radius: 999px; padding: 2px 10px; }
.search { width: 100%; max-width: 420px; background: var(--surface);
  color: var(--fg); border: 1px solid var(--line); border-radius: 8px;
  padding: 10px 12px; font: inherit; }
.intro h1 { font-size: clamp(30px, 5vw, 44px); }
.intro p { color: var(--muted); max-width: 65ch; margin: 10px 0 14px; }
.plist { display: grid; gap: 12px; }
.pcard { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 16px;
  align-items: center; padding: 10px 0; text-decoration: none; color: var(--fg);
  transition: color 0.18s ease; }
.pcard:hover, .pcard:focus-visible { color: var(--accent); }
.pcard svg.hex.mini { width: 84px; height: 84px; }
.pcard h3 { font-size: 18px; }
.pcard h3 span { color: inherit; font-weight: 500; }
.pcard p { margin: 4px 0 0; color: inherit; font-size: 14px; }
.pcard .pscore small { color: inherit; }
.pscore { text-align: right; font-family: var(--head); font-weight: 700;
  font-size: 30px; font-variant-numeric: tabular-nums; }
.pscore small { display: block; font-family: var(--body); font-weight: 400;
  font-size: 12px; color: var(--muted); }
.group-h { font-size: 15px; color: var(--muted); font-weight: 500;
  margin: 8px 0 10px; }
@media (max-width: 520px) {
  .pcard { grid-template-columns: auto minmax(0, 1fr); }
  .pscore { grid-column: 1 / -1; text-align: left; }
}
"""

HEAD_SCRIPT = (
    "var t=null;try{t=localStorage.getItem('theme')}catch(e){}"
    "if(!t){try{var m=document.cookie.match(/(?:^|; )theme=(dark|light)/);"
    "if(m)t=m[1]}catch(e){}}"
    "if(t==='dark'||t==='light')document.documentElement.dataset.theme=t;"
)
THEME_SCRIPT = """
(function () {
  var btn = document.getElementById('theme');
  if (!btn) return;
  var root = document.documentElement;
  function stored() {
    var t = null;
    try { t = localStorage.getItem('theme'); } catch (e) {}
    if (!t) {
      try {
        var m = document.cookie.match(/(?:^|; )theme=(dark|light)/);
        if (m) t = m[1];
      } catch (e) {}
    }
    return t === 'dark' || t === 'light' ? t : null;
  }
  function now() {
    return root.dataset.theme ||
      (window.matchMedia && matchMedia('(prefers-color-scheme: light)').matches
        ? 'light' : 'dark');
  }
  function label() { btn.textContent = now() === 'dark' ? 'Light mode' : 'Dark mode'; }
  function apply(t) { if (t) root.dataset.theme = t; label(); }
  btn.addEventListener('click', function () {
    var next = now() === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    try { localStorage.setItem('theme', next); } catch (e) {}
    try {
      document.cookie = 'theme=' + next + '; path=/; max-age=31536000; SameSite=Lax';
    } catch (e) {}
    label();
  });
  window.addEventListener('pageshow', function () { apply(stored()); });
  window.addEventListener('storage', function (e) {
    if (e.key === 'theme') apply(stored());
  });
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden) apply(stored());
  });
  label();
})();
"""
SEARCH_SCRIPT = """
(function () {
  var q = document.getElementById('q');
  if (!q) return;
  var items = [].slice.call(document.querySelectorAll('[data-text]'));
  var groups = [].slice.call(document.querySelectorAll('[data-group]'));
  var none = document.getElementById('none');
  function run() {
    var t = q.value.trim().toLowerCase(), shown = 0;
    items.forEach(function (el) {
      var ok = !t || el.dataset.text.indexOf(t) !== -1;
      el.hidden = !ok;
      if (ok) shown++;
    });
    groups.forEach(function (g) { g.hidden = !g.querySelector('[data-text]:not([hidden])'); });
    none.hidden = shown !== 0;
  }
  q.addEventListener('input', run);
})();
"""


TAGLINE = "The more the worrier"
ARROW = (
    "<svg class='arr' width='20' height='20' viewBox='0 0 24 24' aria-hidden='true'>"
    "<path d='M4 12h15'/><path d='M13 6l6 6-6 6'/></svg>"
)
HEXMARK = (
    "<svg width='18' height='18' viewBox='0 0 24 24' aria-hidden='true'>"
    "<path d='M12 2.5l8.2 4.75v9.5L12 21.5l-8.2-4.75v-9.5z'/></svg>"
)


def _json_script(element_id: str, data: object) -> str:
    """Data for a page script. <, > and & are escaped so the JSON cannot end
    the script element or start markup."""
    text = (
        json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
    return f"<script type='application/json' id='{element_id}'>{text}</script>"


def search_items(views: list[PolicyDetail]) -> list[dict]:
    """The header search list: name, year, slug and overall (None if unrated)."""
    return [
        {
            "slug": v.slug,
            "name": v.name,
            "year": v.year,
            "overall": v.overall_rating if v.rated else None,
        }
        for v in _ranked(views)
    ]


def _header(active: str | None, searchable: bool) -> str:
    def link(key: str, href: str, label: str) -> str:
        on = " on" if key == active else ""
        current = " aria-current='page'" if key == active else ""
        return f"<a class='lab lnk{on}' href='{href}'{current}>{label}</a>"

    search = ""
    panel = ""
    if searchable:
        search = (
            "<button id='srch-btn' class='lab lnk' type='button' "
            "aria-expanded='false' aria-controls='srch'>"
            "<svg width='15' height='15' viewBox='0 0 24 24' aria-hidden='true' "
            "style='fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round'>"
            "<circle cx='11' cy='11' r='7'/><line x1='16.5' y1='16.5' x2='21' y2='21'/>"
            "</svg>Search</button>"
        )
        panel = (
            "<div id='srch' class='srch' hidden>"
            "<label class='lab' for='srch-q' style='color:var(--muted)'>"
            "Search policies</label>"
            "<input id='srch-q' type='search' autocomplete='off' "
            "placeholder='GST, Agnipath, farm laws…'>"
            "<ol></ol><p class='msg' hidden>No policy matches that search.</p></div>"
        )
    return (
        "<header class='hdr'><div class='hdr-in'>"
        f"<a class='brand2' href='/'>{HEXMARK}critiSizer"
        f"<span class='tagline'>{escape(TAGLINE)}</span></a>"
        "<nav class='nav2' aria-label='Main'>"
        f"{search}{link('rate', '/rate', 'Rate it yourself')}"
        f"{link('compare', '/compare', 'Compare')}"
        "<button id='theme' class='lab lnk' type='button'>Light mode</button>"
        f"</nav></div>{panel}</header>"
    )


def _site_footer() -> str:
    return (
        "<footer class='foot2'><div><p style='margin:0'>critiSizer · "
        f"{escape(TAGLINE)}</p><nav aria-label='Footer'>"
        "<a class='lnk' href='/'>Policies</a>"
        "<a class='lnk' href='/rate'>Rate it yourself</a>"
        "<a class='lnk' href='/compare'>Compare</a></nav></div>"
        "<p class='wordmark' aria-hidden='true'>critiSizer</p></footer>"
    )


def layout(
    title: str,
    body: str,
    *,
    search: bool = False,
    active: str | None = None,
    wide: bool = False,
    items: list[dict] | None = None,
    data: dict | None = None,
    motion: bool = False,
) -> str:
    """The page shell. `wide` pages (Home, Compare, Rate) run edge to edge;
    policy pages keep the narrow reading column. `items` feeds the header
    search; `data` feeds the interactive page script; `motion` adds the
    policy page animations."""
    script = THEME_SCRIPT + (SEARCH_SCRIPT if search else "")
    if items is not None:
        script += SITE_JS
    if data is not None:
        script += PAGES_JS
    if motion:
        script += POLICY_JS
    main = (
        f"<main class='page'>{body}</main>"
        if wide
        else f"<div class='wrap'>{body}</div>"
    )
    return (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width, initial-scale=1'>"
        "<meta name='color-scheme' content='dark light'>"
        f"<title>{escape(title)}</title>"
        "<link rel='preconnect' href='https://fonts.googleapis.com'>"
        "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?"
        "family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700"
        "&display=swap'>"
        f"<script>{HEAD_SCRIPT}</script><style>{CSS}{SITE_CSS}{POLICY_CSS if motion else ''}</style></head><body>"
        f"{_header(active, items is not None)}{main}{_site_footer()}"
        f"{_json_script('cz-search', items) if items is not None else ''}"
        f"{_json_script('cz-data', data) if data is not None else ''}"
        f"<script>{script}</script></body></html>"
    )


# ------------------------------------------------------------------ pages


def _footer(view: PolicyDetail) -> str:
    """Just the scope note. The tags, aspect count, source depth, people's
    rating line and the AI-drafted note are not shown on the policy page."""
    return f"<footer class='foot'><span>{escape(SCOPE_NOTE)}</span></footer>"


def policy_html(view: PolicyDetail, extras: PageExtras, needed: int) -> str:
    """Body of a policy page. `needed` is how many assessed aspects a rating takes."""
    rated = view.rated and view.overall_rating is not None
    mini_score = (
        f"<div class='miniscore'>{view.overall_rating:.1f}</div>"
        if rated
        else "<div class='miniscore none'>Not yet rated</div>"
    )
    head = (
        "<header class='head'><div>"
        f"<h1>{escape(view.name)} <span class='yr'>({view.year})</span></h1>"
        f"<p>{escape(view.summary or '')}</p></div>"
        f"<div class='minibox'>{hexagon_svg(view.aspects, mini=True)}"
        f"{mini_score}</div></header>"
    )

    paragraphs = extras.description or ([view.summary] if view.summary else [])
    nutshell = (
        "<section class='card nutshell'><div><h2>The policy: In a nutshell</h2>"
        f"{''.join(f'<p>{escape(p)}</p>' for p in paragraphs)}</div>"
        f"<dl class='facts'>{_facts_html(view, extras)}</dl></section>"
    )

    if rated:
        score = (
            f"<div class='score'><span class='num'>{view.overall_rating:.1f}</span>"
            "</div><div class='meter' aria-hidden='true'>"
            f"<i style='width:{view.overall_rating:.1f}%'></i></div>"
            "<div class='scale'><span>0 &middot; little documented criticism</span>"
            "<span>100 &middot; a lot</span></div>"
        )
    elif view.scored:
        score = (
            "<div class='score'><span class='num none'>Not yet rated</span></div>"
            f"<p class='need'>A rating needs {needed} aspects assessed on documented "
            f"evidence. {view.aspects_assessed} so far.</p>"
        )
    else:
        score = (
            "<div class='score'><span class='num none'>Not yet scored</span></div>"
            "<p class='need'>Scores appear here once documented evidence has been "
            "collected and reviewed.</p>"
        )
    top = (
        "<section class='top'><div class='card'>"
        f"{score}{hexagon_svg(view.aspects)}</div>"
        "<div class='card critique'><h2>A brief critique</h2>"
        f"{critique_html(view, extras)}"
        "<p class='note'>Built only from the reviewed findings below.</p></div>"
        "</section>"
    )

    cards = ""
    if view.aspects:
        ordered = sorted(view.aspects, key=_aspect_sort_key)
        cards = "".join(
            aspect_card(a, extras.aspect_summaries.get(a.code)) for a in ordered
        )
        if any(a.status == "projected" for a in view.aspects):
            cards += (
                "<p class='starnote'>&#9733; Projected value. "
                "The basis is stated in its box.</p>"
            )
        cards = (
            "<div class='desc'><h2 class='sect-h'>Description</h2>"
            f"<section class='aspects'>{cards}</section></div>"
        )

    other = ""
    if extras.aims:
        items = "".join(
            f"<li>{escape(text)} <a href='{_href(url)}' rel='noopener'>Source</a></li>"
            for text, url in extras.aims
        )
        other = (
            "<section class='card'><h2>The other side</h2>"
            "<p class='note'>What the government said the policy was for. Shown "
            f"for context and not scored.</p><ul class='aims'>{items}</ul></section>"
        )

    crumb = (
        "<p class='note'><a href='/'>&larr; All policies</a></p>"
    )
    return f"{crumb}{head}{nutshell}{top}{cards}{other}{_footer(view)}"


def _ranked(views: list[PolicyDetail]) -> list[PolicyDetail]:
    """Rated policies first, highest rating first; then the rest by progress."""
    rated = sorted(
        (v for v in views if v.rated and v.overall_rating is not None),
        key=lambda v: (-(v.overall_rating or 0), v.name),
    )
    rest = sorted(
        (v for v in views if not (v.rated and v.overall_rating is not None)),
        key=lambda v: (-v.aspects_assessed, v.name),
    )
    return rated + rest


STATE = {
    "scored": "scored",
    "no_negative_evidence": "none",
    "projected": "projected",
    "too_early": "early",
}


def _axis(aspect: AspectScoreOut | None) -> dict:
    """One axis for the page script: s = scored | none | projected | early | na,
    v = its value (None when it has none), n = 'look again' month, find = the
    reviewed findings as [name, score, projected], highest first."""
    if aspect is None:
        return {"s": "na", "v": None, "n": None, "find": []}
    state = STATE.get(aspect.status, "na")
    value = _value(aspect)
    if value is not None:
        value = round(value, 1)
        value = int(value) if float(value).is_integer() else value
    findings = sorted(aspect.indicators, key=lambda i: -i.score)
    return {
        "s": state,
        "v": value,
        "n": aspect.review_date.strftime("%B %Y") if aspect.review_date else None,
        "find": [
            [
                ind.name,
                int(ind.score) if float(ind.score).is_integer() else ind.score,
                ind.evidence_status == "projected",
            ]
            for ind in findings
        ],
    }


def page_data(views: list[PolicyDetail]) -> dict:
    """Everything the Home hero, Compare and Rate scripts need, from the same
    view objects the policy pages use."""
    names = {}
    for view in views:
        for aspect in view.aspects:
            names.setdefault(aspect.code, aspect.name)
    policies = []
    for view in _ranked(views):
        by_code = {a.code: a for a in view.aspects}
        policies.append(
            {
                "slug": view.slug,
                "name": view.name,
                "year": view.year,
                "overall": view.overall_rating if view.rated else None,
                "assessed": view.aspects_assessed,
                "ax": [_axis(by_code.get(code)) for code, _ in ORDER],
            }
        )
    return {
        "codes": [code for code, _ in ORDER],
        "labels": [label for _, label in ORDER],
        "names": [names.get(code, label) for code, label in ORDER],
        "questions": [QUESTIONS[code] for code, _ in ORDER],
        "policies": policies,
    }


def _disclaimer() -> str:
    return (
        "<p class='msg' style='max-width:720px'>"
        f"{escape(DISCLAIMER)}</p>"
    )


def home_html(views: list[PolicyDetail], needed: int) -> str:
    ranked = _ranked(views)
    rated = [v for v in ranked if v.rated and v.overall_rating is not None]

    hero = (
        "<section class='gridbg'><div class='glow' aria-hidden='true' "
        "style='right:4%;top:6%;width:720px;height:720px'></div>"
        "<div class='hero'><div class='rise'>"
        "<p class='lab kick'>A scorecard of documented criticism</p>"
        "<h1 class='big'>Indian government policies,<br>"
        "<span>measured by their</span><br>criticism.</h1>"
        "<p class='lede'>A higher score means more documented criticism, from named "
        "sources. Six aspects per policy, every finding reviewed by a person.</p>"
        "<div class='ctas'>"
        f"<a class='lab btn' href='#policies'>Explore the policies {ARROW}</a>"
        f"<a class='lab lnk' href='/rate' style='color:var(--fg)'>Rate one yourself "
        f"{ARROW}</a></div></div>"
    )
    if rated:
        hero += (
            "<div class='herohex rise' style='animation-delay:150ms'>"
            "<svg id='hero-hex' viewBox='0 0 480 460' role='img' "
            "aria-label='Featured policy hexagon'></svg>"
            "<div class='heromet'><b id='hero-score'></b><span id='hero-name'></span></div>"
            "<div id='hero-dots' class='dots' role='group' "
            "aria-label='Featured policy'></div></div>"
        )
    hero += "</div></section>"

    marquee = ""
    if rated:
        names = "".join(
            f"<span>{escape(v.name)}<b>{v.overall_rating:.1f}</b><i>/</i></span>"
            for v in rated
        )
        marquee = f"<div class='marq' aria-hidden='true'><div>{names}{names}</div></div>"

    def row(i: int, view: PolicyDetail) -> str:
        if view.rated and view.overall_rating is not None:
            score = f"<span class='pscore'>{view.overall_rating:.1f}</span>"
            tag = "<span class='tag'>Rated</span>"
        elif view.scored:
            score = (
                "<span class='pscore'><small class='msg'>Not yet rated<br>"
                f"{view.aspects_assessed} of {needed} aspects</small></span>"
            )
            tag = "<span class='tag dim'>Not yet rated</span>"
        else:
            score = "<span class='pscore'><small class='msg'>Not yet scored</small></span>"
            tag = "<span class='tag dim'>Not yet scored</span>"
        text = escape(f"{view.name} {view.year} {view.summary or ''}".lower())
        return (
            f"<li data-text='{text}'><a class='prow' href='/policies/{escape(view.slug)}'>"
            f"<span class='num'>{i + 1:02d}</span>"
            f"{hexagon_svg(view.aspects, mini=True)}"
            f"<span class='body'><span class='tags'>{tag}{view.year}</span>"
            f"<h3>{escape(view.name)}</h3>"
            f"<p>{escape(view.summary or '')}</p></span>{score}{ARROW}</a></li>"
        )

    if not views:
        listing = "<p class='msg'>No policies yet. Run <code>scripts/seed.py</code>.</p>"
    else:
        listing = (
            f"<ol class='plist2' data-group='all'>"
            f"{''.join(row(i, v) for i, v in enumerate(ranked))}</ol>"
            "<p id='none' class='msg' hidden>No policy matches that search.</p>"
        )
    policies = (
        "<section id='policies' class='sec'><div class='listhead'><div>"
        "<p class='lab kick'>The policies</p>"
        f"<h2 class='h2'>{len(views)} policies.<br><span>Ranked by documented "
        "criticism.</span></h2></div>"
        "<div class='filter'><label class='lab' for='q' style='color:var(--muted)'>"
        "Filter the list</label><input id='q' class='uline' type='search' "
        "autocomplete='off' placeholder='Name, year or topic'></div></div>"
        f"{listing}</section>"
    )
    ways = (
        "<section class='sec' style='padding-top:24px'>"
        "<p class='lab kick'>Three ways in</p><div class='ways'>"
        "<div><span>01</span><h3>Read the<br>scorecard</h3><p>Six aspects per "
        "policy, each scored from reviewed findings with named sources. Projected "
        "and unassessed axes are shown, never hidden.</p>"
        f"<a class='lab lnk' href='#policies'>Browse policies {ARROW}</a></div>"
        "<div><span>02</span><h3>Rate it<br>yourself</h3><p>Set the six axes and "
        "watch your hexagon form over the editors', so you see where you disagree "
        "before you submit.</p>"
        f"<a class='lab lnk' href='/rate'>Start rating {ARROW}</a></div>"
        "<div><span>03</span><h3>Compare<br>two policies</h3><p>Overlay any two "
        "policies on one hexagon and see who drew more criticism, aspect by aspect, "
        "with the findings behind it.</p>"
        f"<a class='lab lnk' href='/compare'>Open compare {ARROW}</a></div>"
        f"</div>{_disclaimer()}</section>"
    )
    return f"{hero}{marquee}{policies}{ways}"


def _select(element_id: str, views: list[PolicyDetail], chosen: int) -> str:
    options = "".join(
        f"<option value='{i}'{' selected' if i == chosen else ''}>"
        f"{escape(v.name)} ({v.year}) · "
        f"{f'{v.overall_rating:.1f}' if v.rated and v.overall_rating is not None else 'not yet rated'}"
        "</option>"
        for i, v in enumerate(views)
    )
    return f"<select id='{element_id}' class='uline'>{options}</select>"


NOSCRIPT = (
    "<noscript><p class='msg'>This page needs JavaScript. Every score is also on "
    "the <a href='/'>policy pages</a>.</p></noscript>"
)


def compare_html(views: list[PolicyDetail]) -> str:
    ranked = _ranked(views)
    if len(ranked) < 2:
        return (
            "<section class='sec'><p class='lab kick'>Compare</p>"
            "<h1 class='big'>Nothing to compare yet.</h1>"
            "<p class='lede'>Compare needs at least two policies.</p></section>"
        )
    return (
        "<section class='gridbg'><div class='sec' style='padding-bottom:56px'>"
        "<div class='rise'><p class='lab kick'>Compare</p>"
        f"<h1 class='big' style='font-size:clamp(40px,5.4vw,72px)'>"
        f"<em id='nameA' class='cA' style='font-style:normal'>{escape(ranked[0].name)}</em>"
        "<br><span>versus</span> "
        f"<em id='nameB' class='cB' style='font-style:normal'>{escape(ranked[1].name)}</em>"
        "</h1></div>"
        "<div class='pick rise' style='animation-delay:100ms'>"
        "<div><label class='lab cA' for='pa'><span class='dotA'></span>Policy A</label>"
        f"{_select('pa', ranked, 0)}</div>"
        "<button id='swap' class='swap' type='button' aria-label='Swap the two policies'>"
        "<svg width='20' height='20' viewBox='0 0 24 24' aria-hidden='true' "
        "style='fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;"
        "stroke-linejoin:round'><path d='M7 7h12l-3-3'/><path d='M17 17H5l3 3'/></svg>"
        "</button>"
        "<div><label class='lab cB' for='pb'><span class='dotB'></span>Policy B</label>"
        f"{_select('pb', ranked, 1)}</div></div>{NOSCRIPT}</div></section>"
        "<section id='compare' class='split'>"
        "<div class='bighex rise' style='animation-delay:150ms'>"
        "<div class='glow' aria-hidden='true'></div>"
        "<svg id='cmp-hex' viewBox='0 0 460 440' role='img' "
        "aria-label='Two policies on one hexagon' style='position:relative'></svg>"
        "<div id='cmp-legend' class='legend'></div>"
        "<p class='hint'>Solid edges join counted scores. Dashed edges lead to "
        "projected values (*) or to open dots at the 50 mark for axes not assessed "
        "yet.</p></div>"
        "<div class='rows'><div class='rowshead'><span class='lab'>Six aspects</span>"
        "<span>Tap to compare · tap again to clear</span></div>"
        "<div id='cmp-rows' class='rowlist'></div>"
        "<div id='cmp-verdict' class='verdict' aria-live='polite'></div>"
        f"{_disclaimer()}</div></section>"
    )


def rate_html(views: list[PolicyDetail]) -> str:
    ranked = _ranked(views)
    if not ranked:
        return (
            "<section class='sec'><p class='lab kick blue'>Rate it yourself</p>"
            "<h1 class='big'>Nothing to rate yet.</h1></section>"
        )
    steps = "".join(
        f"<li><span>{i + 1:02d}</span>{label}</li>"
        for i, label in enumerate(("Pick a policy", "Set the six axes", "Submit"))
    )
    return (
        "<section class='gridbg'><div class='sec' style='padding-bottom:56px'>"
        "<div class='rise'><p class='lab kick blue'>Rate it yourself</p>"
        "<h1 class='big' style='font-size:clamp(40px,5.4vw,72px)'>How much criticism"
        "<br><span>does it deserve?</span></h1>"
        "<p class='lede'>Set each axis and your hexagon forms over the editors', so "
        "you see where you disagree before you submit. Our team and model verify "
        "every rating before it counts, and each person rates a policy once.</p></div>"
        f"<ol id='steps' class='steps rise' style='animation-delay:80ms'>{steps}</ol>"
        "<div class='rise' style='margin-top:40px;max-width:560px;"
        "animation-delay:120ms'><label class='lab' for='rp' "
        "style='color:var(--muted)'>Policy</label>"
        f"<select id='rp' class='uline rsel'>"
        + "".join(
            f"<option value='{i}'>{escape(v.name)} ({v.year})</option>"
            for i, v in enumerate(ranked)
        )
        + f"</select></div>{NOSCRIPT}</div></section>"
        "<section id='rate' class='split'>"
        "<div class='bighex rise' style='animation-delay:150ms'>"
        "<div class='glow' aria-hidden='true'></div>"
        "<svg id='rate-hex' viewBox='0 0 460 440' role='img' "
        "aria-label='Your hexagon over the editors' style='position:relative'></svg>"
        "<div class='legend'><div><b id='ed-ov' class='cA'></b><small>Editors</small>"
        "</div><div class='B'><b id='you-ov' class='cB'></b>"
        "<small>You · average of six</small></div></div></div>"
        "<div class='rows'><div class='rowshead'><span class='lab'>Six aspects</span>"
        "</div><div id='rate-rows' class='rowlist'></div>"
        "<div id='gap' class='panel' aria-live='polite'></div>"
        "<div id='auth' class='panel' hidden><p class='lab kick blue'>Sign in to "
        "submit</p><h2>One rating per person, per policy.</h2>"
        "<p>Your rating is locked once sent, and verified before it counts.</p>"
        "<div class='auth' style='margin-top:20px'>"
        "<div class='field'><label class='lab' for='em'>Email</label>"
        "<input id='em' class='uline' type='email' autocomplete='email'></div>"
        "<div class='field'><label class='lab' for='pw'>Password</label>"
        "<input id='pw' class='uline' type='password' "
        "autocomplete='current-password'></div></div>"
        "<div class='ctas' style='margin-top:28px'>"
        f"<button id='signin' class='lab btn blue' type='button'>Sign in {ARROW}"
        "</button><button id='signup' class='lab lnk' type='button'>"
        "Create an account</button></div>"
        "<p id='auth-msg' class='msg' hidden></p></div>"
        "<form id='send' class='panel' hidden>"
        "<div class='field'><label class='lab' for='cm'>Comment (optional)</label>"
        "<textarea id='cm' maxlength='1000' placeholder='What should the editors "
        "know? Say what happened, not what you feel.'></textarea>"
        "<small>Comments are not published. Our model and team check any factual "
        "claim; a verified one can become a reviewed finding.</small></div>"
        "<div class='field'><label class='lab' for='src'>Source link (optional)"
        "</label><input id='src' class='uline' type='url' maxlength='500' "
        "placeholder='https://'><small>A news report or official document that "
        "backs your comment.</small></div>"
        "<div class='ctas' style='margin-top:32px'>"
        f"<button class='lab btn blue' type='submit'>Submit my rating {ARROW}</button>"
        "<button id='from-editors' class='lab lnk' type='button'>Start from the "
        "editors' scores</button><button id='signout' class='lab lnk' "
        "type='button'>Sign out</button></div>"
        "<p id='rate-msg' class='msg' hidden></p></form>"
        "<div id='locked' class='panel' hidden><p class='lab kick blue'>Submitted</p>"
        "<h2></h2><p class='status'></p><div class='ctas' style='margin-top:28px'>"
        f"<a class='lab btn plain' href='/compare'>Compare it with another {ARROW}"
        "</a></div></div>"
        f"{_disclaimer()}</div></section>"
    )
