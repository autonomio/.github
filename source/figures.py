"""Draw the figures of the landing page: python3 source/figures.py -> profile/figures/

The look is Autonomio's (https://autonom.io/style/). Pixel figures paint with MATROSKA-16 on a lacquer screen, in whole
pixels, so one file serves GitHub's light and dark grounds. Figures in Finlandica or in Milfoil's pens follow the
reader's ground and come twice. Every figure is complete at rest: motion replays how it got there and stops, and with
reduced motion there is none. Where a figure states a result, the result is computed here and the build stops if it
is wrong.
"""
import json
import math
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent / 'profile' / 'figures'
DATA = {p.stem: json.loads(p.read_text()) for p in (HERE / 'data').glob('*.json')}

# MATROSKA-16, in the order of the machine's own sixteen colours
NAMES = ('lacquer porcelain tulip apron peony leaf cornflower marigold '
         'amber linden blush ink pewter mint forget linen').split()
HEXES = ('#191d22 #f7f7f2 #d8452f #37b3a2 #cf4a93 #5b9a46 #2f51a8 #efc447 '
         '#e2833b #6e4c2f #efa0b3 #252d33 #626b72 #a2d8b4 #8da6e3 #d4dadd').split()
M16 = dict(zip(NAMES, HEXES))
# The base palette on its two grounds
GROUNDS = {
    'night': {'ink': '#f7f7f2', 'muted': '#a3acb2', 'line': '#2c343b'},
    'paper': {'ink': '#252d33', 'muted': '#626b72', 'line': '#d4dadd'},
}


def n(x):
    s = f'{x:.2f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def svg(w, h, title, body, css='', crisp=True):
    style = f'<style>@media(prefers-reduced-motion:no-preference){{{css}}}</style>' if css else ''
    hint = ' shape-rendering="crispEdges"' if crisp else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" role="img"{hint}>'
            f'<title>{title}</title>{style}{"".join(body)}</svg>\n')


# ---------------------------------------------------------------- whole pixels
def runs(cells):
    """One path per colour from {(x, y): colour}: runs of a row, merged down the rows below."""
    paths, rows = {}, {}
    for (x, y), c in cells.items():
        rows.setdefault((c, y), []).append(x)
    spans = {}
    for (c, y), xs in rows.items():
        xs.sort()
        start = last = xs[0]
        for x in xs[1:] + [None]:
            if x != last + 1 if x is not None else True:
                spans.setdefault((c, start, last - start + 1), []).append(y)
                start = x
            last = x
    for (c, x, w), ys in sorted(spans.items(), key=lambda s: (s[0][0], s[1][0], s[0][1])):
        ys.sort()
        top = ys[0]
        for a, b in zip(ys, ys[1:] + [None]):
            if b != a + 1:
                paths.setdefault(c, []).append(f'M{x} {top}h{w}v{a - top + 1}h-{w}z')
                top = b
    return ''.join(f'<path fill="{M16[c]}" d="{"".join(d)}"/>' for c, d in paths.items())


def art(rows, legend, x=0, y=0, s=1):
    """Pixel art from rows of characters, scaled by a whole number."""
    return {(x + s * i + a, y + s * j + b): legend[c] for j, row in enumerate(rows) for i, c in enumerate(row)
            if c not in '. ' for a in range(s) for b in range(s)}


def lettering(words, x, y, colour, s=1, anchor='start'):
    """The machine's capitals: the Matroska core's eight-by-eight bitmap face."""
    words = words.upper()
    x -= {'start': 0, 'middle': 4 * s * len(words), 'end': 8 * s * len(words)}[anchor]
    cells = {}
    for k, ch in enumerate(words):
        c = colour[k] if isinstance(colour, list) else colour
        for j, row in enumerate(DATA['font'][ch]):
            for i in range(8):
                if row & (128 >> i):
                    cells.update({(x + s * (8 * k + i) + a, y + s * j + b): c for a in range(s) for b in range(s)})
    return cells


def box(x, y, w, h, colour):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{M16[colour]}"/>'


def cellbox(x, y, w, h, colour):
    return {(x + i, y + j): colour for i in range(w) for j in range(h)}


