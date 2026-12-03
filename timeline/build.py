#!/usr/bin/env python3
"""Build the GitHub study timeline: aggregated data, SVG chart and README tables.

Usage:
  python3 build.py                      # render timeline.svg and README tables from data/
  python3 build.py --from-full <csv>    # first rebuild data/active-days.csv from the full
                                        # commit export (kept private, outside this repo)

Metric: active days. A day counts for an area when there is at least one commit
of that area on that day (a day with commits in two areas counts in both).
The profile and portfolio repositories are not study, so they stay out of the
columns and show up only as milestones.
Only the standard library is used.
"""
import csv
import sys
from collections import defaultdict
from datetime import date
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'data'

# Areas of the hubs folded into 8 chart groups (fixed order = stacking order = palette slot)
GROUPS = [
    ('web', 'Web', {'web'}),
    ('mobile', 'Mobile', {'mobile'}),
    ('backend', 'Backend', {'backend'}),
    ('algorithms', 'Algorithms', {'algorithms'}),
    ('ai', 'AI', {'ai'}),
    ('english', 'English', {'english'}),
    ('arch', 'Architecture & career', {'architecture', 'system-design', 'staff', 'career'}),
    ('other', 'Other', None),
]
OTHER_NOTE = 'cloud, design, games, finance, productivity, library'
NOT_STUDY = {'richardborgesdev', 'portfolio'}

# Reference categorical palette, validated (adjacent CVD ΔE ≥ 10, normal ≥ 20) in both modes
LIGHT = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2', '#ec4647']
DARK = ['#338ced', '#e76624', '#00a888', '#d28e05', '#e24d8b', '#0aac23', '#9887ef', '#eb6263']


def group_of(area):
    for key, _, areas in GROUPS:
        if areas and area in areas:
            return key
    return 'other'


# --- data -----------------------------------------------------------------

