"""Builds assets/timo/atlas.png and assets/timo/timo.css for the landing page.

The base art is the app's own Little Timo sprite sheets (36x32 frames, vendored
in tools/timo/src/, copied from jadual/assets/mascot/widget-*-sheet-1x.png).
Two kinds of frame are derived from them, so the page's Timo is the same
character as the app's:

  sit-*   the frame with its legs and shadow removed and new legs hung from the
          body's lower corners, swinging. Tone "d" is for dark perches such as
          the Play button: pale legs, because the body outline and legs are the
          same navy as the button. Add "l" to the tone loop for a light perch.
  hike-*  the frame turned to face right, with a cap, a backpack with a bedroll and
          a trekking stick, and an 8-step walking cycle.

Run: python3 tools/timo/build.py
"""
import json
import math
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / 'assets' / 'timo'
FW, FH = 36, 32

INK = (0x1b, 0x22, 0x33, 255)
PAPER = (0xfb, 0xfa, 0xf5, 255)
SHADE = (0xc9, 0xc4, 0xb5, 255)
RED = (0xe8, 0x83, 0x6f, 255)
RED_HI = (0xf4, 0xa5, 0x94, 255)
ORANGE = (0xff, 0xb0, 0x70, 255)
ORANGE_DK = (0xe0, 0x8a, 0x4a, 255)
BLUE = (0x8e, 0xc5, 0xff, 255)
WOOD = (0x8a, 0x5a, 0x3c, 255)


def load(name):
    meta = json.loads((HERE / 'src' / f'{name}.json').read_text())
    sheet = Image.open(HERE / 'src' / f'{name}.png').convert('RGBA')
    frames = [sheet.crop((i * FW, 0, (i + 1) * FW, FH)) for i in range(meta['frames'])]
    return frames, meta['durations_ms'], meta['loop']


def body_rows(fr):
    """First and last row of the body box: rows where a 10+ px run of ink spans the width."""
    rows = []
    for y in range(FH):
        run = best = 0
        for x in range(FW):
            if fr.getpixel((x, y)) == INK:
                run += 1
                best = max(best, run)
            else:
                run = 0
        if best >= 10:
            rows.append(y)
    return rows[0], rows[-1]


def put(fr, x, y, c):
    if 0 <= x < FW and 0 <= y < FH:
        fr.putpixel((x, y), c)


def stamp(fr, art, x0, y0, key):
    for dy, line in enumerate(art):
        for dx, ch in enumerate(line):
            if ch in key:
                put(fr, x0 + dx, y0 + dy, key[ch])


# Legs of a seated Timo: a thigh out from each lower corner of the body, then
# the shin hanging down and swinging. Same 1px ink line as the app's legs; on a
# dark perch the line is paper-coloured, because navy on navy would vanish.
# (shift of the shin for the left leg, for the right leg) per phase.
SWING = [(0, 0), (1, 0), (1, -1), (0, -1), (0, 0), (-1, 0), (-1, 1), (0, 1)]


def sit(fr, phase, tone):
    fr = fr.copy()
    top, bot = body_rows(fr)
    for y in range(bot + 1, FH):
        for x in range(FW):
            fr.putpixel((x, y), (0, 0, 0, 0))
    leg = INK if tone == 'l' else PAPER
    sl, sr = SWING[phase % len(SWING)]
    for hip, s, out in ((13, sl, -1), (22, sr, 1)):
        put(fr, hip, bot + 1, leg)
        put(fr, hip - out, bot + 1, leg)
        put(fr, hip + s, bot + 2, leg)
        put(fr, hip + s, bot + 3, leg)
        put(fr, hip + s, bot + 4, leg)
        put(fr, hip + s + out, bot + 4, leg)
    return fr


PACK = [
    '..mmmm...',
    '.ammmma..',
    '.aaaaaaa.',
    'aOOOOOOOa',
    'aOooooOOa',
    'aOooooOOa',
    'aOOOOOOOa',
    'aOOOOOOOa',
    'aOOOOOOOa',
    '.aaaaaaa.',
]
PACK_KEY = {'a': INK, 'O': ORANGE, 'o': ORANGE_DK, 'm': BLUE}