def screen(w, h, ground='lacquer', frame='pewter'):
    """A lacquer ground in a frame with open corners."""
    return (box(0, 1, w, h - 2, ground) + box(1, 0, w - 2, h, ground) +
            f'<path fill="{M16[frame]}" d="M1 0h{w - 2}v1h-{w - 2}zM1 {h - 1}h{w - 2}v1h-{w - 2}zM0 1h1v{h - 2}h-1zM{w - 1} 1h1v{h - 2}h-1z"/>')


def lane(points, colour, extra=''):
    d = 'M' + 'L'.join(f'{x} {y}' for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{M16[colour]}" stroke-width="2" stroke-dasharray="2 2"{extra}/>'


def group(content, cls=''):
    return f'<g class="{cls}">{content}</g>' if cls else f'<g>{content}</g>'


# ---------------------------------------------------------------- the cast
TONE = {'poise': 'apron', 'canary': 'marigold', 'galley': 'tulip', 'resolvent': 'forget'}
COLOURS = {'canary': {'a': 'marigold', 'b': 'amber', 'c': 'ink'}, 'poise': {'a': 'apron', 'b': 'marigold', 'c': 'linen'},
           'galley': {'a': 'tulip', 'b': 'cornflower', 'c': 'amber'}, 'resolvent': {'a': 'linen', 'b': 'forget', 'c': 'blush'}}
# The idle life of each sprite, by whole pixels: the bird hops and blinks, the pans tip, the ship rides its waves and a
# bubble rises in the flask. {s} is the sprite's scale.
IDLE = {
    'canary': '.hop{{animation:hop 2.8s steps(1) 4}}.eye{{animation:wink 4.3s steps(1) 3}}'
              '@keyframes hop{{0%,100%,30%{{transform:none}}12%,42%{{transform:translateY(-{s}px)}}20%,50%{{transform:none}}}}'
              '@keyframes wink{{0%,100%,6%{{opacity:1}}3%{{opacity:0}}}}',
    'poise': '.left{{animation:tip 3.6s steps(1) 3}}.right{{animation:tip 3.6s steps(1) 3 reverse}}'
             '@keyframes tip{{0%,100%,50%{{transform:none}}25%{{transform:translateY({s}px)}}75%{{transform:translateY(-{s}px)}}}}',
    'galley': '.ship{{animation:bob 1.5s steps(1) 8}}.crest{{animation:bob 1.5s steps(1) 8}}'
              '@keyframes bob{{0%,100%{{transform:none}}50%{{transform:translateY({s}px)}}}}',
    'resolvent': '.bubble{{animation:rise 3.4s steps(12,end) 3}}@keyframes rise{{0%{{opacity:1;transform:none}}99%{{opacity:1;transform:translateY(-{r}px)}}100%{{opacity:0}}}}',
}
PART = {
    'canary': lambda x, y, c: 'perch' if (y, c) == (17, 'b') else 'eye' if c == 'c' else 'hop',
    'poise': lambda x, y, c: 'stand' if c != 'a' or (y == 2 and x in (5, 6)) else 'left' if x <= 4 else 'right',
    'galley': lambda x, y, c: 'ship' if y < 17 else 'water' if y == 17 else 'crest',
    'resolvent': lambda x, y, c: 'flask',
}


def tool(name, x, y, s=1):
    """A tool's Commodore 64 multicolour sprite: 21 rows of 12 cells, each cell two pixels wide."""
    rows = DATA['sprites'][name]
    assert len(rows) == 21 and all(len(r) == 12 for r in rows) and len(COLOURS[name]) == 3
    parts = {}
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c != '.':
                cells = art([c + c], COLOURS[name], x + 2 * s * i, y + s * j, s)
                parts.setdefault(PART[name](i, j, c), {}).update(cells)
    out = ''.join(group(runs(cells), key) for key, cells in parts.items())
    if name == 'canary':  # what is behind the eye when it blinks
        eye = parts['eye']
        out = out.replace('<g class="eye">', f'<g class="hop">{runs({k: "marigold" for k in eye})}<g class="eye">') + '</g>'
    if name == 'resolvent':
        out += f'<g class="bubble" opacity="0">{runs(cellbox(x + 10 * s, y + 14 * s, 2 * s, s, "blush"))}</g>'
    return out


def idle(name, s=1):
    return IDLE[name].format(s=s, r=12 * s)


PEOPLE = {
    'researcher': (['.hhh.', '.hhh.', '..h..', 'bbbbb', '.bbb.', '.bbb.', '.l.l.', '.l.l.', '.l.l.'],
                   {'h': 'porcelain', 'b': 'forget', 'l': 'pewter'}),
    'agent': (['..m..', '..p..', 'ppppp', 'pfpfp', 'ppppp', '.lll.', 'l.l.l', '.l.l.', '.l.l.'],
              {'m': 'marigold', 'p': 'pewter', 'f': 'forget', 'l': 'linen'}),
}
PAPER = ['lllllllll...', 'l.......ll..', 'l.ppppp.l.l.', 'l.......llll', 'l.pppppppp.l', 'l..........l', 'l.kkkkkkkk.l',
         'l.kkkkkkkk.l', 'l..........l', 'l.pppppppp.l', 'l..........l', 'l.ppppp....l', 'l..........l', 'llllllllllll']
SEAL = PAPER[:9] + ['l.pppp..kk.l', 'l......kkkkl', 'l.pppp..kk.l', 'l..........l', 'llllllllllll']
TICK = ['......k', '.....kk', 'k...kk.', 'kk.kk..', '.kkk...', '..k....']
CROSS = ['kk..kk', '.kkkk.', '..kk..', '.kkkk.', 'kk..kk']
PLUSMINUS = ['..kk..', '..kk..', 'kkkkkk', '..kk..', '..kk..', '......', 'kkkkkk']


def person(who, x, y, s=2):
    rows, legend = PEOPLE[who]
    return art(rows, legend, x, y, s)


def paper(x, y, mark, rows=PAPER):
    return art(rows, {'l': 'linen', 'p': 'pewter', 'k': mark}, x, y)


def finlandica(words, x, baseline, size, colour, cls=''):
    """One line of Finlandica Regular, outlined, so that no font has to be sent."""
    line, k = DATA['finlandica']['lines'][words], size / DATA['finlandica']['unitsPerEm']
    x0 = line['bounds'][0]
    return (f'<path{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} fill="{colour}" shape-rendering="geometricPrecision" '
            f'transform="translate({n(x - x0 * k)} {n(baseline)}) scale({k:.5g})" d="{line["d"]}"/>')


def width(words, size):
    x0, _, x1, _ = DATA['finlandica']['lines'][words]['bounds']
    return (x1 - x0) * size / DATA['finlandica']['unitsPerEm']


# GitHub sets the page 834 pixels wide: 278 of the machine's pixels, three to one
PAGE, WIDE = 834, 278


def opening(ground):
    size = 96
    lines = 'Research infra every', 'researcher can run'
    assert max(width(t, size) for t in lines) < PAGE
    body = [finlandica(t, 0, 78 + k * size * 1.03, size, GROUNDS[ground]['ink']) for k, t in enumerate(lines)]
    return svg(PAGE, 206, 'Research infra every researcher can run', body, crisp=False)


# ---------------------------------------------------------------- one investigation, end to end
STEPS = [('you', 'Question'), ('canary', 'Systematic review'), ('world', 'Evidence still needed'),
         ('poise', 'Instrument built and tested'), ('world', 'Findings linked'), ('galley', 'Manuscript'), ('paper', 'Submission')]


def pipeline():
    w, h, slot = WIDE, 172, 1.3
    row, deep = 40, 105
    at = {'you': (32, row), 'canary': (88, row), 'poise': (140, row), 'galley': (192, row), 'paper': (246, row), 'world': (140, deep)}
    ways = {('you', 'canary'): [], ('canary', 'world'): [(88, deep)], ('world', 'poise'): [], ('poise', 'world'): [],
            ('world', 'galley'): [(192, deep)], ('galley', 'paper'): []}
    stops = [s for s, _ in STEPS]
    legs = [[at[a], *ways[a, b], at[b]] for a, b in zip(stops, stops[1:])]
    total = slot * (len(stops) + .4)
    percent = lambda t: n(100 * t * slot / total)
    arrive = lambda k: k + .6 if k else 0
    css, body = [], [screen(w, h)]

    def when(name, frames):
        css.append(f'.{name}{{animation:{name} {n(total)}s step-end both}}@keyframes {name}{{{frames}}}')

    body.append(runs(lettering('LOAD"SOLUTIONS",8,1', 12, 11, 'forget')))
    body.append(group(box(168, 11, 8, 8, 'forget'), 'cursor'))
    css.append('.cursor{animation:blink 1.06s steps(1) 9}@keyframes blink{50%{opacity:0}}')
    # the world-model: a cornflower screen, the claims already in it, and one more for each visit
    sx, sy, sw, sh = 12, 75, w - 24, 62
    body.append(box(sx, sy, sw, sh, 'forget') + box(sx + 2, sy + 2, sw - 4, sh - 4, 'cornflower'))
    claims = [(22, 86), (40, 82), (58, 90), (30, 104), (50, 110), (20, 122), (44, 126), (70, 122), (206, 84), (226, 82), (218, 94), (250, 88)]
    links = [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4), (3, 5), (5, 6), (4, 6), (6, 7), (8, 9), (8, 10), (9, 10), (9, 11)]
    d = ''.join(f'M{claims[a][0] + 1.5} {claims[a][1] + 1.5}L{claims[b][0] + 1.5} {claims[b][1] + 1.5}' for a, b in links)
    body.append(f'<path d="{d}" fill="none" stroke="{M16["forget"]}" opacity=".6" shape-rendering="geometricPrecision"/>')
    body += [box(x, y, 3, 3, ('forget', 'linen', 'blush', 'porcelain')[k % 4]) for k, (x, y) in enumerate(claims)]
    visits = [k for k, s in enumerate(stops) if s == 'world']
    for k, (x, y) in zip(visits, [(66, 104), (240, 100)]):
        body.append(group(box(x - 1, y - 1, 5, 5, 'marigold'), f'write{k}'))
        when(f'write{k}', f'0%{{opacity:0}}{percent(arrive(k))}%{{opacity:1}}')
    # lanes at rest, then each one as the token takes it
    drawn = set()
    for k, leg in enumerate(legs):
        key = tuple(sorted((leg[0], leg[-1])))
        if key in drawn:
            continue
        drawn.add(key)
        body.append(lane(leg, 'pewter') + lane(leg, 'marigold', f' class="lit{k}"'))
        when(f'lit{k}', f'0%{{opacity:0}}{percent(k + 1)}%{{opacity:1}}')
    # the token: six hops to a leg, each a whole number of pixels
    frames, last = [], at['paper']
    for k, leg in enumerate(legs):
        spans = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(leg, leg[1:])]
        for hop in range(7):
            go, i = sum(spans) * hop / 6, 0
            while i < len(spans) - 1 and go > spans[i]:
                go, i = go - spans[i], i + 1
            (x0, y0), (x1, y1) = leg[i], leg[i + 1]
            x, y = round(x0 + (x1 - x0) * go / spans[i]), round(y0 + (y1 - y0) * go / spans[i])
            frames.append(f'{percent(k + 1 + .6 * hop / 6)}%{{transform:translate({x - last[0]}px,{y - last[1]}px)}}')
    x, y = at['you'][0] - last[0], at['you'][1] - last[1]
    when('token', f'0%{{transform:translate({x}px,{y}px)}}' + ''.join(frames))
    body.append(group(box(last[0] - 4, last[1] - 4, 8, 8, 'marigold') + box(last[0] - 2, last[1] - 2, 4, 4, 'porcelain'), 'token'))
    # the stops, each on a tile that hides the lanes running into it
    for stop, wide in (('you', 34), ('canary', 28), ('poise', 28), ('galley', 28), ('paper', 16)):
        name = 8 * len(stop) + 4
        body.append(box(at[stop][0] - wide // 2, 27, wide, 26, 'lacquer') + box(at[stop][0] - name // 2, 53, name, 12, 'lacquer'))
    body.append(box(112, 84, 56, 44, 'cornflower'))
    body.append(runs(person('researcher', 19, 30) | person('agent', 35, 30) | lettering('YOU', 32, 55, 'linen', anchor='middle')))
    for name in ('canary', 'poise', 'galley'):
        x = at[name][0]
        body.append(tool(name, x - 12, 29) + runs(lettering(name, x, 55, TONE[name], anchor='middle')))
    body.append(runs(paper(240, 33, 'marigold', SEAL) | lettering('PAPER', 246, 55, 'linen', anchor='middle')))
    body.append(tool('resolvent', 116, 85, 2))
    body.append(runs(lettering('RESOLVENT', 258, 112, 'porcelain', anchor='end') | lettering('WORLD-MODEL', 258, 123, 'linen', anchor='end')))
    css.append(idle('resolvent', 2))
    # what happens at each stop, with a mark for every step
    tones = {'you': 'linen', 'world': 'forget', 'paper': 'porcelain'} | TONE
    for k, (stop, words) in enumerate(STEPS):
        x = w - 12 - 12 * (len(STEPS) - k) + 4
        body.append(f'<path fill="{M16["pewter"]}" d="M{x} 150h8v8h-8zm1 1v6h6v-6z" fill-rule="evenodd"/>')
        body.append(group(box(x, 150, 8, 8, tones[stop]), f'done{k}'))
        end = k == len(STEPS) - 1
        body.append(f'<g class="say{k}"{"" if end else " opacity=" + chr(34) + "0" + chr(34)}>' + runs(lettering(f'0{k + 1}', 12, 150, tones[stop])) +
                    finlandica(words, 34, 158, 12, M16['porcelain']) + '</g>')
        if k:
            when(f'done{k}', f'0%{{opacity:0}}{percent(arrive(k))}%{{opacity:1}}')
        frames = f'0%{{opacity:{int(k == 0)}}}{percent(arrive(k))}%{{opacity:1}}' if k else '0%{opacity:1}'
        when(f'say{k}', frames + ('' if end else f'{percent(arrive(k + 1))}%{{opacity:0}}'))
    assert STEPS[0][1] == 'Question' and STEPS[-1][1] == 'Submission'
    return svg(w, h, 'One investigation in seven steps. A question goes to Canary for a systematic review, the evidence still needed '
               'is recorded in the Resolvent world-model, Poise builds and tests an instrument, the findings are linked in the '
               'world-model, and Galley writes the manuscript that is submitted.', body, ''.join(css))


# ---------------------------------------------------------------- a scene for each tool
CW, CH = 130, 78


def canary():
    """Passages that support, qualify or contradict one finding, and the questions that stay open."""
    body, cells = [screen(CW, CH)], {}
    for k, (mark, colour) in enumerate([(TICK, 'apron'), (PLUSMINUS, 'marigold'), (CROSS, 'tulip')]):
        y = 8 + 22 * k
        bus = 62
        body.append(f'<path d="M24 {y + 7}H{bus - 4 + 4 * abs(k - 1) - 4 * k + 4}V{36 + 3 * (k - 1)}H70" fill="none" stroke="{M16[colour]}" stroke-width="1"/>')
        cells |= paper(10, y, colour) | art(mark, {'k': colour}, 32, y - 1 if k < 2 else y)
    body.append(box(66, 30, 58, 13, 'porcelain'))
    cells |= lettering('FINDING', 67, 33, 'ink')
    for k in range(3):
        x = 66 + 20 * k
        body.append(box(x, 52, 18, 16, 'ink') + box(x, 52, 18, 1, 'marigold'))
        cells |= lettering('?', x + 5, 57, 'marigold')
    body += [runs(cells), tool('canary', 84, 12)]
    return svg(CW, CH, 'Three source passages support, qualify and contradict one finding. Three questions stay open.', body, idle('canary'))


def poise():
    """Agents build in parallel, a separate agent reviews, and the tests decide."""
    body, cells = [screen(CW, CH)], {}
    for k in range(3):
        y = 7 + 18 * k
        cells |= person('agent', 9, y, 1) | cellbox(9, y + 11, 5, 1, 'pewter')
        body.append(lane([(18, y + 5), (30, y + 5), (30, 46), (40, 46)], 'apron'))
        y = 7 + 17 * k
        body.append(box(107, y, 14, 12, 'ink'))
        cells |= art(TICK, {'k': 'apron'}, 111, y + 3)
    body += [tool('poise', 41, 31, 2), lane([(92, 46), (98, 46), (98, 30), (105, 30)], 'apron')]
    cells |= lettering('REVIEW', 65, 14, 'linen', anchor='middle')
    cells |= lettering('BUILD', 6, 63, 'linen') | lettering('TEST', 124, 63, 'linen', anchor='end')
    return svg(CW, CH, 'Three agents build in parallel, their work is weighed in review, and three tests pass.', body + [runs(cells)], idle('poise', 2))


def galley():
    """A draft whose citations are checked against their sources; one that fails is struck."""
    body, cells = [screen(CW, CH)], {}
    body.append(box(44, 6, 52, 66, 'porcelain'))
    cells |= lettering('THESIS', 46, 9, 'ink')
    for k in range(8):
        y = 22 + 6 * k
        for x, span in ((48, 20), (72, (20, 14, 20, 17, 20, 11, 20, 15)[k])):
            cells |= cellbox(x, y, span, 2, 'pewter')
    for k, (mark, colour) in enumerate([(TICK, 'apron'), (TICK, 'apron'), (CROSS, 'tulip')]):
        y = 23 + 18 * k
        cells |= cellbox(90, y - 2, 4, 4, 'marigold') | paper(113, y - 7, colour) | art(mark, {'k': colour}, 100, y - 9)
        body.append(lane([(95, y), (112, y)], 'marigold' if k < 2 else 'pewter'))
    for k, y in enumerate((14, 23, 32)):
        cells |= cellbox(9, y, (16, 11, 14)[k], 2, 'forget')
    body.append(lane([(28, 24), (43, 24)], 'forget'))
    return svg(CW, CH, 'Notes become a thesis. Two of its citations match their source passages and one does not, so it is rejected.',
               body + [runs(cells), tool('galley', 9, 48)], idle('galley'))


def resolvent():
    """The world-model: what is established, where studies disagree, and what stays open."""
    body, cells = [screen(CW, CH, 'cornflower', 'forget')], {}
    at = [(14, 16), (32, 11), (46, 22), (24, 32), (62, 13), (74, 27), (90, 14), (108, 20), (114, 38), (96, 42), (80, 54), (108, 58), (60, 42)]
    tie = [(0, 1), (1, 2), (0, 3), (3, 2), (2, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (5, 9), (9, 10), (9, 11), (8, 11), (5, 12), (12, 10), (2, 12)]
    kind = {1: 'mint', 0: 'mint', 3: 'mint', 2: 'mint', 5: 'tulip', 9: 'tulip'}
    line = lambda pairs, c, w: (f'<path d="{"".join(f"M{at[a][0]} {at[a][1]}L{at[b][0]} {at[b][1]}" for a, b in pairs)}" fill="none" '
                                f'stroke="{M16[c]}" stroke-width="{w}" shape-rendering="geometricPrecision"/>')
    body.append(line(tie, 'forget', 1) + line([(5, 9)], 'tulip', 1.5))
    for k, (x, y) in enumerate(at):
        cells |= cellbox(x - 2, y - 2, 5, 5, kind.get(k, 'linen'))
    for x, y in ((118, 28), (99, 62)):
        cells |= lettering('?', x - 4, y - 5, 'marigold')
    return svg(CW, CH, 'A network of claims. Four are established, two disagree, and two questions stay open beside the Resolvent flask.',
               body + [runs(cells), tool('resolvent', 14, 46)], idle('resolvent'))


# ---------------------------------------------------------------- Milfoil, in its own pens
def milfoil(ground):
    """Plate 0. A spring of stiffness k and mass m, driven at 1 rad/s with 10 uN and damped with 10 uN s/m."""
    amplitude = lambda offset: 10 / math.hypot(offset, 10)  # metres, for k - m in uN/m
    # the exact sweep this figure stands for: 1,000,001 values of each, 1 uN/m apart, resonance 500 steps off the diagonal
    count = 1_000_001
    reach = [d for d in range(400, 601) if amplitude(d - 500) >= .5]
    assert count ** 2 == 1_000_002_000_001
    assert sum(count - d for d in reach) == 34_982_535 and max(map(amplitude, range(-600, 601))) == 1
    g = GROUNDS[ground]
    W, H, sections, sx, dx, dy, base, tall, span = PAGE, 456, 40, 4.3, 7.4, 5.2, 402, 186, 120
    x0 = 14
    horizon, pens = {}, {.7: [], 1: [], 1.4: []}
    for j in range(sections):  # hidden lines removed: a section shows only above every section in front of it
        centre, left, y0, run, found = 14 + (span - 28) * j / (sections - 1), x0 + j * dx, base - j * dy, [], []
        for X in range(math.ceil(left), int(left + span * sx) + 1):
            Y = y0 - tall * amplitude((X - left) / sx - centre)
            if Y < horizon.get(X, math.inf) - .05:
                run.append((X, Y))
            else:
                found, run = found + [run] * (len(run) > 1), []
            horizon[X] = min(horizon.get(X, math.inf), Y)
        found += [run] * (len(run) > 1)
        pens[1.4 if j == 0 else 1 if j % 5 == 0 else .7] += found
    body = [f'<path d="{"".join(f"M{x - 7} {y}h14M{x} {y - 7}v14" for x in (12, W - 12) for y in (12, H - 12))}" fill="none" stroke="{g["line"]}" stroke-width=".7"/>']
    bx, by = x0 + (sections - 1) * dx, base - (sections - 1) * dy
    end = x0 + span * sx
    body.append(f'<path d="M{x0} {base}L{n(bx)} {n(by)}M{n(end)} {base}L{n(bx + span * sx)} {n(by)}" fill="none" stroke="{g["line"]}" stroke-width=".7"/>')
    for pen, found in pens.items():
        d = ''.join('M' + 'L'.join(f'{x} {y:.1f}' for x, y in thin(r)) for r in found)
        body.append(f'<path d="{d}" fill="none" stroke="{g["ink"]}" stroke-width="{pen}" stroke-linejoin="round"/>')
    ticks = ''.join(f'M{n(x0 + v * sx)} {base + 14}v{3 if v % 30 else 7}' for v in range(0, span + 1, 10))
    body.append(f'<path d="M{x0} {base + 14}H{n(end)}{ticks}" fill="none" stroke="{g["ink"]}"/>')
    words = 'window of 120 µN/m'
    body.append(finlandica(words, end - width(words, 15), base + 41, 15, g['muted']))
    return svg(W, H, 'Resonance in a driven spring: forty sections of amplitude against stiffness, each for a heavier mass, so the narrow peak moves across the surface.', body, crisp=False)


def thin(points, tolerance=.25):
    """Drop the points a straight line already passes through."""
    if len(points) < 3:
        return points
    (x0, y0), (x1, y1) = points[0], points[-1]
    gaps = [abs(y0 + (y1 - y0) * (x - x0) / (x1 - x0) - y) for x, y in points]
    k = max(range(len(points)), key=gaps.__getitem__)
    return [points[0], points[-1]] if gaps[k] <= tolerance else thin(points[:k + 1], tolerance)[:-1] + thin(points[k:], tolerance)


# ---------------------------------------------------------------- Matroska, a doll for every stage
RATIO, ASPECT, HEAD = .74, 1.75, .42
PROFILE = [(.42, .420), (.54, .404), (.66, .372), (.77, .378), (.92, .434), (1.08, .486), (1.24, .500), (1.40, .488), (1.56, .452), (1.67, .414), (1.75, .394)]
STAGES = [('2026', 'apron'), ('DATA', 'peony'), ('TRAINING', 'marigold'), ('INFERENCE', 'tulip'), ('2030', 'forget')]


def half(y):
    """Half the width of the doll at height y, for a doll one wide and 1.75 tall."""
    if not 0 <= y <= ASPECT:
        return -1
    if y <= HEAD:
        return math.sqrt(max(0, HEAD ** 2 - (HEAD - y) ** 2))
    i = 0
    while i < len(PROFILE) - 2 and y > PROFILE[i + 1][0]:
        i += 1
    p = [PROFILE[max(0, min(len(PROFILE) - 1, i + k))][1] for k in (-1, 0, 1, 2)]
    t = (y - PROFILE[i][0]) / (PROFILE[i + 1][0] - PROFILE[i][0])
    return .5 * (2 * p[1] + (p[2] - p[0]) * t + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * t ** 2 + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * t ** 3)


def doll(w, x, foot, colours, s):
    """A doll w cells wide standing at foot. Its rim, a lacquer body, and the dolls inside it, each .74 of the last."""
    h, cells = round(w * ASPECT), {}
    inside = lambda i, j, k: (lambda u, v: abs(u) <= half(v))(
        ((i + .5) / w - .5) / k, .98 + ((j + .5) / h * ASPECT - .98) / k)
    for j in range(h):
        for i in range(w):
            if not inside(i, j, 1):
                continue
            depth = max(k for k in range(len(colours)) if inside(i, j, RATIO ** k))
            k = RATIO ** depth
            core = depth == len(colours) - 1
            rim = not inside(i, j, k * RATIO ** .4) or not all(inside(i + a, j + b, k) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            c = colours[depth] if core or rim else 'lacquer'
            cells |= cellbox(x + s * i, foot - s * (h - j), s, s, c)
    return cells


def matroska():
    s, w, h, foot = 2, 2 * WIDE - 139, 200, 168  # 417 wide: two pixels to one
    hem = DATA['hem']['scarf']
    body, cells = [box(0, 0, w, h, 'ink')], {}
    for x in range(w):
        for y in range(8):
            v = hem['data'][y * 8 + x % 8]
            cells[x, y] = NAMES[hem['colors'][v - 1] if v else hem['ground']]
    body.append(runs(cells))
    sizes = [round(40 * RATIO ** k) for k in range(5)]
    columns = [max(s * size, 8 * len(word)) for size, (word, _) in zip(sizes, STAGES)]
    gap = (w - 40 - sum(columns)) / 4
    x, tones = 20, [c for _, c in STAGES]
    for k, (size, column, (word, tone)) in enumerate(zip(sizes, columns, STAGES)):
        middle = round(x + column / 2)
        d = doll(size, middle - size, foot, tones[k:], s)
        assert abs(size - 40 * RATIO ** k) <= .5
        body.append(runs(d) + runs(lettering(word, middle, 180, tone, anchor='middle')))
        x += column + gap
    return svg(w, h, 'Five Matroska dolls in a row, each three quarters the size of the one before and holding all that follow. They stand for the stages of the programme: '
               '2026, data, training, inference and 2030.', body)


# ---------------------------------------------------------------- the call
def call():
    words, folk = 'BRING A QUESTION', ['tulip', 'marigold', 'apron', 'blush', 'forget', 'amber', 'mint', 'peony']
    h, colours, k = 62, [], 0
    for ch in words:
        colours.append(folk[k % len(folk)])
        k += ch != ' '
    body = [screen(WIDE, h), runs(lettering(words, 11, 14, colours, 2)), runs(lettering('?', 11, 42, 'forget')),
            group(box(23, 42, 8, 8, 'forget'), 'cursor')]
    return svg(WIDE, h, 'Bring a question', body, '.cursor{animation:blink 1.06s steps(1) 12}@keyframes blink{50%{opacity:0}}')


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    drawn = {f.__name__ + '.svg': f() for f in (pipeline, canary, poise, galley, resolvent, matroska, call)}
    drawn |= {f'{f.__name__}-{g}.svg': f(g) for f in (opening, milfoil) for g in GROUNDS}
    for name, text in drawn.items():
        (OUT / name).write_text(text)
        print(f'{name:22}{len(text):>8} bytes')
    for stale in set(p.name for p in OUT.glob('*.svg')) - set(drawn):
        (OUT / stale).unlink()
