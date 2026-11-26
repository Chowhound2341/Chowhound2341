#!/usr/bin/env python3
"""Swiss-Bauhaus Pixel Poster for Chowhound2341. Adapted from Furina-he/GitSkins (MIT).
Run with Python 3.10+; no third-party dependencies.
"""
from __future__ import annotations
from pathlib import Path
import json
import xml.etree.ElementTree as ET
from html import escape
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

FONT_SANS = ('"Inter Tight", -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", "Noto Sans CJK SC", '
 '"Helvetica Neue", Arial, sans-serif')

FONT_MONO = '"JetBrains Mono", "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace'

GLYPHS_9 = {'+': ['......', '..##..', '..##..', '######', '######', '..##..', '..##..', '......', '......'],
 '-': ['....', '....', '....', '####', '####', '....', '....', '....', '....'],
 '0': ['.#####.',
       '#######',
       '##...##',
       '##..###',
       '##.#.##',
       '###..##',
       '##...##',
       '#######',
       '.#####.'],
 '1': ['..##..', '.###..', '####..', '..##..', '..##..', '..##..', '..##..', '######', '######'],
 '2': ['.#####.',
       '#######',
       '##...##',
       '....##.',
       '..###..',
       '.###...',
       '##.....',
       '#######',
       '#######'],
 '3': ['.#####.',
       '#######',
       '##...##',
       '...###.',
       '...###.',
       '.....##',
       '##...##',
       '#######',
       '.#####.'],
 '4': ['....##.',
       '...###.',
       '..####.',
       '.##.##.',
       '##..##.',
       '#######',
       '#######',
       '....##.',
       '....##.'],
 'A': ['..###..',
       '.#####.',
       '##...##',
       '##...##',
       '#######',
       '#######',
       '##...##',
       '##...##',
       '##...##'],
 'C': ['.#####.',
       '#######',
       '##.....',
       '##.....',
       '##.....',
       '##.....',
       '##.....',
       '#######',
       '.#####.'],
 'E': ['#######',
       '#######',
       '##.....',
       '######.',
       '######.',
       '##.....',
       '##.....',
       '#######',
       '#######'],
 'F': ['#######',
       '#######',
       '##.....',
       '######.',
       '######.',
       '##.....',
       '##.....',
       '##.....',
       '##.....'],
 'H': ['##...##',
       '##...##',
       '##...##',
       '#######',
       '#######',
       '##...##',
       '##...##',
       '##...##',
       '##...##'],
 'I': ['######', '######', '..##..', '..##..', '..##..', '..##..', '..##..', '######', '######'],
 'M': ['##...##',
       '###.###',
       '#######',
       '##.#.##',
       '##...##',
       '##...##',
       '##...##',
       '##...##',
       '##...##'],
 'N': ['##...##',
       '###..##',
       '####.##',
       '#######',
       '##.####',
       '##..###',
       '##...##',
       '##...##',
       '##...##'],
 'P': ['######.',
       '#######',
       '##...##',
       '#######',
       '######.',
       '##.....',
       '##.....',
       '##.....',
       '##.....'],
 'R': ['######.',
       '#######',
       '##...##',
       '#######',
       '######.',
       '##..##.',
       '##...##',
       '##...##',
       '##...##'],
 'U': ['##...##',
       '##...##',
       '##...##',
       '##...##',
       '##...##',
       '##...##',
       '##...##',
       '#######',
       '.#####.']}

