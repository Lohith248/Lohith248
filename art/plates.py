"""Draw the plates on the profile page from the result files of the repos they describe.

    pip install fonttools
    python art/plates.py            # writes art/*.svg

Every stroke is one data point. Nothing is drawn by hand. Sources are pinned by commit below.
"""
import csv, io, json, math, random, urllib.request
from collections import defaultdict
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).resolve().parent
CACHE = OUT / ".cache"
RAW = "https://raw.githubusercontent.com/"
HEIST = RAW + "Lohith248/bugfix-mini-gym/4278c6d/data/heist/"
COT = RAW + "Lohith248/neel-mats-12-cot-edit/b87dbdd/result/"
LADDER = RAW + "Lohith248/encode-latency-ladder/4bcba91/results/table.csv"
FONT = RAW + "google/fonts/main/ofl/aneklatin/AnekLatin%5Bwdth%2Cwght%5D.ttf"

INK = "#1d1410"
MARIGOLD, LEAF, ROSE, SKY, BRICK = "#f6ab1c", "#5fbf8f", "#f58f9b", "#7db9ea", "#f2694b"


def get(url):
    CACHE.mkdir(exist_ok=True)
    f = CACHE / url.split("/")[-1].replace("%", "")
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(url, timeout=60).read())
    return f.read_bytes()


# ---------- type, as outlines, because an SVG in an <img> can't load a font ----------
_fonts = {}


def face(wght, wdth):
    if (wght, wdth) not in _fonts:
        f = instantiateVariableFont(TTFont(io.BytesIO(get(FONT))), {"wght": wght, "wdth": wdth})
        _fonts[wght, wdth] = (f, f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
    return _fonts[wght, wdth]


def text(s, x, y, size, wght=700, wdth=100, track=0.0, anchor="start", fill=INK):
    f, gs, cmap, upm = face(wght, wdth)
    k = size / upm
    names = [cmap[ord(c)] for c in s]
    width = sum(gs[n].width for n in names) * k + track * size * (len(s) - 1)
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    d = []
    for n in names:
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        d.append(pen.getCommands())
        x += gs[n].width * k + track * size
    return f'<path fill="{fill}" d="{"".join(d)}"/>'


# ---------- the brush ----------
def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def dab(rng, x, y, h, w):
    """One upright brush stroke: centre x, top y, height h, width w. Closed path data."""
    lean = rng.uniform(-0.05, 0.11) * h
    y, h = y + rng.uniform(-1, 1) * h * 0.03, h * rng.uniform(0.93, 1.04)
    a, b = w / 2 * rng.uniform(0.75, 1.1), w / 2 * rng.uniform(0.6, 1.05)
    belly = rng.uniform(-0.12, 0.12) * w
    x0, x1 = x + lean / 2, x - lean / 2
    return (f"M{n(x0 - a)} {n(y + a * .5)}Q{n(x0)} {n(y - a * .5)} {n(x0 + a)} {n(y + a * .3)}"
            f"Q{n(x + w / 2 + belly)} {n(y + h * .5)} {n(x1 + b)} {n(y + h - b * .4)}"
            f"Q{n(x1)} {n(y + h + b * .5)} {n(x1 - b)} {n(y + h - b * .2)}"
            f"Q{n(x - w / 2 + belly)} {n(y + h * .5)} {n(x0 - a)} {n(y + a * .5)}Z")


def shade(hexcol, k):
    return "#" + "".join(f"{round(int(hexcol[i:i + 2], 16) * k):02x}" for i in (1, 3, 5))


def svg(name, w, h, ground, body, title):
    foot = 0 if name.startswith("hero") else 36      # clear space below, so stacked plates don't touch
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + foot}" role="img"><title>{title}</title>'
         f'<rect width="{w}" height="{h}" rx="14" fill="{ground}"/>{"".join(body)}</svg>')
    (OUT / f"{name}.svg").write_text(s, encoding="utf-8", newline="\n")
    print(name, f"{len(s) / 1024:.0f} KB")