# A cap with a visor pointing the way he walks (right). Row 0 is 4 rows above the head's top edge.
CAP = [
    '...aaaaaaaa......',
    '..aRRRRRRRRa.....',
    '.aRhRRRRRRRRa....',
    'aRRRRRRRRRRRRaaaa',
    '...........aaaaaa',
]
CAP_KEY = {'a': INK, 'R': RED, 'h': RED_HI}

PINK = (0xff, 0x94, 0xc2, 255)

STAND = [(16, False), (19, False)]  # (x, lifted) for the far leg, then the near leg


def gait(i, n=8):
    """Leg positions for step i of an n-step walk: each leg swings back and forth, lifting while it comes forward."""
    def leg(th, side):
        return 17 + side + round(4 * math.sin(th)), math.cos(th) > .3
    th = 2 * math.pi * i / n
    far, near = leg(th + math.pi, -1), leg(th, 1)
    return [far, near], (1 if near[0] >= 19 else 0), (1 if i % 4 == 0 else 0)


def hike(fr, legs, stick_lean, hop=0, happy=False):
    """The app's frame turned to face right, with a cap, a backpack and a trekking stick."""
    top, bot = body_rows(fr)
    shadow = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    for y in range(bot + 3, FH):
        for x in range(FW):
            shadow.putpixel((x, y), fr.getpixel((x, y)))
    body = fr.copy()
    for y in range(bot + 1, FH):
        for x in range(FW):
            body.putpixel((x, y), (0, 0, 0, 0))
    for y in range(top + 6, top + 12):
        for x in range(0, 10):
            body.putpixel((x, y), (0, 0, 0, 0))
    for y in range(top + 4, top + 12):
        for x in range(12, 24):
            body.putpixel((x, y), PAPER)
    # the screen sits on the front half of the head, with one near eye and one far eye
    for y in range(top + 4, top + 12):
        for x in range(16, 24):
            body.putpixel((x, y), (0xff, 0xe4, 0x5c, 255))
    if happy:
        for dx, dy in ((19, 7), (20, 6), (21, 7)):
            put(body, dx, top + dy, INK)
    else:
        for dx, dy in ((19, 6), (20, 6), (19, 7), (20, 7)):
            put(body, dx, top + dy, INK)
    put(body, 23, top + 6, INK)
    put(body, 23, top + 7, INK)
    put(body, 17, top + 8, PINK)
    put(body, 18, top + 8, PINK)
    for dx, dy in ((19, 9), (20, 10), (21, 10), (22, 10), (23, 9)):
        put(body, dx, top + dy, INK)

    out = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    stamp(out, PACK, 2, top + 1, PACK_KEY)
    out.alpha_composite(body)
    stamp(out, CAP, 11, top - 4, CAP_KEY)
    # the trekking stick: held in the near hand, planted ahead, leaning with the stride
    ground = bot + 2
    put(out, 28, top + 9, INK)
    for y in range(top + 8, ground + 1):
        lean = stick_lean if y > (top + 8 + ground) // 2 else 0
        put(out, 29 + lean, y, WOOD)
    put(out, 29, top + 8, INK)

    fg = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
    fg.paste(out, (0, -hop))
    # legs are drawn after the bob, so the feet stay on the ground while the body rises
    for x, lifted in legs:
        for y in range(bot + 1 - hop, bot + 1):
            put(fg, x, y, INK)
        if lifted:
            put(fg, x, bot + 1, INK)
            put(fg, x + 1, bot + 1, INK)
        else:
            put(fg, x, bot + 1, INK)
            put(fg, x, bot + 2, INK)
            put(fg, x + 1, bot + 2, INK)
    final = shadow.copy()
    final.alpha_composite(fg)
    return final


ANIMS = []  # (name, frames, durations_ms, loop)