THEMES = {'dark': {'accent': '#38BDF8',
          'bg': '#101115',
          'border': '#2E313D',
          'btn_bg': '#14161C',
          'btn_border': '#2E313D',
          'btn_primary_bg': '#38BDF8',
          'btn_primary_border': '#2E313D',
          'btn_primary_dot': '#0A0A0A',
          'btn_primary_fg': '#0A0A0A',
          'card_bg': '#101115',
          'hero_weave_bg': '#14243A',
          'hero_weave_fg': '#1F3C63',
          'portrait_bg': '#181A22',
          'portrait_shadow': '#0A0A0A',
          'rule_soft': '#232631',
          'surface': '#16181F',
          'text': '#F4F4F6',
          'text_muted': '#7C8091',
          'text_sub': '#B4B6C2'},
 'light': {'accent': '#00A3CC',
           'bg': '#FAF9F5',
           'border': '#0A0A0A',
           'btn_bg': '#FFFFFF',
           'btn_border': '#0A0A0A',
           'btn_primary_bg': '#0A0A0A',
           'btn_primary_border': '#0A0A0A',
           'btn_primary_dot': '#38BDF8',
           'btn_primary_fg': '#FFFFFF',
           'card_bg': '#FFFFFF',
           'hero_weave_bg': '#7CC4FA',
           'hero_weave_fg': '#4CA4EC',
           'portrait_bg': '#FFFDF8',
           'portrait_shadow': '#0A0A0A',
           'rule_soft': '#D4D4D8',
           'surface': '#FFFFFF',
           'text': '#0A0A0A',
           'text_muted': '#71717A',
           'text_sub': '#3F3F46'}}

def fmt(n: float) -> str:
    s = f"{n:.1f}"
    return s[:-2] if s.endswith(".0") else s

def pixel_text_path(
    text: str, x: float, y: float, cw: float, ch: float, gap_cols: float = 2.0
) -> tuple[str, float]:
    """Build merged horizontal-run SVG path for 9-row pixel display text."""
    parts: list[str] = []
    cur_x = x
    for idx, ch_char in enumerate(text):
        glyph = GLYPHS_9[ch_char]
        cols = len(glyph[0])
        for r, row in enumerate(glyph):
            c = 0
            while c < cols:
                if row[c] == "#":
                    start = c
                    while c < cols and row[c] == "#":
                        c += 1
                    rx = cur_x + start * cw
                    ry = y + r * ch
                    rw = (c - start) * cw
                    parts.append(f"M{rx:.1f} {ry:.1f}h{rw:.1f}v{ch:.1f}h-{rw:.1f}z")
                else:
                    c += 1
        cur_x += cols * cw
        if idx < len(text) - 1:
            cur_x += gap_cols * cw
    return "".join(parts), cur_x - x

def grid_to_paths(
    grid: list[str],
    palette: dict[str, str],
    ox: float,
    oy: float,
    px: float,
) -> str:
    """Convert a character pixel-art grid into color-grouped crisp SVG <path> elements."""
    by_color: dict[str, list[str]] = {}
    for r, row in enumerate(grid):
        c = 0
        n = len(row)
        while c < n:
            sym = row[c]
            if sym != "." and sym in palette:
                start = c
                while c < n and row[c] == sym:
                    c += 1
                rx = ox + start * px
                ry = oy + r * px
                rw = (c - start) * px
                by_color.setdefault(palette[sym], []).append(
                    f"M{fmt(rx)} {fmt(ry)}h{fmt(rw)}v{fmt(px)}h-{fmt(rw)}z"
                )
            else:
                c += 1
    out = []
    for color, segs in by_color.items():
        out.append(f'<path fill="{color}" d="{"".join(segs)}"/>')
    return '<g shape-rendering="crispEdges">' + "".join(out) + "</g>"