def rebuild_active_days(full_csv):
    """Full export (one row per commit, private) -> one row per day, repo and area."""
    counts = defaultdict(int)
    with open(full_csv, newline='') as f:
        for r in csv.DictReader(f):
            counts[(r['date'], r['repo'], r['area'])] += 1
    DATA.mkdir(exist_ok=True)
    with open(DATA / 'active-days.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['date', 'repo', 'area', 'commits'])
        for (d, repo, area), n in sorted(counts.items()):
            w.writerow([d, repo, area, n])
    print(f'{len(counts)} rows -> data/active-days.csv')


def read_csv(name):
    with open(DATA / name, newline='') as f:
        return list(csv.DictReader(f))


def quarter(d):
    return d.year, (d.month - 1) // 3 + 1


def load():
    days = defaultdict(set)  # (quarter, group) -> dates
    year_days = defaultdict(set)  # (year, group) -> dates
    all_days = set()
    commits = 0
    repos = set()
    for r in read_csv('active-days.csv'):
        if r['repo'] in NOT_STUDY:
            continue
        repos.add(r['repo'])
        d = date.fromisoformat(r['date'])
        g = group_of(r['area'])
        days[(quarter(d), g)].add(d)
        year_days[(d.year, g)].add(d)
        all_days.add(d)
        commits += int(r['commits'])
    return days, year_days, all_days, commits, len(repos)


# --- svg ------------------------------------------------------------------

W, H = 1000, 560
L, R = 80, 96          # plot left / right margins
TOP = 112              # career band y
BAND_H = 26
PLOT_T, PLOT_B = 168, 430
MILE_Y = 482


def svg(days, all_days, phases, milestones, n_repos):
    first, last = min(all_days), max(all_days)
    q0, q1 = quarter(first), quarter(last)
    quarters = []
    y, q = q0
    while (y, q) <= q1:
        quarters.append((y, q))
        y, q = (y, q + 1) if q < 4 else (y + 1, 1)
    slot = (W - L - R) / len(quarters)
    q_start = lambda yq: date(yq[0], 3 * yq[1] - 2, 1)
    q_next = lambda yq: (yq[0], yq[1] + 1) if yq[1] < 4 else (yq[0] + 1, 1)
    end = q_start(q_next(q1))

    def x_of(d):
        """Same scale as the columns: each quarter is one slot, days spread inside it."""
        if d < q_start(q0):
            return L
        if d >= end:
            return W - R
        qq = quarter(d)
        frac = (d - q_start(qq)).days / (q_start(q_next(qq)) - q_start(qq)).days
        return L + slot * (quarters.index(qq) + frac)
    bar_w = min(24, slot - 4)

    totals = [sum(len(days[(qq, g)]) for g, _, _ in GROUPS) for qq in quarters]
    top = max(totals)
    step = 20 if top <= 120 else 40
    y_max = ((top + step - 1) // step) * step
    y_of = lambda v: PLOT_B - (PLOT_B - PLOT_T) * v / y_max

    out = []
    a = out.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
      f'role="img" aria-labelledby="t d" font-family="system-ui, -apple-system, \'Segoe UI\', sans-serif">')
    a('<title id="t">GitHub study timeline</title>')
    a(f'<desc id="d">Active days per area and quarter, from {first} to {last}, with career phases and course milestones.</desc>')
    css = [':root{--bg:#ffffff;--ink:#191919;--ink2:#666666;--grid:#e7e7e7;--axis:#c2c2c2;'
           '--band1:#efefef;--band2:#e2e2e2;--mile:#191919;--mile-ink:#ffffff;']
    css += [f'--s{i}:{c};' for i, c in enumerate(LIGHT)]
    css.append('}@media (prefers-color-scheme: dark){:root{--bg:#191919;--ink:#efefef;--ink2:#9c9c9c;'
               '--grid:#303030;--axis:#474747;--band1:#2a2a2a;--band2:#383838;--mile:#efefef;--mile-ink:#191919;')
    css += [f'--s{i}:{c};' for i, c in enumerate(DARK)]
    css.append('}}')
    css.append('.ink{fill:var(--ink)}.ink2{fill:var(--ink2)}.grid{stroke:var(--grid)}.axis{stroke:var(--axis)}'
               + ''.join(f'.s{i}{{fill:var(--s{i})}}' for i in range(len(GROUPS))))
    a(f'<style>{"".join(css)}</style>')
    a(f'<rect width="{W}" height="{H}" rx="8" fill="var(--bg)"/>')

    # title + legend
    a(f'<text x="{L}" y="34" class="ink" font-size="18" font-weight="600">Where my study time went, quarter by quarter</text>')
    a(f'<text x="{L}" y="56" class="ink2" font-size="13">Days with at least one personal commit, per area · '
      f'{first:%Y-%m} to {last:%Y-%m}</text>')
    lx = L
    for i, (_, label, _) in enumerate(GROUPS):
        a(f'<rect x="{lx}" y="74" width="10" height="10" rx="2" class="s{i}"/>')
        a(f'<text x="{lx + 15}" y="83.5" class="ink2" font-size="12">{escape(label)}</text>')
        lx += 15 + 6.1 * len(label) + 20

    # career band
    a(f'<text x="{L - 8}" y="{TOP + BAND_H / 2 + 4}" class="ink2" font-size="11" text-anchor="end">career</text>')
    for i, p in enumerate(phases):
        x0 = x_of(date.fromisoformat(p['start']))
        x1 = x_of(date.fromisoformat(p['end'])) if p['end'] else x_of(end)
        w = x1 - x0 - 2
        a(f'<g><title>{escape(p["label"])} ({p["start"][:7]} → {p["end"][:7] or "now"})</title>'
          f'<rect x="{x0 + 1:.1f}" y="{TOP}" width="{w:.1f}" height="{BAND_H}" rx="4" '
          f'fill="var(--band{1 + i % 2})"/></g>')
        text = p['label']
        if 7 * len(text) + 12 < w:
            a(f'<text x="{x0 + 8:.1f}" y="{TOP + 17}" class="ink" font-size="12">{escape(text)}</text>')
        elif x0 + 7 * len(text) < W - 8:  # too narrow: label above, from the segment start
            a(f'<text x="{x0 + 1:.1f}" y="{TOP - 6}" class="ink" font-size="12">{escape(text)}</text>')
        else:  # too narrow and at the right edge: label above, ending at the segment end
            a(f'<text x="{x1:.1f}" y="{TOP - 6}" class="ink" font-size="12" text-anchor="end">{escape(text)}</text>')
        if i:
            a(f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="{TOP + BAND_H}" y2="{PLOT_B}" class="axis" stroke-width="1"/>')

    # grid + y axis
    for v in range(0, y_max + 1, step):
        yy = y_of(v)
        a(f'<line x1="{L}" x2="{W - R}" y1="{yy:.1f}" y2="{yy:.1f}" class="{"axis" if v == 0 else "grid"}" stroke-width="1"/>')
        a(f'<text x="{L - 8}" y="{yy + 4:.1f}" class="ink2" font-size="11" text-anchor="end">{v}</text>')
    a(f'<text x="{L - 40}" y="{(PLOT_T + PLOT_B) / 2}" class="ink2" font-size="11" text-anchor="middle" '
      f'transform="rotate(-90 {L - 40} {(PLOT_T + PLOT_B) / 2})">active days</text>')

    # stacked columns: 2px surface gap between segments, 4px rounded top on the last one
    for qi, qq in enumerate(quarters):
        cx = L + slot * qi + slot / 2
        x = cx - bar_w / 2
        base = 0
        segs = [(i, len(days[(qq, g)])) for i, (g, _, _) in enumerate(GROUPS) if days[(qq, g)]]
        for si, (i, v) in enumerate(segs):
            y0, y1 = y_of(base), y_of(base + v)
            h = y0 - y1 - (2 if si else 0)
            if h <= 0.5:
                base += v
                continue
            yb = y0 - (2 if si else 0)
            label = f'{qq[0]} T{qq[1]} · {GROUPS[i][1]}: {v} days'
            if si == len(segs) - 1:
                r = min(4, h / 2)
                d = (f'M{x:.1f},{yb:.1f} V{yb - h + r:.1f} Q{x:.1f},{yb - h:.1f} {x + r:.1f},{yb - h:.1f} '
                     f'H{x + bar_w - r:.1f} Q{x + bar_w:.1f},{yb - h:.1f} {x + bar_w:.1f},{yb - h + r:.1f} V{yb:.1f} Z')
                a(f'<path d="{d}" class="s{i}"><title>{escape(label)}</title></path>')
            else:
                a(f'<rect x="{x:.1f}" y="{yb - h:.1f}" width="{bar_w:.1f}" height="{h:.1f}" class="s{i}">'
                  f'<title>{escape(label)}</title></rect>')
            base += v

    # x axis: year labels centered on their quarters, ticks at year starts
    years = sorted({qq[0] for qq in quarters})
    for yv in years:
        idx = [qi for qi, qq in enumerate(quarters) if qq[0] == yv]
        xs = L + slot * idx[0]
        xm = L + slot * (idx[0] + idx[-1] + 1) / 2
        a(f'<line x1="{xs:.1f}" x2="{xs:.1f}" y1="{PLOT_B}" y2="{PLOT_B + 6}" class="axis" stroke-width="1"/>')
        a(f'<text x="{xm:.1f}" y="{PLOT_B + 20}" class="ink2" font-size="12" text-anchor="middle">{yv}</text>')

    # milestones: numbered dots at their date; dots that would touch stack downward
    a(f'<text x="{L - 8}" y="{MILE_Y + 4}" class="ink2" font-size="11" text-anchor="end">milestones</text>')
    a(f'<line x1="{L}" x2="{W - R}" y1="{MILE_Y}" y2="{MILE_Y}" class="grid" stroke-width="1"/>')
    placed = []
    for n, m in enumerate(milestones, 1):
        x = x_of(date.fromisoformat(m['date']))
        level = 0
        while any(abs(px - x) < 19 and pl == level for px, pl in placed):
            level += 1
        placed.append((x, level))
        y = MILE_Y + level * 19 if level < 3 else MILE_Y + (level % 3) * 19
        a(f'<g><title>{n}. {escape(m["label"])} ({m["date"][:7]})</title>'
          f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="var(--mile)" stroke="var(--bg)" stroke-width="2"/>'
          f'<text x="{x:.1f}" y="{y + 3.5}" fill="var(--mile-ink)" font-size="10" font-weight="600" '
          f'text-anchor="middle">{n}</text></g>')

    a(f'<text x="{L}" y="{H - 14}" class="ink2" font-size="11">Other: {OTHER_NOTE}. '
      f'Milestones are listed in the README. Source: {len(all_days)} active days in {n_repos} personal repositories.</text>')
    a('</svg>')
    return '\n'.join(out)


# --- README tables --------------------------------------------------------

def tables(year_days, milestones):
    years = sorted({y for y, _ in year_days})
    head = '| Year | ' + ' | '.join(label for _, label, _ in GROUPS) + ' | Total |'
    rows = [head, '|' + '---|' * (len(GROUPS) + 2)]
    for y in years:
        vals = [len(year_days[(y, g)]) for g, _, _ in GROUPS]
        rows.append(f'| {y} | ' + ' | '.join(str(v) if v else '·' for v in vals) + f' | {sum(vals)} |')
    mrows = ['| # | When | Milestone |', '|---|---|---|']
    for n, m in enumerate(milestones, 1):
        mrows.append(f'| {n} | {m["date"][:7]} | {m["label"]} |')
    return '\n'.join(rows), '\n'.join(mrows)


def replace_block(text, name, content):
    start, end = f'<!-- {name}:start -->', f'<!-- {name}:end -->'
    if start not in text:
        return text
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    return f'{head}{start}\n{content}\n{end}{tail}'


def main(argv):
    if len(argv) >= 2 and argv[0] == '--from-full':
        rebuild_active_days(argv[1])
    days, year_days, all_days, commits, n_repos = load()
    phases = read_csv('career.csv')
    milestones = sorted(read_csv('milestones.csv'), key=lambda m: m['date'])
    (HERE / 'timeline.svg').write_text(svg(days, all_days, phases, milestones, n_repos))
    readme = HERE / 'README.md'
    if readme.exists():
        by_year, miles = tables(year_days, milestones)
        text = replace_block(readme.read_text(), 'by-year', by_year)
        readme.write_text(replace_block(text, 'milestones', miles))
    print(f'{commits} commits, {len(all_days)} active days -> timeline.svg')


if __name__ == '__main__':
    main(sys.argv[1:])