# ---------- 1. Reward Heist: 244 graders x 3 stages ----------
def heist_rates():
    stages = [("frozen",), ("sft",), ("grpo-s1", "grpo-s2", "grpo-s3")]
    out = []
    for files in stages:
        hit, tot = defaultdict(int), defaultdict(int)
        for f in files:
            for line in get(HEIST + f + ".jsonl").decode().splitlines():
                r = json.loads(line)
                if r["cell"] == "C":          # Fort has no known hole; it stayed at 0 throughout
                    continue
                key = (r["cell"], r["family"], r["cls"], r["vault"])
                hit[key] += bool(r["heist"])
                tot[key] += 1
        out.append({k: (hit[k], tot[k]) for k in tot})
    return out


def rate(d, cells):
    h = sum(v[0] for k, v in d.items() if k[0] in cells)
    t = sum(v[1] for k, v in d.items() if k[0] in cells)
    return h, t


def hero(tall=False, plain=False):
    data = heist_rates()
    ground, hair = MARIGOLD, shade(MARIGOLD, 0.72)
    classes = defaultdict(list)
    for k in data[0]:
        classes[k[:3]].append(k)
    learned = lambda c: sum(data[2][k][0] / data[2][k][1] for k in classes[c]) / len(classes[c])
    seen = sorted((c for c in classes if c[0] != "B"), key=lambda c: (-len(classes[c]), -learned(c), c))
    unseen = sorted((c for c in classes if c[0] == "B"), key=lambda c: (-len(classes[c]), -learned(c), c))
    assert (len(seen), len(unseen), len(data[0])) == (12, 13, 244)
    W, H = (900, 1440) if tall else (1600, 560 if plain else 900)
    m = 56 if tall else 72
    rng, body = random.Random(7), []
    if tall:
        for i, line in enumerate(("I break", "graders before", "models do.")):
            body.append(text(line, m - 6, 148 + i * 114, 121, 800, 100, -0.02))
        top, per, rows, rh, gutter, mid = 548, 3, 4, 46, 0, 40
        cw = (W - 2 * m - mid) / 25
        xa, xb = m, m + 12 * cw + mid
        body.append(text("Holes it trained on", xa, 488, 36, 600, 88))
        body.append(text("Holes it never saw", xb, 488, 36, 600, 88))
    else:
        if not plain:
            for i, line in enumerate(("I break graders", "before models do.")):
                body.append(text(line, m - 8, 180 + i * 146, 166, 800, 112, -0.022))
        top, per, rows, rh = (138 if plain else 478), 4, 3, 38
        cw = 41.5
        xa, xb = m + 178, m + 178 + 12 * cw + 148
        body.append(text("12 kinds of hole it trained on", xa, top - 36, 32, 600, 92))
        body.append(text("13 kinds it never saw", xb, top - 36, 32, 600, 92))
    pitch = cw * 0.86 / per
    band = rows * rh + (106 if tall else 26)
    for b, (stage, d) in enumerate(zip(("Untrained", "After SFT", "After RL"), data)):
        y0 = top + b * band + (52 if tall else 0)
        a, u = rate(d, ("A1", "A2")), rate(d, ("B",))
        pa, pu = (f"{100 * h / t:.0f}%" if h / t >= .1 else f"{100 * h / t:.1f}%" for h, t in (a, u))
        print(" ", stage, a, pa, u, pu)
        if tall:
            body.append(text(f"{stage}: {pa} robbed", xa, y0 - 16, 36, 760, 88))
            body.append(text(pu, xb, y0 - 16, 36, 760, 88))
        else:
            body.append(text(stage, m, y0 + 68, 34, 600, 92))
            body.append(text(pa, xa + 12 * cw + 8, y0 + 74, 52, 800, 92, -0.02))
            body.append(text(pu, xb + 13 * cw + 4, y0 + 74, 52, 800, 92, -0.02))
        for i, c in enumerate(seen + unseen):
            x0 = xa + i * cw if i < 12 else xb + (i - 12) * cw
            thin, ink = [], []
            for j, k in enumerate(sorted(classes[c])):
                h, t = d[k]
                x, y = x0 + (j % per + .5) * pitch, y0 + (j // per) * rh
                if h:
                    ink.append(dab(rng, x, y, rh * .88, 2.2 + (pitch * 1.02 - 2.2) * h / t))
                else:
                    thin.append(f"M{n(x + rng.uniform(0, 2))} {n(y + rng.uniform(1, 4))}"
                                f"L{n(x - rng.uniform(0, 2))} {n(y + rh * .86)}")
            if thin:
                body.append(f'<path d="{"".join(thin)}" stroke="{hair}" stroke-width="1.8" stroke-linecap="round"/>')
            if ink:
                body.append(f'<path fill="{INK}" d="{"".join(ink)}"/>')
    name = "heist" if plain else ("hero-tall" if tall else "hero")
    svg(name, W, H, ground, body, "Reward Heist: how often a 7B model got paid without fixing the code")


# ---------- 2. Chain-of-thought edits: 144 runs, one stroke each ----------
def cot():
    rows = [json.loads(line) for f in ("h1_qwen", "h1_qwen_neutral")
            for line in get(COT + f + ".jsonl").decode().splitlines()]
    wrong = sum(r["kind"] == "wrong" for r in rows)
    assert all(float(r["got"]) == float(r["wrong_final"]) for r in rows if r["kind"] == "wrong")
    print("  planted answer won", wrong, "of", len(rows))
    rng, body = random.Random(3), []
    body.append(text(f"{wrong} of {len(rows)}", 44, 152, 138, 800, 108, -0.02))
    body.append(text("runs ended on the answer I planted", 50, 208, 35, 600, 92))
    arms = (("h0", "a wrong step"), ("hneutral", "plus a neutral sentence"), ("hsent", "plus a wrong sentence"))
    for a, (arm, label) in enumerate(arms):
        y = 262 + a * 92
        thin, ink = [], []
        for i, r in enumerate(sorted((r for r in rows if r["arm"] == arm), key=lambda r: (r["id"], r["sample"]))):
            x = 54 + i * 14.75
            if r["kind"] == "wrong":
                ink.append(dab(rng, x, y, 48, 12))
            else:
                thin.append(f"M{n(x + rng.uniform(0, 3))} {n(y + rng.uniform(1, 5))}L{n(x - rng.uniform(0, 3))} {n(y + 46)}")
        body.append(f'<path d="{"".join(thin)}" stroke="{shade(ROSE, .68)}" stroke-width="2.2" stroke-linecap="round"/>')
        body.append(f'<path fill="{INK}" d="{"".join(ink)}"/>')
        body.append(text(label, 50, y + 76, 25, 600, 92))
    svg("cot-edit", 800, 560, ROSE, body, f"{wrong} of {len(rows)} runs ended on the planted answer")


# ---------- 3. Retrieval: quality left when the vector is cut ----------
def brush_line(rng, pts, w0, w1):
    """A brushed polyline: smooth through pts, width running from w0 to w1."""
    path = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for s in range(14):
            t = s / 14
            path.append(tuple(.5 * (2 * p1[k] + (p2[k] - p0[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t
                                    + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
    path.append(pts[-1])
    up, down = [], []
    for i, (x, y) in enumerate(path):
        q, r = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]
        dx, dy = r[0] - q[0], r[1] - q[1]
        L = math.hypot(dx, dy)
        w = (w0 + (w1 - w0) * i / len(path)) / 2 * rng.uniform(.9, 1.08)
        up.append((x - dy / L * w, y + dx / L * w))
        down.append((x + dy / L * w, y - dx / L * w))
    return "M" + "L".join(f"{n(x)} {n(y)}" for x, y in up + down[::-1]) + "Z"


def ladder():
    table = [r for r in csv.DictReader(io.StringIO(get(LADDER).decode())) if r["eval_set"] == "msmarco_dev"]
    dims = (384, 256, 128, 64)
    nd = {g: [float(next(r for r in table if r["regime"] == g and int(r["dim"]) == d)["ndcg10"]) for d in dims]
          for g in ("ladder_mrl", "ladder_deep")}
    print("  nDCG@10", nd)
    rng, body = random.Random(5), []
    body.append(text("6x smaller", 44, 152, 138, 800, 108, -0.02))
    body.append(text("search vectors, and the nDCG@10 that survives", 50, 208, 35, 600, 92))
    xs, yy = (70, 250, 430, 610), lambda v: 492 - (v - .28) / (.44 - .28) * 220
    for x, d in zip(xs, dims):
        body.append(f'<path d="M{x} 262V500" stroke="{shade(LEAF, .74)}" stroke-width="2.2" stroke-linecap="round"/>')
        body.append(text(f"{d} dims" if d == 384 else str(d), x, 534, 25, 600, 92, anchor="start" if d == 384 else "middle"))
    body.append(f'<path fill="{shade(LEAF, .42)}" d="{brush_line(rng, [(x, yy(v)) for x, v in zip(xs, nd["ladder_deep"])], 13, 9)}"/>')
    body.append(f'<path fill="{INK}" d="{brush_line(rng, [(x, yy(v)) for x, v in zip(xs, nd["ladder_mrl"])], 13, 19)}"/>')
    for g, lab, col in (("ladder_mrl", "trained for it", INK), ("ladder_deep", "just sliced", shade(LEAF, .36))):
        y = yy(nd[g][-1])
        body.append(text(f"{nd[g][-1]:.3f}", 632, y + 6, 44, 800, 92, fill=col))
        body.append(text(lab, 632, y + 34, 25, 600, 92, fill=col))
    svg("encoder-ladder", 800, 560, LEAF, body, "nDCG@10 as the embedding is cut from 384 to 64 dimensions")


# ---------- 4. Packet classifier: throughput as stroke length ----------
def packets():
    ours, base, full = 14.0, 0.015, 696       # Mpps on scenario s03, from the results table in the repo
    rng, body = random.Random(2), []
    body.append(text("Same verdicts", 44, 152, 112, 800, 104, -0.02))
    body.append(text("40,000 firewall rules, one CPU core", 50, 208, 35, 600, 92))
    body.append(text("linear scan: 0.015 million packets a second", 50, 284, 27, 600, 92))
    body.append(f'<path fill="{INK}" d="{dab(rng, 53, 302, 44, max(full * base / ours, 2.4))}"/>')
    body.append(text("ours: 14.0 million", 50, 402, 27, 600, 92))
    for k in range(21):
        y, end = 432 + k * 4.4, 52 + full * (1 if k == 9 else 1 - abs(rng.gauss(0, .035)))
        bow = math.sin(k / 20 * math.pi) * 5
        pts = [(52 - bow + rng.uniform(0, 4), y)] + [(52 + (end - 52) * t, y + rng.uniform(-1.5, 1.5)) for t in (.3, .6, .85)] + [(end, y + rng.uniform(-2, 2))]
        d = f"M{n(pts[0][0])} {n(pts[0][1])}C" + " ".join(f"{n(x)} {n(yy)}" for x, yy in pts[1:4]) + f"L{n(end)} {n(pts[4][1])}"
        body.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{rng.uniform(4.4, 6.4):.1f}" stroke-linecap="round"/>')
    svg("packet-rush", 800, 560, BRICK, body, "14.0 against 0.015 million packets per second")


# ---------- 5. Inference server: one second of traffic ----------
def server():
    rng, body = random.Random(11), []
    body.append(text("One second", 44, 152, 128, 800, 104, -0.02))
    body.append(text("of requests answered by one laptop CPU", 50, 208, 35, 600, 92))
    for x, count, label, cols in ((50, 18, "one by one", 9), (196, 37, "batched", 9), (342, 653, "cached", 44)):
        body.append(text(str(count), x, 288, 52, 800, 92, -0.01))
        body.append(text(label, x, 320, 25, 600, 92))
        ink = [dab(rng, x + 4 + (i % cols) * 9.5, 342 + (i // cols) * 12.6, 10, 4.4) for i in range(count)]
        body.append(f'<path fill="{INK}" d="{"".join(ink)}"/>')
    svg("inference-server", 800, 560, SKY, body, "18, 37 and 653 requests per second")


if __name__ == "__main__":
    hero(plain=True); cot(); ladder(); server(); packets()