def weave_svg(
    kind: str, x: int, y: int, w: int, h: int, bg: str, fg: str, cell: int = 6
) -> str:
    """Generate crisp orthogonal pixel weave pattern (plus, cross, tartan, basket)."""
    cols = (w + cell - 1) // cell
    rows = (h + cell - 1) // cell

    def hit(r: int, c: int) -> bool:
        if kind == "plus":
            # Staggered 3x3 plus tiles inside a 6x6 repeat
            rm, cm = r % 6, c % 6
            in_a = (rm == 1 and cm in (0, 1, 2)) or (cm == 1 and rm in (0, 1, 2))
            in_b = (rm == 4 and cm in (3, 4, 5)) or (cm == 4 and rm in (3, 4, 5))
            return in_a or in_b
        if kind == "cross":
            # Crisp Swiss cross-hatch grid (period 4)
            return (r % 4 == 1) or (c % 4 == 1)
        if kind == "tartan":
            # Diagonal stepped pixel weave (period 4)
            rm, cm = r % 4, c % 4
            if rm == 0:
                return cm in (2, 3)
            if rm == 1:
                return cm in (1, 2, 3)
            return cm in (0, 1)
        if kind == "basket":
            # Bauhaus woven basket (period 8)
            rm, cm = r % 8, c % 8
            if rm in (0, 2):
                return cm in (0, 1, 2, 3, 4, 6)
            if rm in (1, 3):
                return cm in (4, 6)
            if rm in (4, 6):
                return cm in (0, 2, 4, 5, 6, 7)
            return cm in (0, 2)
        raise ValueError(f"Unknown weave: {kind}")

    segs: list[str] = []
    for r in range(rows):
        ry = y + r * cell
        rh = min(cell, y + h - ry)
        c = 0
        while c < cols:
            if hit(r, c):
                start = c
                while c < cols and hit(r, c):
                    c += 1
                rx = x + start * cell
                rw = min((c - start) * cell, x + w - rx)
                segs.append(f"M{rx} {ry}h{rw}v{rh}h-{rw}z")
            else:
                c += 1
    return (
        f'<g shape-rendering="crispEdges">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>'
        f'<path fill="{fg}" d="{"".join(segs)}"/>'
        f"</g>"
    )