def add(name, frames, durs, loop):
    ANIMS.append((name, frames, durs, loop))


idle, idle_d, _ = load('idle')
wave, wave_d, _ = load('wave')
sleep, sleep_d, _ = load('sleep')

add('hike-idle', [hike(f, STAND, 0) for f in idle], idle_d, True)
add('hike-walk', [hike(idle[0], *gait(i)[:2], hop=gait(i)[2]) for i in range(8)], [90] * 8, True)
HOP = [0, 2, 4, 5, 3, 1]
add('hike-wave', [hike(idle[i], STAND, 0, hop=h, happy=True) for i, h in enumerate(HOP)], [80, 80, 80, 90, 90, 100], False)

for tone in ('d',):
    add(f'sit-idle-{tone}', [sit(f, i, tone) for i, f in enumerate(idle)], [240] * 8, True)
    add(f'sit-wave-{tone}', [sit(f, i, tone) for i, f in enumerate(wave)], wave_d, False)
    add(f'sit-sleep-{tone}', [sit(f, 0, tone) for f in sleep], sleep_d, True)
    for r in ('giggle', 'heart', 'boop', 'question', 'startle'):
        fs, ds, _ = load(f'tap-{r}')
        add(f'sit-{r}-{tone}', [sit(f, i, tone) for i, f in enumerate(fs)], ds, False)


# Scenery for the forest trail: a far and a near layer, each a tile that repeats sideways.
# Shapes are filled masks; the outline is added around them, so every sprite shares one drawing style.
def shape(pixels, fill):
    """pixels: set of (x, y); fill(x, y, w, h) -> colour. Returns an image with a 1px outline."""
    xs = [x for x, _ in pixels]
    ys = [y for _, y in pixels]
    x0, y0, w, h = min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
    img = Image.new('RGBA', (w + 2, h + 2), (0, 0, 0, 0))
    for x, y in pixels:
        img.putpixel((x - x0 + 1, y - y0 + 1), fill(x - x0, y - y0, w, h))
    return img


def outline(img, colour):
    out = img.copy()
    for y in range(img.height):
        for x in range(img.width):
            if img.getpixel((x, y))[3]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < img.width and 0 <= ny < img.height and img.getpixel((nx, ny))[3]:
                    out.putpixel((x, y), colour)
                    break
    return out


def ellipse(cx, cy, rx, ry):
    return {(x, y) for x in range(cx - rx, cx + rx + 1) for y in range(cy - ry, cy + ry + 1)
            if ((x - cx) / (rx + .5)) ** 2 + ((y - cy) / (ry + .5)) ** 2 <= 1}


def dome(cx, cy, rx, ry):
    """The top half of an ellipse with a flat base, so the shape stands on the ground instead of hovering."""
    return {(x, y) for x, y in ellipse(cx, cy, rx, ry) if y <= cy}


class Palette:
    def __init__(self, far):
        mix = (lambda c: tuple(int(v * .6 + 243 * .4) if i < 3 else 255 for i, v in enumerate(c))) if far else (lambda c: c)
        self.ink = mix(INK)
        self.leaf, self.leaf_dk = mix((0xa9, 0xd7, 0xa0, 255)), mix((0x7f, 0xb2, 0x7a, 255))
        self.wood = mix(WOOD)


def lit(light, dark):
    return lambda x, y, w, h: dark if x >= w * .62 or (y >= h * .8 and x >= w * .4) else light