def build_button_primary(mode: str, label: str, width: int, aria: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="30" viewBox="0 0 {width} 30" role="img" aria-label="{aria}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" fill="{t["btn_primary_bg"]}" stroke="{t["btn_primary_border"]}" stroke-width="1"/>
  <rect x="11" y="12" width="6" height="6" fill="{t["btn_primary_dot"]}" shape-rendering="crispEdges"/>
  <text x="24" y="19" font-family='{FONT_MONO}' font-size="11.5" font-weight="700" fill="{t["btn_primary_fg"]}">{label} &#8599;</text>
</svg>
"""

def build_button_secondary(
    mode: str, tag: str, label: str, width: int, aria: str
) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="30" viewBox="0 0 {width} 30" role="img" aria-label="{aria}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" fill="{t["btn_bg"]}" stroke="{t["btn_border"]}" stroke-width="1"/>
  <text x="11" y="19" font-family='{FONT_MONO}' font-size="11" fill="{t["text_muted"]}">({tag}) <tspan font-family='{FONT_SANS}' font-size="12" font-weight="600" fill="{t["text"]}">{label}</tspan></text>
  <text x="{width - 10}" y="19" text-anchor="end" font-family='{FONT_MONO}' font-size="11" fill="{t["text_muted"]}">&#8599;</text>
</svg>
"""

def build_section_header(
    mode: str,
    tag: str,
    title: str,
    right_note: str,
    accent: str,
    title_x: int,
) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="846" height="34" viewBox="0 0 846 34" role="img" aria-label="{title}">
  <line x1="0" y1="6.5" x2="846" y2="6.5" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="0" y="17" width="7" height="7" fill="{accent}" stroke="{t["border"]}" stroke-width="0.8" shape-rendering="crispEdges"/>
  <text x="15" y="25" font-family='{FONT_MONO}' font-size="11.5" font-weight="600" fill="{t["text_muted"]}">({tag})</text>
  <text x="{title_x}" y="25" font-family='{FONT_SANS}' font-size="14" font-weight="700" fill="{t["text"]}">{title}</text>
  <text x="846" y="25" text-anchor="end" font-family='{FONT_MONO}' font-size="11" fill="{t["text_muted"]}">({right_note})</text>
</svg>
"""

def build_card(
    mode: str,
    *,
    title: str,
    category: str,
    pill_w: int,
    link_label: str,
    line1: str,
    line2: str,
    spec: str,
    weave_kind: str,
    weave_light: tuple[str, str],
    weave_dark: tuple[str, str],
    dot_light: str,
    dot_dark: str,
    emblem_grid: list[str],
    emblem_pal: dict[str, str],
) -> str:
    t = THEMES[mode]
    wbg, wfg = weave_light if mode == "light" else weave_dark
    dot = dot_light if mode == "light" else dot_dark
    weave = weave_svg(weave_kind, 1, 1, 415, 54, wbg, wfg, cell=6)
    emblem = grid_to_paths(emblem_grid, emblem_pal, 363.0, 7.0, 2.5)
    aria = f"{title} — {category.split(') ', 1)[-1]}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="417" height="194" viewBox="0 0 417 194" role="img" aria-label="{aria}">
  <title>{aria}</title>
  <rect x="0.5" y="0.5" width="416" height="193" fill="{t["card_bg"]}"/>
  {weave}
  <line x1="0.5" y1="54.5" x2="416.5" y2="54.5" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="18" y1="154.5" x2="399" y2="154.5" stroke="{t["rule_soft"]}" stroke-width="1"/>
  <rect x="0.5" y="0.5" width="416" height="193" fill="none" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Top Left Index Pill on Weave Band -->
  <rect x="16" y="16" width="{pill_w}" height="22" fill="#0A0A0A"/>
  <text x="{16 + pill_w / 2}" y="30.5" text-anchor="middle" font-family='{FONT_MONO}' font-size="10.5" font-weight="600" fill="#FFFFFF">{category}</text>

  <!-- Top Right Framed 16x16 Bauhaus Pixel Emblem -->
  <rect x="361" y="5" width="44" height="44" fill="#0A0A0A"/>
  {emblem}

  <!-- Project Title & Crisp Two-Line Copy -->
  <text x="18" y="84" font-family='{FONT_SANS}' font-size="20" font-weight="800" letter-spacing="-0.4" fill="{t["text"]}">{title}</text>
  <text x="399" y="82" text-anchor="end" font-family='{FONT_MONO}' font-size="11" font-weight="600" fill="{t["text_sub"]}">{link_label} &#8599;</text>

  <text x="18" y="110" font-family='{FONT_SANS}' font-size="12.5" fill="{t["text_sub"]}">{line1}</text>
  <text x="18" y="129" font-family='{FONT_SANS}' font-size="12.5" fill="{t["text_sub"]}">{line2}</text>

  <!-- Bottom Spec Strip -->
  <rect x="18" y="169" width="6" height="6" fill="{dot}" stroke="#0A0A0A" stroke-width="0.6" shape-rendering="crispEdges"/>
  <text x="31" y="176" font-family='{FONT_MONO}' font-size="10.5" fill="{t["text_muted"]}">{spec}</text>
  <text x="399" y="176" text-anchor="end" font-family='{FONT_MONO}' font-size="12" font-weight="700" fill="{t["text"]}">&#8594;</text>
</svg>
"""
# Custom glyphs preserve the reference font's nine-row, double-stroke construction.
GLYPHS_9.update({
    'O':['.#####.','#######','##...##','##...##','##...##','##...##','##...##','#######','.#####.'],
    'W':['##...##','##...##','##...##','##...##','##...##','##.#.##','#######','###.###','##...##'],
    'D':['######.','#######','##...##','##...##','##...##','##...##','##...##','#######','######.'],
    '5':['#######','#######','##.....','######.','#######','.....##','##...##','#######','.#####.'],
    '6':['.#####.','#######','##.....','######.','#######','##...##','##...##','#######','.#####.'],
    '7':['#######','#######','.....##','....##.','...##..','..##...','..##...','..##...','..##...'],
    '8':['.#####.','#######','##...##','.#####.','#######','##...##','##...##','#######','.#####.'],
    '9':['.#####.','#######','##...##','#######','.######','.....##','.....##','#######','.#####.'],
})
THEMES['light'].update(hero_weave_bg='#EACCD5',hero_weave_fg='#DCA8B9',accent='#A84565',btn_primary_dot='#EACCD5')
THEMES['dark'].update(hero_weave_bg='#30232F',hero_weave_fg='#553348',accent='#E8AFCA',btn_primary_bg='#E8AFCA',btn_primary_dot='#101115',portrait_bg='#25202A')
THEMES['dark']['text_muted']='#A1A5B6'
DATA=json.loads((ROOT/'docs/profile-data.json').read_text(encoding='utf-8'))
HANDLE=DATA['account']['login']
DISPLAY_NAME=DATA['display_name']

# Hand-traced from the user's actual avatar: pink long hair, grey-blue eyes,
# pale face, white shirt. The 28x28 grid contains no external raster resources.
PORTRAIT_PALETTE={'K':'#493D40','H':'#E8C8D0','L':'#F2DDE1','D':'#BB929D','S':'#FFF2EB','P':'#EAC9C3','W':'#FFFFFF','E':'#8EA9AF','N':'#536870'}
def portrait_grid(closed=False):
    grid=[['.']*28 for _ in range(28)]
    def poly(points,color):
        for y in range(28):
            for x in range(28):
                inside=False
                j=len(points)-1
                for i,(xi,yi) in enumerate(points):
                    xj,yj=points[j]
                    if (yi>y+.5)!=(yj>y+.5) and x+.5<(xj-xi)*(y+.5-yi)/(yj-yi)+xi:
                        inside=not inside
                    j=i
                if inside: grid[y][x]=color
    def line(x0,y0,x1,y1,color):
        steps=max(abs(x1-x0),abs(y1-y0))
        for k in range(steps+1):
            x=round(x0+(x1-x0)*k/max(steps,1)); y=round(y0+(y1-y0)*k/max(steps,1))
            grid[y][x]=color
    poly([(13,0),(19,1),(23,4),(25,9),(25,19),(27,28),(1,28),(3,20),(4,8),(7,3)],'K')
    poly([(13,1),(19,2),(22,5),(24,10),(24,21),(25,27),(3,27),(5,19),(5,8),(8,4)],'H')
    poly([(10,12),(20,11),(20,17),(17,20),(17,22),(11,22),(11,19),(8,16)],'K')
    poly([(9,9),(19,7),(21,13),(19,17),(16,20),(13,20),(9,17),(8,13)],'S')
    poly([(12,20),(16,20),(17,22),(21,23),(19,27),(9,27),(7,23),(11,22)],'P')
    poly([(5,20),(10,20),(11,22),(14,24),(18,22),(21,20),(24,21),(27,28),(1,28),(3,22)],'K')
    poly([(5,21),(9,21),(11,23),(14,25),(18,23),(21,21),(24,22),(26,28),(2,28),(4,23)],'W')
    poly([(6,10),(9,11),(10,18),(11,21),(11,26),(8,26),(6,22)],'D')
    poly([(7,10),(8,14),(9,20),(10,25),(8,25),(7,21)],'H')
    poly([(20,9),(23,11),(23,20),(22,26),(19,26),(19,22),(21,17)],'D')
    poly([(22,10),(23,17),(21,25),(20,25),(20,22),(22,16)],'H')
    poly([(8,5),(13,2),(19,4),(22,8),(22,12),(20,14),(19,11),(16,12),(13,10),(12,8),(11,12),(9,11),(8,13),(6,12),(6,9)],'K')
    poly([(8,5),(13,3),(18,4),(21,8),(21,12),(20,12),(18,10),(16,11),(13,9),(12,6),(11,10),(9,10),(8,12),(7,11),(7,8)],'H')
    line(10,4,8,8,'L'); line(15,4,18,7,'L'); line(5,13,5,21,'D')
    line(9,12,11,12,'K'); line(17,11,19,11,'K')
    if closed:
        line(9,14,11,14,'K'); line(17,13,19,13,'K')
    else:
        for x0,y0 in [(9,13),(17,12)]:
            for dy in range(3):
                for dx in range(3): grid[y0+dy][x0+dx]='K'
            grid[y0+1][x0]='W'; grid[y0+1][x0+1]='E'; grid[y0+1][x0+2]='E'
            grid[y0+2][x0+1]='N'; grid[y0+2][x0+2]='E'
            grid[y0][x0+1]='W'
    grid[16][14]='P'; grid[18][14]='D'
    line(6,23,5,27,'P'); line(23,23,24,27,'P')
    return [''.join(row) for row in grid]


def svg_start(width,height,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>'


def build_hero(mode):
    t=THEMES[mode]
    mini,_=pixel_text_path(HANDLE.upper(),20,11,1.35,1.6,1.5)
    word,width= pixel_text_path(HANDLE.upper(),24,103,4.9,6.5,1.5)
    assert width<=540, f'Handle exceeds hero field: {width}'
    portrait_open=grid_to_paths(portrait_grid(),PORTRAIT_PALETTE,662,66,4)
    portrait_closed=grid_to_paths(portrait_grid(True),PORTRAIT_PALETTE,662,66,4)
    metrics=[(len(DATA['repositories']),'Public projects','Profile repo excluded'),
             (len({r['language'] for r in DATA['repositories']}),'Main languages','GitHub language data'),
             (sum(r['stargazers_count'] for r in DATA['repositories']),'Project stars','Two featured repos'),
             (DATA['account']['followers'],'Followers','GitHub / 2026-11-26')]
    bars=[]
    for i,(value,label,note) in enumerate(metrics):
        x=i*211.5
        if i: bars.append(f'<path d="M{x+.5} 230.5V293.5" stroke="{t["border"]}"/>')
        path,pw=pixel_text_path(f'{value:02}',x+16,250,2.6,2.8,1.2)
        tx=x+16+pw+12
        bars.append(f'<rect x="{x+16}" y="240" width="6" height="4" fill="{t["accent"]}"/><path d="{path}" fill="{t["text"]}" shape-rendering="crispEdges"/><text x="{tx}" y="258" font-family=\'{FONT_SANS}\' font-size="11.5" font-weight="700" fill="{t["text"]}">{label}</text><text x="{tx}" y="275" font-family=\'{FONT_SANS}\' font-size="9" fill="{t["text_muted"]}">{note}</text>')
    terminal='$ explore --mail --workers'
    # Consolas advances exactly 6.6px at 12px. Runtime preview verifies the gap.
    cursor_x=24+len(terminal)*6.6+5
    return svg_start(846,294,f'{HANDLE} / {DISPLAY_NAME} — mail services and API tooling')+f'''
<style>
@keyframes openEyes {{0%,92%,96%,100%{{opacity:1}}93%,95%{{opacity:0}}}}
@keyframes closedEyes {{0%,92%,96%,100%{{opacity:0}}93%,95%{{opacity:1}}}}
@keyframes cursorPulse {{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
.eyes-open{{animation:openEyes 5.2s steps(1,end) infinite}} .eyes-closed{{opacity:0;animation:closedEyes 5.2s steps(1,end) infinite}}
.cursor{{animation:cursorPulse 1.4s steps(1,end) infinite}}
@media(prefers-reduced-motion:reduce){{.eyes-open,.eyes-closed,.cursor{{animation:none}}.eyes-open,.cursor{{opacity:1}}.eyes-closed{{opacity:0}}}}
</style>
<rect x=".5" y=".5" width="845" height="293" fill="{t['bg']}" stroke="{t['border']}"/>
<path d="M.5 36.5H845.5M.5 230.5H845.5M588.5 36.5V230.5" fill="none" stroke="{t['border']}"/>
<path d="{mini}" fill="{t['text']}" shape-rendering="crispEdges"/>
<text x="568" y="23" text-anchor="end" font-family='{FONT_MONO}' font-size="10" fill="{t['text_muted']}">MAIL / API / CLOUDFLARE</text>
<rect x="612" y="8.5" width="211" height="20" fill="{t['surface']}" stroke="{t['border']}"/>
<text x="717.5" y="22" text-anchor="middle" font-family='{FONT_MONO}' font-size="10" fill="{t['text_sub']}">github.com / Chowhound2341</text>
{weave_svg('plus',589,37,256,193,t['hero_weave_bg'],t['hero_weave_fg'])}
<text x="24" y="75" font-family='{FONT_SANS}' font-size="17" font-weight="700" fill="{t['text']}">{escape(DISPLAY_NAME)}</text>
<text x="568" y="74" text-anchor="end" font-family='{FONT_MONO}' font-size="10.5" fill="{t['text_muted']}">(open source / selected work)</text>
<path d="{word}" shape-rendering="crispEdges" fill="{t['text']}"/>
<text x="24" y="187" font-family='{FONT_SANS}' font-size="14" fill="{t['text_sub']}">Mail services &amp; API tooling, built around Cloudflare.</text>
<text id="terminal-label" x="24" y="213" font-family="Consolas,monospace" font-size="12" fill="{t['accent']}">{terminal}</text>
<rect id="terminal-cursor" class="cursor" x="{cursor_x}" y="202" width="7" height="13" fill="{t['accent']}"/>
<rect x="650.5" y="57.5" width="142" height="142" fill="{t['portrait_shadow']}"/>
<rect x="646.5" y="53.5" width="142" height="142" fill="{t['portrait_bg']}" stroke="{t['border']}"/>
<g class="eyes-open">{portrait_open}</g><g class="eyes-closed">{portrait_closed}</g>
<text x="717.5" y="190" text-anchor="middle" font-family='{FONT_MONO}' font-size="8.5" fill="{t['text_muted']}">CHOWHOUND2341 / 28 x 28</text>
<rect x="671" y="210" width="6" height="6" fill="{t['accent']}"/>
<text x="685" y="217" font-family='{FONT_MONO}' font-size="9" fill="{t['text']}">PINK HAIR / GREY BLUE</text>
{''.join(bars)}</svg>'''


def emblem(kind):
    # Each symbol is authored on its own exact 16x16 grid.
    grid=[['.']*16 for _ in range(16)]
    def line(x0,y0,x1,y1,c='W'):
        n=max(abs(x1-x0),abs(y1-y0))
        for k in range(n+1):grid[round(y0+(y1-y0)*k/max(n,1))][round(x0+(x1-x0)*k/max(n,1))]=c
    if kind=='mail':
        for y in range(4,13):line(1,y,14,y)
        for y in range(5,12):line(2,y,13,y,'K')
        line(2,5,7,9,'A');line(7,9,13,5,'A');line(2,11,5,8);line(10,8,13,11)
    elif kind=='api':
        line(4,4,1,7);line(1,7,4,10);line(11,4,14,7);line(14,7,11,10);line(9,2,6,13,'A');line(8,2,5,13,'A')
    elif kind=='send':
        line(1,4,14,4);line(1,4,6,13);line(6,13,14,4);line(6,12,6,8,'A');line(6,8,13,5,'A');line(1,3,5,3,'A')
    else:
        for y in range(5,12):line(2,y,13,y)
        line(4,4,10,4);line(5,3,9,3);line(3,12,12,12)
        line(7,5,5,8,'K');line(5,8,8,8,'K');line(8,8,6,11,'K');line(8,5,6,8,'A');line(6,8,9,8,'A');line(9,8,7,11,'A')
    return [''.join(row) for row in grid]


def main():
    ASSETS.mkdir(exist_ok=True)
    files={}
    cards=[
      dict(slug='mailfree',title='mailfree',category='(01) Mail Service',pill_w=124,link_label='source',line1='Temporary inboxes with receive, send and forwarding.',line2='Cloudflare Workers, D1 storage and R2 EML archives.',spec='JavaScript / Workers / 0 stars / Apache-2.0',weave_kind='cross',weave_light=('#2370E8','#5393F5'),weave_dark=('#1D4ED8','#3B82F6'),dot_light='#2370E8',dot_dark='#5393F5',icon='mail'),
      dict(slug='grok2api',title='grok2api',category='(02) API Service / Fork',pill_w=162,link_label='source',line1='Grok API adapter with streaming chat and media routes.',line2='Python / FastAPI service with a Workers deployment.',spec='Python / FastAPI / 0 stars / MIT / Fork',weave_kind='plus',weave_light=('#EAC1DC','#D694BF'),weave_dark=('#A65D8B','#D797BE'),dot_light='#A84565',dot_dark='#E8AFCA',icon='api'),
      dict(slug='mail-send',title='Mail dispatch',category='(03) mailfree / Feature',pill_w=162,link_label='module',line1='Resend-backed outgoing mail and forwarding rules.',line2='A mailfree subsystem, linked directly to its source.',spec='JavaScript / Resend / mailfree subsystem',weave_kind='tartan',weave_light=('#2BA676','#2370E8'),weave_dark=('#1E825C','#1D4ED8'),dot_light='#2BA676',dot_dark='#48C69C',icon='send'),
      dict(slug='workers',title='Workers deploy',category='(04) grok2api / Feature',pill_w=162,link_label='workflow',line1='GitHub Actions deployment provisions D1 and KV.',line2='A grok2api path, with a TypeScript Workers entry.',spec='TypeScript / Workers / D1 + KV / grok2api',weave_kind='basket',weave_light=('#F5B700','#DE7E12'),weave_dark=('#D99B00','#B45309'),dot_light='#B77A00',dot_dark='#F5B700',icon='workers')]
    for mode in ('light','dark'):
        files[f'hero-{mode}.svg']=build_hero(mode)
        files[f'btn-repos-{mode}.svg']=build_button_primary(mode,'Browse repositories',200,'Browse repositories')
        files[f'btn-mailfree-{mode}.svg']=build_button_secondary(mode,'mail','mailfree',200,'View mailfree source')
        files[f'btn-grok2api-{mode}.svg']=build_button_secondary(mode,'api','grok2api',200,'View grok2api fork')
        files[f'btn-profile-{mode}.svg']=build_button_secondary(mode,'github','Chowhound2341',210,'View GitHub profile')
        files[f'sec-work-{mode}.svg']=build_section_header(mode,'projects','Mail services &amp; API tooling','02 repos / 02 feature views',THEMES[mode]['accent'],100)
        files[f'sec-activity-{mode}.svg']=build_section_header(mode,'activity','Contribution rhythm','daily / GitHub Actions',THEMES[mode]['accent'],100)
        for source in cards:
            card=source.copy();slug=card.pop('slug');icon=card.pop('icon')
            files[f'card-{slug}-{mode}.svg']=build_card(mode,**card,emblem_grid=emblem(icon),emblem_pal={'W':'#FFFFFF','K':'#0A0A0A','A':THEMES[mode]['accent']})
    for name,content in files.items():
        root=ET.fromstring(content)
        assert root.tag=='{http://www.w3.org/2000/svg}svg'
        assert not any(e.tag.endswith('image') or e.tag.endswith('script') for e in root.iter())
        (ASSETS/name).write_text(content.rstrip()+'\n',encoding='utf-8',newline='\n')
    print(f'Generated {len(files)} strict XML SVGs. Snapshot: {DATA["as_of"]}')

if __name__=='__main__':main()