def pine(pal, tiers):
    px = set()
    for t in range(tiers):
        hw = 3 + 2 * t
        for r in range(7):
            half = round(hw * (r + 1) / 7)
            px |= {(x, t * 5 + r) for x in range(-half, half + 1)}
    trunk = {(x, y) for x in (-1, 0) for y in range(tiers * 5 + 2, tiers * 5 + 5)} | {(-2, tiers * 5 + 4), (1, tiers * 5 + 4)}
    leaf = outline(shape(px, lit(pal.leaf, pal.leaf_dk)), pal.ink)
    stem = outline(shape(trunk, lambda *a: pal.wood), pal.ink)
    img = Image.new('RGBA', (leaf.width, leaf.height + 3), (0, 0, 0, 0))
    img.alpha_composite(stem, (leaf.width // 2 - stem.width // 2 + 1, leaf.height - 3))
    img.alpha_composite(leaf, (0, 0))
    return img


def roundtree(pal, r):
    crown = outline(shape(ellipse(0, 0, r, r), lit(pal.leaf, pal.leaf_dk)), pal.ink)
    stem = outline(shape({(x, y) for x in (-1, 0) for y in range(r // 2 + 2)} | {(-2, r // 2 + 1), (1, r // 2 + 1)}, lambda *a: pal.wood), pal.ink)
    img = Image.new('RGBA', (crown.width, crown.height + stem.height - 2), (0, 0, 0, 0))
    img.alpha_composite(stem, (crown.width // 2 - stem.width // 2 + 1, crown.height - 2))
    img.alpha_composite(crown, (0, 0))
    return img


def bush(pal, rx):
    return outline(shape(dome(0, 0, rx, rx // 2 + 2), lit(pal.leaf, pal.leaf_dk)), pal.ink)


def tile(w, h, items, pal):
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    for x, make, *args in items:
        sp = make(pal, *args)
        sp = sp.crop(sp.getbbox())
        img.alpha_composite(sp, (x, h - sp.height))
    return img


def scenery():
    near, far = Palette(False), Palette(True)
    sets = {
        'forest-near': tile(312, 30, [(8, pine, 3), (52, roundtree, 6), (96, pine, 2), (134, bush, 5), (160, pine, 3),
                                      (206, roundtree, 7), (252, bush, 4), (276, pine, 2)], near),
        'forest-far': tile(208, 22, [(6, pine, 2), (38, roundtree, 4), (70, pine, 2), (104, bush, 4), (128, roundtree, 4),
                                     (160, pine, 2), (190, bush, 3)], far),
    }
    for name, img in sets.items():
        img.save(OUT / f'{name}.png', optimize=True)
    return sets


# The climb: a small mountain with a trail up its left slope, and a flag at the summit. The geometry is
# written into the CSS as custom properties, so assets/timo.js follows the same slope the picture draws.
CLIMB = dict(w=176, h=30, f=34, t=112, rise=26, x0=4, x1=111, pole=124)
SNOW, SNOW_SH = PAPER, (0xe3, 0xe9, 0xf2, 255)
ROCK, ROCK_DK = (0xc5, 0xd6, 0xea, 255), (0xa3, 0xb8, 0xd4, 255)


def slope(x, c=CLIMB):
    """Height above the ground, in pixels, of the trail at column x."""
    if x <= c['f']:
        return 0
    if x >= c['t']:
        return c['rise']
    return int(c['rise'] * (x - c['f']) / (c['t'] - c['f']) + .5)


def ridge(heights, rock, rock_dk, ink, snow_min=None, dark_from=None, snow=SNOW, snow_sh=SNOW_SH):
    c = CLIMB
    px = Image.new('RGBA', (c['w'], c['h']), (0, 0, 0, 0))
    for x, hgt in heights.items():
        for yy in range(hgt):
            col = rock_dk if dark_from is not None and x >= dark_from else rock
            if snow_min is not None and yy >= snow_min + ((x // 3) % 2):
                col = snow_sh if dark_from is not None and x >= dark_from else snow
            px.putpixel((x, c['h'] - 1 - yy), col)
    return outline(px, ink)


def mountain():
    c = CLIMB
    near, far = Palette(False), Palette(True)
    mix = lambda col: tuple(int(v * .6 + 243 * .4) if i < 3 else 255 for i, v in enumerate(col))
    back = {x: max(0, round(20 - abs(x - 146) * 20 / 34)) for x in range(112, c['w'])}
    hill = {x: max(0, round(9 - abs(x - 22) * 9 / 26)) for x in range(0, 49)}
    main = {}
    for x in range(c['f'] + 1, c['t']):
        main[x] = slope(x) + 1
    for x in range(c['t'], c['t'] + 16):
        main[x] = c['rise'] + 1
    for x in range(c['t'] + 16, c['t'] + 56):
        main[x] = max(0, c['rise'] + 1 - round(c['rise'] * (x - c['t'] - 15) / 40))
    img = Image.new('RGBA', (c['w'], c['h']), (0, 0, 0, 0))
    img.alpha_composite(ridge(hill, mix(ROCK), mix(ROCK_DK), far.ink))
    img.alpha_composite(ridge(back, mix(ROCK), mix(ROCK_DK), far.ink, snow_min=14, dark_from=146,
                              snow=mix(SNOW), snow_sh=mix(SNOW_SH)))
    img.alpha_composite(ridge(main, ROCK, ROCK_DK, near.ink, snow_min=c['rise'] - 7, dark_from=c['t'] + 16))
    for x, tiers in ((14, 2), (24, 3)):
        sp = pine(near, tiers)
        sp = sp.crop(sp.getbbox())
        img.alpha_composite(sp, (x, c['h'] - sp.height))
    return img


FLAG_ROWS = 30


def flag():
    """Two frames, 12x30: a pole with a yellow pennant that flutters."""
    sheet = Image.new('RGBA', (24, FLAG_ROWS), (0, 0, 0, 0))
    yellow = (0xff, 0xe4, 0x5c, 255)
    for f in range(2):
        ox = f * 12
        for y in range(FLAG_ROWS):
            sheet.putpixel((ox + 0, y), INK)
        sheet.putpixel((ox + 0, 0), (0, 0, 0, 0))
        for y, (x0, x1) in enumerate(((1, 10), (1, 11), (1, 10), (1, 9), (1, 8), (1, 7))):
            shift = (1 if f and y >= 3 else 0)
            for x in range(x0, x1 + 1 + shift):
                edge = y in (0, 5) or x in (x0, x1 + shift)
                sheet.putpixel((ox + x, 1 + y), INK if edge else yellow)
    return sheet


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tiles = scenery()
    mountain().save(OUT / 'mountain.png', optimize=True)
    flag().save(OUT / 'flag.png', optimize=True)
    cols = max(len(f) for _, f, _, _ in ANIMS)
    atlas = Image.new('RGBA', (cols * FW, len(ANIMS) * FH), (0, 0, 0, 0))
    css = ['/* Generated by tools/timo/build.py. Do not edit. */']
    css.append(f':root{{--timo-aw:{cols * FW};--timo-ah:{len(ANIMS) * FH}}}')
    for row, (name, frames, durs, loop) in enumerate(ANIMS):
        for i, f in enumerate(frames):
            atlas.paste(f, (i * FW, row * FH))
        total = sum(durs)
        sel = '.timo[data-a="%s"]' % name.rsplit('-', 1)[0] + '[data-tone="%s"]' % name.rsplit('-', 1)[1] \
            if name.startswith('sit-') else '.timo[data-a="%s"]' % name
        kf, t = [], 0
        for i, d in enumerate(durs):
            kf.append(f'{t / total * 100:.3f}%{{background-position-x:calc(-{i * FW}px*var(--s))}}')
            t += d
        kf.append(f'100%{{background-position-x:calc(-{(len(frames) - 1) * FW}px*var(--s))}}')
        css.append(f'@keyframes timo-{name}{{{"".join(kf)}}}')
        css.append(f'{sel}{{background-position-y:calc(-{row * FH}px*var(--s));'
                   f'animation:timo-{name} {total}ms steps(1,end) {"infinite" if loop else "1 forwards"}}}')
    css.append('.timo{--s:3;position:absolute;z-index:4;width:calc(36px*var(--s));height:calc(32px*var(--s));pointer-events:none;'
               'background:url(atlas.png) 0 0/calc(var(--timo-aw)*1px*var(--s)) calc(var(--timo-ah)*1px*var(--s)) no-repeat;'
               'image-rendering:pixelated;touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none}')
    # Only the body takes taps, so the empty part of the frame never blocks the button or text under it.
    css.append('.timo::after{content:"";position:absolute;left:calc(9px*var(--s));top:calc(11px*var(--s));width:calc(18px*var(--s));'
               'height:calc(20px*var(--s));pointer-events:auto;cursor:pointer}')
    css.append('.timo.timo--wait{opacity:0}')
    # A hiker walks along the line where one section ends and the next begins.
    css.append('.timo-lane{position:absolute;left:0;right:0;bottom:0;height:0;pointer-events:none;z-index:4}')
    css.append('.timo-lane{--s:3}.timo-lane .timo{left:28%;bottom:calc(-2px*var(--s))}')
    css.append('.timo-far,.timo-near{position:absolute;left:0;right:0;bottom:0;pointer-events:none;background-repeat:repeat-x;'
               'background-position:0 100%;image-rendering:pixelated}.timo-far{z-index:1}.timo-near{z-index:2}')
    for biome in ('forest',):
        for layer in ('far', 'near'):
            w, h = tiles[f'{biome}-{layer}'].size
            css.append(f'.timo-lane[data-biome="{biome}"] .timo-{layer}{{background-image:url({biome}-{layer}.png);'
                       f'height:calc({h}px*var(--s));background-size:calc({w}px*var(--s)) calc({h}px*var(--s))}}')
    c = CLIMB
    css.append(f'.timo-stage{{position:absolute;left:50%;bottom:0;width:calc({c["w"]}px*var(--s));height:calc({c["h"]}px*var(--s));'
               f'margin-left:calc({-c["w"] // 2}px*var(--s));--f:{c["f"]};--t:{c["t"]};--r:{c["rise"]};--x0:{c["x0"]};--x1:{c["x1"]};pointer-events:none}}')
    css.append('.timo-mountain{position:absolute;inset:0;z-index:1;background:url(mountain.png) 0 100%/100% 100% no-repeat;image-rendering:pixelated}')
    css.append('.timo-stage .timo{left:calc((var(--x0) - 17)*1px*var(--s));bottom:calc(-2px*var(--s))}')
    css.append(f'.timo-flag{{position:absolute;z-index:3;left:calc({c["pole"]}px*var(--s));bottom:calc({c["rise"]}px*var(--s));width:calc(12px*var(--s));'
               f'height:calc({FLAG_ROWS}px*var(--s));background:url(flag.png) 0 0/calc(24px*var(--s)) calc({FLAG_ROWS}px*var(--s)) no-repeat;'
               'image-rendering:pixelated;clip-path:inset(100% 0 0 0);transition:clip-path .5s steps(8);animation:timo-flag .5s steps(1,end) infinite}')
    css.append('@keyframes timo-flag{0%{background-position-x:0}50%{background-position-x:calc(-12px*var(--s))}}')
    css.append('.timo-stage[data-top] .timo-flag{clip-path:inset(0)}')
    css.append('#widgets{padding-bottom:210px!important}@media (max-width:760px){#widgets{padding-bottom:150px!important}}')
    css.append('@media (max-width:760px){.timo,.timo-lane{--s:2}}')
    css.append('@media (prefers-reduced-motion:reduce){.timo{animation:none!important}}')
    atlas.save(OUT / 'atlas.png', optimize=True)
    (OUT / 'timo.css').write_text('\n'.join(css) + '\n')
    prev = Image.new('RGBA', atlas.size, (243, 240, 230, 255))
    prev.alpha_composite(atlas)
    prev.save(HERE / 'preview.png')
    print(f'{len(ANIMS)} animations, atlas {atlas.size}, {(OUT / "atlas.png").stat().st_size} bytes')
    for n, f, d, l in ANIMS:
        print(f'  {n}: {len(f)} frames, {sum(d)}ms, {"loop" if l else "once"}')


if __name__ == '__main__':
    main()
