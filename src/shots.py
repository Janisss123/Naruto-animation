"""Every shot of the film. Signature: fn(c, t, d) with t = local seconds, d = shot duration."""
import math
import skia
from gfx import *
from fx import *
from chars import *
from chars import _plate

CX, CY = W / 2, H / 2

class Cam:
    def __init__(self, c, zoom=1.0, x=0.0, y=0.0, rot=0.0, shake=0.0, t=0.0, cx=CX, cy=CY):
        self.c = c
        c.save()
        sx = sy = 0
        if shake > 0:
            sx = (math.sin(t * 91.3) + math.sin(t * 53.1)) * shake
            sy = (math.cos(t * 77.7) + math.sin(t * 61.9)) * shake
        c.translate(cx + sx, cy + sy)
        c.rotate(rot)
        c.scale(zoom, zoom)
        c.translate(-cx + x, -cy + y)
    def __enter__(self):
        return self
    def __exit__(self, *a):
        self.c.restore()

def lit(c, fn, lights=(), shadow=None):
    """Draw fn() into a layer, then tint it with lights (shader, alpha) using src-atop."""
    c.saveLayer(None, None)
    fn()
    if shadow is not None:
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=shadow, blend='srcatop'))
    for sh in lights:
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=sh, blend='srcatop'))
    c.restore()

def side_light(col, a, from_left=True, x0=0, x1=W):
    if from_left:
        return lin(x0, 0, x1, 0, [hexc(col, a), hexc(col, 0)])
    return lin(x0, 0, x1, 0, [hexc(col, 0), hexc(col, a)])

def under_light(col, a, y0=H, y1=H * 0.3):
    return lin(0, y0, 0, y1, [hexc(col, a), hexc(col, 0)])

def dark_top(a, y0=0, y1=H * 0.6, col='#000010'):
    return lin(0, y0, 0, y1, [hexc(col, a), hexc(col, 0)])

def lightning_flash_at(t, times, dur=0.18):
    a = 0.0
    for tt in times:
        if tt <= t < tt + dur:
            k = (t - tt) / dur
            a = max(a, (1 - k) * (0.7 + 0.3 * math.sin(k * 30)))
    return a

# =====================================================================  HOOK
def hook(c, t, d):
    fl = lightning_flash_at(t, [0.05, 1.6])
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 3 * fl, t):
        sky(c, [hexc('#05060c'), hexc('#141a2e'), hexc('#2a1a2a')])
        clouds(c, t, (70, 80, 110), 0.7, 40, -100, 600, 5, 1.2)
        if fl > 0.2:
            lightning(c, 1500, -50, 1300, 700, 11 if t < 1 else 23, width=6, alpha=fl)
        rain(c, t, 300, 14, alpha=0.25, seed=2)
        def draw():
            draw_bust(c, 'naruto', 960, 470, 1.7, outfit='akatsuki_open', t=t, expr='serious', etype='fox' if t > 0.7 else 'normal',
                      glow=ease(seg(t, 0.7, 1.2)), angry=0.6, band_scratch=0.0, fox_marks=True, wind=0.6, blink=0 if t > 0.5 else (1 if t < 0.45 else 0))
        lit(c, draw, [side_light('#ff2a1a', 0.35, False), under_light('#ff3a10', 0.3), side_light('#bcd0ff', 0.6 * fl + 0.12, True)],
            shadow=dark_top(0.55, 0, H * 0.45))
        rain(c, t, 200, 14, alpha=0.5, seed=3, width=2.2, length=80)
        particles(c, t, 40, '#ff6a20', 4, (0, 300, W, H), 60)
    flash(c, fl * 0.55, '#dfe8ff')
    vignette(c, 0.85)

def hook2(c, t, d):
    fl = lightning_flash_at(t, [0.6, 1.9])
    with Cam(c, 1.12 - 0.08 * ease(t / d), 0, -40 + 60 * ease(t / d), 0, 2 * fl, t):
        sky(c, [hexc('#07070e'), hexc('#1a1428'), hexc('#3a1c26')])
        clouds(c, t, (60, 50, 80), 0.7, 30, -100, 700, 8, 1.2)
        # giant fox eyes in the storm clouds
        draw_kurama(c, 960, 280, 0.9, t, eye_glow=0.6 + 0.4 * fl, grin=0.0, only_eyes=True)
        c.drawRect(skia.Rect(0, 0, W, H), P(hexc('#0a0610', 0.45)))
        if fl > 0.2:
            lightning(c, 400, -50, 600, 600, 31, width=5, alpha=fl)
        mountains(c, 900, hexc('#0d0a12'), 21, 90, 160)
        # cliff
        c.drawPath(smooth([(560, 1100), (700, 860), (900, 820), (1100, 830), (1300, 880), (1400, 1100)], True, 0.3), P(hexc('#07060a')))
        flame_aura(c, (960, 880), t, '#ff3a10', '#ff8a30', 1.0, 18, 700, 420, seed=3, a=0.35)
        def draw():
            for nm, x, s in (('pain', 620, 0.36), ('itachi', 1300, 0.36), ('konan', 450, 0.32)):
                draw_figure(c, nm, x, 960, s, t=t, wind=0.5, head_kw=dict(blink=0, etype='sharingan' if nm == 'itachi' else None))
            draw_figure(c, 'naruto', 960, 880, 0.5, t=t, wind=0.8, head_kw=dict(etype='fox', glow=1.0, expr='serious', band_scratch=0.0, blink=0, angry=0.6))
        lit(c, draw, [side_light('#ff3a1a', 0.3, False), side_light('#c0d0ff', 0.5 * fl + 0.1, True)], shadow=lin(0, 300, 0, 1000, [hexc('#000000', 0.2), hexc('#000000', 0.55)]))
        rain(c, t, 450, 16, alpha=0.4, seed=5)
    flash(c, fl * 0.5, '#dfe8ff')
    vignette(c, 0.8)

# =====================================================================  REJECTION
def village(c, t, d):
    p = t / d
    with Cam(c, 1.05, -60 * p, 0, 0, 0, t):
        konoha(c, t, -120 * p, 'dusk')
        c.drawRect(skia.Rect(-W, 900, 2 * W, 2 * H), P(hexc('#2a1c1c')))
        # villagers turning away
        r = rng_for(9)
        for i in range(9):
            x = 160 + i * 200 + r.uniform(-40, 40)
            if 760 < x < 1160:
                continue
            look = (i + int(t * 2)) % 3 == 0 or i % 2 == 0
            person(c, x, 1050, r.uniform(1.0, 1.25), hexc('#1a1016'), hexc('#ffd080', 0.9) if look else None)
        def kid():
            draw_figure(c, 'naruto', 960 + 30 * p, 1060, 0.42, t=t * 0.5, outfit='naruto_jacket', head_kw=dict(expr='sad', sad=1.0, look=(0, 6), blink=0))
        lit(c, kid, [side_light('#ff9a50', 0.35, False)], shadow=dark_top(0.2))
    c.drawRect(skia.Rect(0, 0, W, H), P(hexc('#401a3a', 0.15), blend='multiply'))
    vignette(c, 0.7)

def village2(c, t, d):
    # beat 1: doors slamming (0 - 2.3s), beat 2: close-up crack
    if t < 2.3:
        with Cam(c, 1.0 + 0.03 * t, 0, 0, 0, 6 * max(0, 1 - ((t * 2.4) % 1) * 6), t):
            c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#120c0e')))
            for i in range(4):
                x0 = 60 + i * 470
                slam = ease_in(seg(t, 0.2 + i * 0.5, 0.45 + i * 0.5))
                c.drawRect(skia.Rect(x0, 150, x0 + 400, 950), P(hexc('#2a1a14')))
                gap = 380 * (1 - slam)
                c.drawRect(skia.Rect(x0 + 10, 160, x0 + 10 + gap, 940), P(shader=lin(x0, 0, x0 + 400, 0, [hexc('#ffcf80'), hexc('#ff9a40')])))
                if gap > 2:
                    sil_x = x0 + gap * 0.5
                    person(c, sil_x, 940, 2.4, hexc('#1a0e0a'), hexc('#ff6030', 0.8))
                door = skia.Rect(x0 + 10 + gap, 160, x0 + 390, 940)
                c.drawRect(door, P(hexc('#5a3a28')))
                for k in range(5):
                    c.drawLine(x0 + 10 + gap, 200 + k * 160, x0 + 390, 200 + k * 160, P(hexc('#3a2418'), stroke=6))
                c.drawRect(door, P(hexc('#1a0e08'), stroke=6))
            fog(c, t, (60, 40, 40), 0.3, 900)
        vignette(c, 0.9)
        return
    tt = t - 2.3
    with Cam(c, 1.0 + 0.05 * tt, 0, 0, -2, 0, t):
        sky(c, [hexc('#0c0a14'), hexc('#1c1426')])
        rain(c, t, 260, 8, alpha=0.3)
        def draw():
            draw_bust(c, 'naruto', 960, 560, 1.7, t=t, expr='sad', sad=1.0, look=(0, 7), tears=ease(seg(tt, 0.2, 1.6)), blink=0 if tt < 1.6 else 1, tilt=-3)
        lit(c, draw, [side_light('#6a7aff', 0.3, True)], shadow=dark_top(0.6, 0, H * 0.5))
        # crack across the image
        k = ease_out(seg(tt, 1.4, 1.9))
        if k > 0:
            pts = jag_path(200, 100, 1700, 1000, 77, 0.12, 6)
            n = int(len(pts) * k)
            if n > 1:
                c.drawPath(poly(pts[:n], close=False), P(hexc('#ff2a2a', 0.8), stroke=12, blur=8, blend='add'))
                c.drawPath(poly(pts[:n], close=False), P(hexc('#ffffff'), stroke=3))
    flash(c, 0.35 * (1 - seg(tt, 1.4, 1.8)) if tt > 1.4 else 0, '#ff3030')
    vignette(c, 0.85)

def valley(c, t, d):
    with Cam(c, 1.0 + 0.04 * t, 0, 0, 0, 0, t):
        sky(c, [hexc('#060914'), hexc('#18244a'), hexc('#3a4a7a')])
        stars(c, 5, 180, 0.8, t)
        moon(c, 960, 360, 170, ga=0.6)
        c.drawPath(smooth([(-100, 1100), (-100, 600), (300, 520), (520, 640), (700, 760), (1220, 760), (1400, 640), (1620, 520), (2020, 600), (2020, 1100)], True, 0.3), P(hexc('#0a0c18')))
        def sas():
            draw_figure(c, 'sasuke', 960, 840 - 20 * t, 0.36 - 0.02 * t, t=t, back=True)
        lit(c, sas, [], shadow=lin(0, 300, 0, 900, [hexc('#05060e', 0.92), hexc('#05060e', 0.92)]))
        c.drawCircle(960, 360, 175, P(hexc('#cfe0ff', 0.25), stroke=6, blur=10, blend='add'))
        particles(c, t, 30, '#cfe0ff', 12, (0, 0, W, H), -40, (1, 2.5), 0.5)
    vignette(c, 0.8)

def kid_sitting(c, x, y, s, t, look=(0, 9)):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = smooth([(-150, 380), (-170, 120), (-110, -40), (110, -40), (170, 120), (150, 380)], True, 0.3)
    c.drawPath(body, P(OUT, stroke=8)); c.drawPath(body, P(hexc('#e07020')))
    knees = smooth([(-140, 120), (0, 60), (140, 120), (120, 300), (-120, 300)], True, 0.3)
    c.drawPath(knees, P(OUT, stroke=8)); c.drawPath(knees, P(hexc('#1d1d24')))
    c.translate(0, -150); c.scale(0.9, 0.9)
    draw_head(c, 'naruto', t=t, expr='sad', sad=1, look=look, blink=0 if (t % 3) > 0.2 else 1)
    c.restore()

def council(c, t, d):
    with Cam(c, 1.0 + 0.1 * ease(t / d), 0, -30 * t / d, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#0e0c12'), hexc('#1a141c')])))
        # high seats
        for i, x in enumerate((560, 960, 1360)):
            y = 330 if i == 1 else 380
            c.drawRect(skia.Rect(x - 170, y + 120, x + 170, H), P(hexc('#120e14')))
            c.drawRect(skia.Rect(x - 170, y + 120, x + 170, y + 140), P(hexc('#3a2e34')))
            c.drawPath(smooth([(x - 110, y + 125), (x - 90, y - 40), (x, y - 90), (x + 90, y - 40), (x + 110, y + 125)], True, 0.3), P(hexc('#060508')))
            c.drawCircle(x, y - 110, 55, P(hexc('#060508')))
            if i == 1:  # bandaged elder
                c.drawLine(x - 50, y - 130, x + 50, y - 90, P(hexc('#cfc8b8', 0.4), stroke=10))
                c.drawPath(poly([(x + 6, y - 118), (x + 30, y - 120), (x + 28, y - 112)]), P(hexc('#ff4030')))
            else:
                for sd in (-1, 1):
                    c.drawPath(poly([(x + sd * 18 - 10, y - 115), (x + sd * 18 + 10, y - 118), (x + sd * 18 + 8, y - 110)]), P(hexc('#ffb060', 0.9)))
        light_rays(c, 960, -100, t, '#ffe8c0', 8, 0.12, 1400, 0.25)
        c.drawOval(skia.Rect(760, 920, 1160, 1010), P(hexc('#ffe8c0', 0.25), blur=20))
        kid_sitting(c, 960, 860, 0.36, t)
        vignette(c, 0.9)

def cell(c, t, d):
    p = t / d
    with Cam(c, 1.05, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#15151d'), hexc('#0b0b10')])))
        for i in range(12):
            for j in range(8):
                c.drawRect(skia.Rect(i * 170 - 60 + (j % 2) * 85, j * 120, i * 170 + 100 + (j % 2) * 85, j * 120 + 112), P(hexc('#1d1d26'), stroke=3))
        # window light beam
        c.drawRect(skia.Rect(1300, 180, 1440, 300), P(hexc('#9ab0ff', 0.6)))
        for k in range(4):
            c.drawLine(1300 + k * 46, 180, 1300 + k * 46, 300, P(hexc('#0b0b10'), stroke=10))
        c.drawPath(poly([(1300, 180), (1440, 180), (1000, 1080), (600, 1080)]), P(hexc('#9ab0ff', 0.12), blur=25, blend='add'))
        # seal tags
        for x, y in ((300, 300), (520, 260), (1600, 420), (1720, 600)):
            c.save(); c.translate(x, y); c.rotate(-5 + (x % 7))
            c.drawRect(skia.Rect(-26, -70, 26, 70), P(hexc('#e8dcc0')))
            for k in range(5):
                c.drawLine(-12, -50 + k * 22, 12, -48 + k * 22 + (k % 2) * 6, P(hexc('#8a1a1a'), stroke=4))
            c.restore()
        def kid():
            kid_sitting(c, 820, 640, 0.85, t)
        lit(c, kid, [side_light('#8aa0ff', 0.35, False)], shadow=dark_top(0.5, 0, H * 0.6))
        # bars (foreground, parallax)
        off = -120 * p
        for i in range(-1, 12):
            x = i * 190 + off
            c.drawRect(skia.Rect(x, -50, x + 34, H + 50), P(shader=lin(x, 0, x + 34, 0, [hexc('#1a1a22'), hexc('#5a5a6a'), hexc('#121218')])))
        c.drawRect(skia.Rect(-W, 80, 2 * W, 120), P(hexc('#22222a')))
        c.drawRect(skia.Rect(-W, 960, 2 * W, 1000), P(hexc('#22222a')))
    vignette(c, 0.9)

def cell2(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 2 * seg(t, 0.8, 1.2), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#050306')))
        a = ease(seg(t, 0.2, 0.9))
        c.save(); c.translate(0, 0)
        c.saveLayer(None, P(alpha=a))
        draw_kurama(c, 960, 250, 1.15, t, eye_glow=1.0, grin=ease(seg(t, 0.8, 1.4)), only_eyes=True)
        c.restore(); c.restore()
        def kid():
            draw_bust(c, 'naruto', 960, 930, 1.0, t=t, expr='serious', look=(0, -3), etype='fox' if t > 1.2 else 'normal', blink=0, angry=0.3 * seg(t, 1.0, 1.6))
        lit(c, kid, [under_light('#ff2a10', 0.25 + 0.3 * a, H, H * 0.4)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.7), hexc('#000000', 0.3)]))
        particles(c, t, 50, '#ff3010', 6, (0, 0, W, H), 50, (1, 3), 0.6 * a)
    vignette(c, 0.9)

# =====================================================================  PAIN
def storm(c, t, d):
    fl = lightning_flash_at(t, [0.9, 2.6, 3.4])
    with Cam(c, 1.0 + 0.07 * t / d, 0, 20 * t / d, 0, 3 * fl, t):
        sky(c, [hexc('#04050a'), hexc('#10142a'), hexc('#20243a')])
        clouds(c, t, (60, 66, 100), 0.8, 50, -200, 700, 13, 1.2)
        if fl > 0.15:
            lightning(c, 700 + (t > 2) * 600, -50, 900 + (t > 2) * 400, 700, int(t * 3) + 40, width=6, alpha=fl)
        # prison wall
        c.drawRect(skia.Rect(-W, 700, 2 * W, 2 * H), P(hexc('#0e1018')))
        for i in range(20):
            c.drawRect(skia.Rect(i * 120 - 100, 680, i * 120 - 30, 720), P(hexc('#0e1018')))
        c.drawRect(skia.Rect(-W, 700, 2 * W, 712), P(hexc('#2a2e40')))
        for i in range(5):
            x = 200 + i * 380
            c.drawRect(skia.Rect(x, 820, x + 80, 900), P(hexc('#e8c070', 0.5)))
        a = ease(seg(t, 0.85, 1.0))
        def pain():
            draw_figure(c, 'pain', 960, 700, 0.62, t=t, wind=0.6, head_kw=dict(blink=0, glow=1.0, expr='serious'))
        c.saveLayer(None, P(alpha=0.2 + 0.8 * a))
        lit(c, pain, [side_light('#c8d0ff', 0.5 * fl, True)], shadow=lin(0, 0, 0, H, [hexc('#000008', 0.55 - 0.4 * fl), hexc('#000008', 0.55 - 0.4 * fl)]))
        c.restore()
        for sd in (-1, 1):
            c.drawCircle(960 + sd * 0.62 * 0.95 * 48, 700 - 0.62 * (700 + 150 * 0.95) + 0, 0, P(hexc('#b0a0ff')))
        rain(c, t, 600, 14, alpha=0.4, seed=8)
        splashes(c, t, 700, 30)
    flash(c, fl * 0.6, '#e0e8ff')
    vignette(c, 0.85)

def pain_eyes(c, t, d):
    with Cam(c, 1.25 - 0.2 * ease_out(t / d), 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0a10')))
        def draw():
            c.save(); c.translate(960, 560); c.scale(5.2, 5.2)
            draw_head(c, 'pain', t=t, expr='serious', blink=0, glow=1.0, angry=0.3)
            c.restore()
        lit(c, draw, [side_light('#8a90ff', 0.25, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.4), hexc('#000000', 0.0), hexc('#000000', 0.6)], [0, 0.5, 1]))
        shockwave(c, 960 - 250, 560, 200 + 1600 * t, 1 - t / d, '#b0a0ff', 18)
        shockwave(c, 960 + 250, 560, 200 + 1600 * t, 1 - t / d, '#b0a0ff', 18)
    flash(c, 0.7 * (1 - seg(t, 0, 0.25)), '#ffffff')
    vignette(c, 0.8)

def pain_talk(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 30 - 30 * t / d, 0, 0, 0, t):
        sky(c, [hexc('#141a28'), hexc('#2a3448'), hexc('#3a4258')])
        clouds(c, t, (90, 100, 130), 0.5, 30)
        c.drawRect(skia.Rect(-W, 600, 2 * W, 2 * H), P(hexc('#151a26', 0.6), blur=60))
        def draw():
            draw_bust(c, 'pain', 900, 560, 1.6, t=t, expr='serious', blink=None, glow=0.4, look=(2, 0), collar_up=False)
        lit(c, draw, [side_light('#a8b8ff', 0.35, False)], shadow=lin(0, 0, W, 0, [hexc('#000010', 0.45), hexc('#000010', 0.0)]))
        rain(c, t, 350, 10, alpha=0.35, seed=13)
    vignette(c, 0.8)

def pain_talk2(c, t, d):
    with Cam(c, 1.08 + 0.05 * t / d, 0, 0, 2, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0b0b12')))
        c.drawPath(poly([(1100, -100), (1400, -100), (1300, 1200), (700, 1200)]), P(hexc('#8a9aff', 0.2), blur=40, blend='add'))
        def draw():
            draw_bust(c, 'naruto', 1000, 560, 1.75, t=t, expr='neutral', look=(-6, -6), blink=0, sad=0.5 * (1 - seg(t, 1.5, 2.5)), tears=0.3)
        lit(c, draw, [side_light('#9aaaff', 0.35, False)], shadow=lin(0, 0, W, 0, [hexc('#000008', 0.7), hexc('#000008', 0.1)]))
        # bars shadows
        for i in range(8):
            x = i * 260 - 40
            c.drawRect(skia.Rect(x, -50, x + 60, H + 50), P(hexc('#000000', 0.45), blur=20))
        # reflection of rinnegan in his eyes (ripple)
        shockwave(c, 1000, 560, 100 + t * 300, 0.25 * (1 - t / d), '#b0a0ff', 10)
    vignette(c, 0.85)

def hand(c, t, d):
    p = t / d
    with Cam(c, 1.0 + 0.08 * ease(p), 0, 0, 0, 5 * (1 - seg(t, 0.5, 1.2)) * seg(t, 0.3, 0.5), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#10121c'), hexc('#191b26')])))
        # warm light floods in
        warm = ease(seg(t, 0.6, 2.2))
        c.drawCircle(560, 420, 900, P(shader=rad(560, 420, 900, [hexc('#ffd8a0', 0.45 * warm), hexc('#ffd8a0', 0)])))
        # bars bending outward (Shinra Tensei)
        bend = ease_out(seg(t, 0.35, 0.8))
        for i in range(10):
            x = 300 + i * 150
            dx = (x - 960) / 600
            pth = skia.Path(); pth.moveTo(x, -50); pth.quadTo(x + dx * 260 * bend, 540, x, 1130)
            c.drawPath(pth, P(hexc('#3a3a46'), stroke=26))
            c.drawPath(pth, P(hexc('#6a6a7a'), stroke=6))
        shockwave(c, 960, 540, 100 + 1800 * seg(t, 0.35, 1.0), 1 - seg(t, 0.35, 1.0), '#c0b8ff', 26)
        def figs():
            draw_figure(c, 'pain', 560, 1060, 0.62, t=t, arm=ease(seg(t, 0.8, 2.0)), head_kw=dict(blink=0, glow=0.6, look=(6, 4)))
            draw_figure(c, 'naruto', 1420, 1060, 0.55, t=t, outfit='naruto_jacket', facing=-1, arm=ease(seg(t, 2.2, 3.6)) * 0.8,
                        head_kw=dict(blink=0, look=(-6, -2), sad=0.3, expr='neutral'))
        lit(c, figs, [side_light('#ffd8a0', 0.35 * warm, True)], shadow=lin(0, 0, 0, H, [hexc('#000008', 0.35), hexc('#000008', 0.35)]))
        particles(c, t, 50, '#ffe0b0', 3, (0, 0, W, H), 30, (1, 2.5), 0.5 * warm)
    vignette(c, 0.8)

def headband(c, t, d):
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, -4 + 2 * t / d, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#262a33'), hexc('#14161c')])))
        img = noise_image('stone', 512, 6, 31, (90, 95, 110), 1.6, -0.1)
        draw_noise_layer(c, img, -W, -H, 900, 900, 0.5)
        sc = 7.0 * (1 + 0.02 * t)
        prog = ease(seg(t, 0.4, 2.3))
        c.save(); c.translate(960, 560 + 92 * sc); c.scale(sc, sc)
        band = skia.Path(); band.addRect(skia.Rect(-200, -112, 200, -72))
        c.drawPath(band, P(hexc('#1b2238')))
        _plate_wrap(c, prog)
        c.restore()
        # kunai
        kx = 960 - 46 * sc + 92 * sc * prog
        ky = 560 - 4 * sc + 8 * sc * prog
        c.save(); c.translate(kx, ky); c.rotate(-35)
        c.drawPath(poly([(0, 0), (40, -230), (0, -300), (-40, -230)]), P(shader=lin(-40, 0, 40, 0, [hexc('#5a6070'), hexc('#e0e6f0'), hexc('#5a6070')])))
        c.drawRect(skia.Rect(-12, -500, 12, -300), P(hexc('#1a1a20')))
        for k in range(6):
            c.drawLine(-12, -480 + k * 32, 12, -470 + k * 32, P(hexc('#3a3a46'), stroke=5))
        c.drawCircle(0, -540, 40, P(hexc('#1a1a20'), stroke=12))
        c.restore()
        if 0.4 < t < 2.3:
            r = rng_for(int(t * 30))
            for i in range(16):
                a = r.uniform(-2.8, -0.3); L = r.uniform(30, 160)
                c.drawLine(kx, ky, kx + math.cos(a) * L, ky + math.sin(a) * L, P(hexc('#ffd080', 0.9), stroke=3, blend='add'))
            glow_orb(c, kx, ky, 30, '#ffb040', 0.8)
        rain(c, t, 200, 6, alpha=0.3, seed=21)
    vignette(c, 0.85)

def _plate_wrap(c, prog):
    _plate(c, 'leaf', 1 - prog, 0)

def cloak(c, t, d):
    p = t / d
    with Cam(c, 1.15 - 0.15 * ease_out(p), 0, 0, 6 * (1 - ease_out(p)), 0, t):
        sky(c, [hexc('#16121e'), hexc('#3a1a2a'), hexc('#6a2a30')])
        clouds(c, t, (130, 60, 70), 0.5, 60)
        light_rays(c, 960, -200, t, '#ff7060', 10, 0.12, 1600, 0.8)
        def draw():
            draw_bust(c, 'naruto', 960, 560, 1.55, outfit='akatsuki_open', t=t, expr='serious', band_scratch=0.0, wind=0.8,
                      blink=0, look=(0, -2), angry=0.3)
        lit(c, draw, [side_light('#ff5a40', 0.3, True), side_light('#6a8aff', 0.2, False)], shadow=dark_top(0.35, 0, H * 0.4))
        # cloak sweeping in front (wipe)
        k = 1 - ease_out(seg(t, 0, 0.6))
        if k > 0:
            c.save(); c.translate(-W * 1.1 * (1 - k) + 0, 0)
            sw = smooth([(-200, -100), (W + 200, -100), (W + 400, H + 100), (-200, H + 100)], True, 0.2)
            c.drawPath(sw, P(hexc('#141218')))
            draw_red_cloud(c, 700, 500, 220)
            draw_red_cloud(c, 1400, 250, 160)
            c.restore()
        particles(c, t, 40, '#ff5040', 5, (0, 0, W, H), 40, (1.5, 3), 0.6)
    vignette(c, 0.8)

# =====================================================================  TRAINING
def rain_village(c, t, d):
    fl = lightning_flash_at(t, [1.2])
    with Cam(c, 1.0 + 0.04 * t, -60 * t / d, 0, 0, 0, t):
        amegakure(c, t, -100 * t / d, fl)
        def draw():
            draw_figure(c, 'naruto', 1180, 395, 0.17, t=t, wind=0.6, head_kw=dict(blink=0, band_scratch=0.0))
        c.drawRect(skia.Rect(1100, 395, 1260, 1080), P(hexc('#121419')))
        lit(c, draw, [], shadow=lin(0, 0, 0, H, [hexc('#0a0c10', 0.4), hexc('#0a0c10', 0.4)]))
        rain(c, t, 700, 6, alpha=0.35, seed=4)
    flash(c, fl * 0.4, '#e8f0ff')
    vignette(c, 0.8)

def rain2(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 2 * seg(t, 0.8, 1.0) * (1 - seg(t, 1.0, 1.5)), t):
        sky(c, [hexc('#1a1f2a'), hexc('#323a4a'), hexc('#4a5262')])
        clouds(c, t, (80, 88, 104), 0.7, 25)
        c.drawRect(skia.Rect(-W, 860, 2 * W, 2 * H), P(shader=lin(0, 860, 0, H, [hexc('#262c38'), hexc('#12151c')])))
        # puddle reflections
        c.drawOval(skia.Rect(560, 870, 1360, 1000), P(hexc('#8aa0c8', 0.15), blur=10))
        pulse = seg(t, 0.8, 2.0)
        shockwave(c, 960, 920, 100 + 900 * pulse, 1 - pulse, '#80c8ff', 20, 0.18)
        def draw():
            draw_figure(c, 'naruto', 960, 920, 0.6, t=t, wind=0.6, head_kw=dict(blink=0, band_scratch=0.0, expr='serious', look=(0, -2)))
        lit(c, draw, [side_light('#a0c0ff', 0.25, True)], shadow=dark_top(0.25))
        flame_aura(c, (960, 920), t, '#60b0ff', '#e0f4ff', 1.0, 18, 650, 320, seed=7, a=0.35 + 0.4 * pulse)
        # rain deflects: draw rain outside dome only
        c.save()
        dome = skia.Path(); dome.addCircle(960, 600, 420 * ease(seg(t, 0.6, 1.0)))
        c.clipPath(dome, skia.ClipOp.kDifference, True)
        rain(c, t, 700, 8, alpha=0.4, seed=6)
        c.restore()
        c.drawCircle(960, 600, 420 * ease(seg(t, 0.6, 1.0)), P(hexc('#a0d0ff', 0.25), stroke=8, blur=6, blend='add'))
    vignette(c, 0.8)

def konan(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#202838'), hexc('#3a4660'), hexc('#5a6684')])
        clouds(c, t, (110, 120, 150), 0.5, 20)
        paper_bits(c, t, 25, 3, swirl=(960, 500, 900), size=26, alpha=0.6)
        def draw():
            draw_bust(c, 'konan', 960, 560, 1.5, t=t, expr='neutral', look=(-3, 0))
        lit(c, draw, [side_light('#e0d8ff', 0.25, True)], shadow=dark_top(0.25))
        paper_bits(c, t, 30, 5, swirl=(960, 700, 700), size=40)
        rain(c, t, 200, 8, alpha=0.2)
    vignette(c, 0.75)

def itachi(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#1a0004'), hexc('#5a0a10'), hexc('#a01a1a')])
        moon(c, 1350, 330, 210, col='#ff3a2a', glow='#ff2010', ga=0.6)
        crows(c, t, 16, 4, (0, 0, W, H * 0.7), 46)
        def draw():
            draw_bust(c, 'itachi', 820, 560, 1.55, t=t, expr='neutral', etype='mangekyo' if t > 1.2 else 'sharingan', glow=0.7, blink=0)
        lit(c, draw, [side_light('#ff3020', 0.35, False)], shadow=lin(0, 0, W, 0, [hexc('#000000', 0.45), hexc('#000000', 0.1)]))
        crows(c, t + 3, 6, 9, (0, H * 0.5, W, H), 80)
    flash(c, 0.4 * (1 - seg(t, 1.2, 1.4)) if t > 1.2 else 0, '#ff2020')
    vignette(c, 0.85)

def kurama_seal(c, t, d):
    with Cam(c, 1.0 + 0.15 * ease(t / d), 0, -40 * t / d, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#0a0604'), hexc('#20140a')])))
        # water floor
        c.drawRect(skia.Rect(-W, 760, 2 * W, 2 * H), P(shader=lin(0, 760, 0, H, [hexc('#2a1a10'), hexc('#120a06')])))
        for k in range(6):
            yy = 780 + k * 50
            c.drawLine(-100, yy + math.sin(t + k) * 4, W + 100, yy + math.cos(t + k) * 4, P(hexc('#ffb060', 0.06), stroke=3))
        # kurama behind gate
        a = ease(seg(t, 0.2, 1.5))
        c.saveLayer(None, P(alpha=a))
        draw_kurama(c, 960, 430, 0.95, t, eye_glow=1.0, grin=0.6)
        c.restore()
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#000000', 0.35)))
        # gate bars
        for i in range(-1, 14):
            x = 80 + i * 140
            c.drawRect(skia.Rect(x, -100, x + 46, 780), P(shader=lin(x, 0, x + 46, 0, [hexc('#2a1c10'), hexc('#7a5a3a'), hexc('#2a1c10')])))
        c.drawRect(skia.Rect(-W, -40, 2 * W, 40), P(hexc('#3a2818')))
        # seal tag
        c.save(); c.translate(960 + 23, 400 + 6 * math.sin(t * 2))
        c.drawRect(skia.Rect(-60, -150, 60, 150), P(hexc('#f0e6c8')))
        c.drawRect(skia.Rect(-60, -150, 60, 150), P(hexc('#8a7a5a'), stroke=3))
        for k in range(7):
            c.drawLine(-30, -120 + k * 38, 30, -110 + k * 38, P(hexc('#2a1a12'), stroke=7))
        c.restore()
        def nar():
            draw_figure(c, 'naruto', 960, 1000, 0.3, t=t, back=True, head_kw=dict(band_scratch=0.0))
        lit(c, nar, [side_light('#ff8a30', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.3), hexc('#000000', 0.3)]))
        particles(c, t, 40, '#ff8a30', 8, (0, 0, W, H), 40, (1, 3), 0.5)
    vignette(c, 0.85)

def kurama2(c, t, d):
    hit = seg(t, 0.35, 0.6)
    with Cam(c, 1.0 + 0.05 * t, 0, 0, 0, 10 * (1 - seg(t, 0.55, 1.2)) * (t > 0.5), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, W, 0, [hexc('#2a1208'), hexc('#5a2a10')])))
        speed_lines(c, 960, 540, t, '#ffcf80', 70, 0.35)
        close = ease_out(seg(t, 0, 0.5))
        # giant paw from right
        px = 1900 - 820 * close
        c.save(); c.translate(px, 560)
        paw = smooth([(0, -260), (500, -300), (700, 0), (500, 300), (0, 260), (-60, 120), (-90, 0), (-60, -120)], True, 0.4)
        c.drawPath(paw, P(OUT, stroke=12))
        c.drawPath(paw, P(shader=rad(200, 0, 500, [hexc('#ffb050'), hexc('#f0661a'), hexc('#a8320a')])))
        for k in range(4):
            c.drawPath(poly([(-50, -150 + k * 100), (-110, -130 + k * 100), (-60, -100 + k * 100)]), P(hexc('#1a0402')))
        c.restore()
        # naruto fist from left
        fx = 20 + 760 * close
        c.save(); c.translate(fx, 560)
        c.drawPath(poly([(-900, -90), (-80, -80), (-80, 80), (-900, 110)]), P(hexc('#18171e')))
        draw_red_cloud(c, -400, 0, 60)
        fist = smooth([(-90, -95), (40, -110), (110, -70), (120, 60), (40, 110), (-90, 95)], True, 0.4)
        c.drawPath(fist, P(OUT, stroke=10)); c.drawPath(fist, P(SKIN['tan'][0]))
        for k in range(3):
            c.drawLine(60, -55 + k * 45, 115, -50 + k * 45, P(SKIN['tan'][1], stroke=5))
        c.restore()
        if hit > 0:
            glow_orb(c, 980, 560, 120 + 300 * hit, '#ffc040', 1 - seg(t, 0.6, 1.5) * 0.7)
            shockwave(c, 980, 560, 100 + 1400 * seg(t, 0.4, 1.4), 1 - seg(t, 0.4, 1.4), '#ffe0a0', 30)
    flash(c, 0.9 * (1 - seg(t, 0.45, 0.8)) if t > 0.45 else 0, '#fff0c0')
    vignette(c, 0.7)

def power(c, t, d):
    with Cam(c, 1.1 + 0.1 * t / d, 0, 0, 0, 5, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 600, 1200, [hexc('#ff9a20'), hexc('#7a2a08'), hexc('#1a0602')])))
        speed_lines(c, 960, 500, t, '#fff0c0', 80, 0.35)
        flame_aura(c, (960, 1200), t, '#ff8a10', '#ffe070', 2.2, 24, 900, 900, seed=2, a=0.9)
        def draw():
            draw_bust(c, 'naruto', 960, 560, 1.5, outfit='akatsuki_open', t=t, expr='serious', etype='sage_fox', glow=1.0, fox_marks=True,
                      band_scratch=0.0, wind=1.0, blink=0, angry=0.5)
        lit(c, draw, [under_light('#ffb030', 0.45), side_light('#ff7010', 0.3, True)])
        flame_aura(c, (960, 1250), t + 1, '#ffb020', '#fff0a0', 2.0, 20, 500, 1100, seed=5, a=0.45)
        particles(c, t, 70, '#ffd060', 5, (0, 0, W, H), 160, (2, 4))
    vignette(c, 0.7)

def power2(c, t, d):
    grow = ease(seg(t, 0.2, 3.5))
    with Cam(c, 1.0 + 0.12 * grow, 0, 0, 0, 2 + 8 * grow, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#0e0608'), hexc('#2a0a10')])))
        # ground cracks
        c.drawRect(skia.Rect(-W, 820, 2 * W, 2 * H), P(hexc('#1a0e0e')))
        for k in range(9):
            pts = jag_path(1180, 860, 1180 + math.cos(k * 0.7 + 3.4) * 900, 860 + abs(math.sin(k * 0.9)) * 260, 50 + k, 0.2, 4)
            n = max(2, int(len(pts) * grow))
            c.drawPath(poly(pts[:n], close=False), P(hexc('#ff2a3a', 0.8), stroke=5, blur=3, blend='add'))
        def draw():
            draw_figure(c, 'naruto', 700, 1000, 0.75, t=t, wind=0.8 + grow, arm=1.0,
                        head_kw=dict(blink=0, etype='sage_fox', glow=1, fox_marks=True, band_scratch=0.0, expr='shout' if t > 3.3 else 'serious', angry=0.6))
        lit(c, draw, [side_light('#ff2040', 0.45, False), under_light('#ff3050', 0.2)])
        ox, oy = 700 + 0.75 * 430, 1000 - 0.75 * (700 - 200 + 60)
        rasengan(c, ox, oy - 20, 70 + 230 * grow, t, outer='#ff2a40', inner='#ffb0c0', dark='#2a0010')
        particles(c, t, 60, '#ff3a50', 6, (ox - 600, oy - 500, ox + 600, oy + 500), -120, (2, 4), 0.8)
        for k in range(5):
            if int(t * 15 + k) % 3 == 0:
                lightning(c, ox, oy, ox + math.cos(k * 1.3 + t * 9) * 500 * grow, oy + math.sin(k * 1.3 + t * 9) * 400 * grow, int(t * 30) + k,
                          col='#ff2040', core='#ffd0d8', width=3, branches=1)
    vignette(c, 0.8)

def pain_nod(c, t, d):
    with Cam(c, 1.02 + 0.05 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#1c2030'), hexc('#2e3446'), hexc('#3e4456')])
        # naruto aura in background
        flame_aura(c, (1450, 1100), t, '#ff8a10', '#ffe070', 1.4, 20, 700, 600, seed=9, a=0.6)
        c.saveLayer(None, P(alpha=0.9))
        draw_figure(c, 'naruto', 1450, 1100, 0.5, t=t, wind=0.8, head_kw=dict(etype='sage_fox', glow=1, blink=0, band_scratch=0.0))
        c.restore()
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#101420', 0.35)))
        nod = math.sin(seg(t, 1.2, 2.2) * math.pi) * 4
        def draw():
            draw_bust(c, 'pain', 680, 560 + nod * 4, 1.5, t=t, expr='neutral', glow=0.5, look=(8, 0), tilt=nod)
        lit(c, draw, [side_light('#ff9a40', 0.3, False)], shadow=lin(0, 0, W, 0, [hexc('#000010', 0.4), hexc('#000010', 0.0)]))
        rain(c, t, 250, 8, alpha=0.25)
    vignette(c, 0.8)

# =====================================================================  REACTIONS
def kakashi(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        konoha(c, t, 0, 'night')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0c18', 0.35)))
        # window frame
        c.drawRect(skia.Rect(0, 0, W, H), P(hexc('#0c0a0c'), stroke=120))
        c.drawRect(skia.Rect(940, 0, 980, H), P(hexc('#0c0a0c')))
        def draw():
            draw_bust(c, 'kakashi', 760, 520, 1.45, t=t, look=(4, 10), blink=0, sad=0.6)
        lit(c, draw, [side_light('#ffcf8a', 0.3, False)], shadow=lin(0, 0, W, 0, [hexc('#000010', 0.5), hexc('#000010', 0.0)]))
        # bingo book
        c.save(); c.translate(1180, 860); c.rotate(-8)
        c.drawRect(skia.Rect(-330, -230, 330, 230), P(hexc('#2a1a14')))
        c.drawRect(skia.Rect(-315, -215, -5, 215), P(hexc('#efe6d0')))
        c.drawRect(skia.Rect(5, -215, 315, 215), P(hexc('#f4ecd8')))
        c.save(); c.translate(-160, -40); c.scale(0.5, 0.5)
        c.saveLayer(None, None)
        draw_head(c, 'naruto', t=0, expr='serious', blink=0, band_scratch=0.0)
        c.drawRect(skia.Rect(-400, -400, 400, 400), P(hexc('#704a20', 0.35), blend='srcatop'))
        c.restore()
        c.restore()
        for k in range(8):
            c.drawLine(40, -170 + k * 42, 280 - (k % 3) * 40, -170 + k * 42, P(hexc('#5a4a3a', 0.6), stroke=6))
        draw_red_cloud(c, 160, 150, 50)
        c.drawLine(-300, -200, -20, 200, P(hexc('#b01010', 0.0), stroke=8))
        c.restore()
        c.drawCircle(1200, 800, 500, P(shader=rad(1200, 800, 600, [hexc('#ffcf8a', 0.18), hexc('#ffcf8a', 0)]), blend='add'))
    vignette(c, 0.8)

def kakashi2(c, t, d):
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#2a1a30'), hexc('#7a3a40'), hexc('#e08050')])
        c.drawCircle(1500, 900, 300, P(shader=rad(1500, 900, 600, [hexc('#ffd090', 0.7), hexc('#ffd090', 0)])))
        # memorial stone
        stone = smooth([(1300, 1100), (1340, 600), (1500, 520), (1640, 620), (1700, 1100)], True, 0.3)
        c.drawPath(stone, P(shader=lin(1300, 0, 1700, 0, [hexc('#6a5a66'), hexc('#3a3040')])))
        for k in range(9):
            c.drawLine(1400, 660 + k * 36, 1600 - (k % 3) * 30, 660 + k * 36, P(hexc('#2a2028', 0.7), stroke=5))
        c.drawRect(skia.Rect(-W, 960, 2 * W, 2 * H), P(hexc('#1a1420')))
        def draw():
            draw_bust(c, 'kakashi', 800, 560, 1.75, t=t, look=(0, 9), blink=None, sad=1.0)
        lit(c, draw, [side_light('#ffb070', 0.35, False)], shadow=lin(0, 0, W, 0, [hexc('#100010', 0.5), hexc('#100010', 0.0)]))
        particles(c, t, 25, '#ffe0c0', 14, (0, 0, W, H), -30, (1, 3), 0.4, None)
    vignette(c, 0.85)

def sasuke(c, t, d):
    fl = lightning_flash_at(t, [1.6])
    with Cam(c, 1.0 + 0.07 * t / d, 0, 0, 0, 2 * fl, t):
        sky(c, [hexc('#08080e'), hexc('#1a1a2a'), hexc('#2a2638')])
        clouds(c, t, (70, 60, 90), 0.6, 45)
        if fl > 0.2:
            lightning(c, 300, -50, 500, 800, 61, col='#b0a0ff', width=5, alpha=fl)
        # ghost of Itachi's cloak behind
        c.saveLayer(None, P(alpha=0.18))
        draw_figure(c, 'itachi', 1500, 1200, 0.9, t=t, head_kw=dict(blink=0))
        c.restore()
        def draw():
            draw_bust(c, 'sasuke', 820, 560, 1.6, t=t, expr='serious', angry=ease(seg(t, 1.2, 2.2)), wind=0.6, look=(4, 0), blink=0,
                      etype='sharingan' if t > 2.6 else None, glow=seg(t, 2.6, 3.0))
        lit(c, draw, [side_light('#a0a0ff', 0.25 + 0.5 * fl, True)], shadow=lin(0, 0, W, 0, [hexc('#000010', 0.2), hexc('#000010', 0.5)]))
    flash(c, fl * 0.4, '#e0e0ff')
    vignette(c, 0.85)

def sasuke2(c, t, d):
    with Cam(c, 1.3 - 0.25 * ease_out(t / d), 0, 0, 0, 4, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#140004')))
        def draw():
            c.save(); c.translate(1160, 600); c.scale(7, 7)
            draw_head(c, 'sasuke', t=t, expr='serious', etype='mangekyo' if t > 0.5 else 'sharingan', glow=1.0, blink=0, angry=1.0)
            c.restore()
        lit(c, draw, [side_light('#ff2020', 0.3, False)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.5), hexc('#000000', 0.0), hexc('#000000', 0.5)], [0, 0.5, 1]))
        speed_lines(c, 820, 600, t, '#ff3030', 50, 0.3)
    flash(c, 0.7 * (1 - seg(t, 0.5, 0.75)) if t > 0.5 else 0, '#ff1010')
    vignette(c, 0.8)

# =====================================================================  TWIST
def twist(c, t, d):
    with Cam(c, 1.0 + 0.04 * t, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0a10')))
        light_rays(c, 960, 1300, t, '#6ab0ff', 12, 0.15, 1800, 1.4, -90)
        def draw():
            draw_bust(c, 'naruto', 960, 580, 1.6, outfit='akatsuki_open', t=t, expr='smirk', band_scratch=0.0, look=(0, 0), blink=0, glow=0.4)
        lit(c, draw, [side_light('#6ab0ff', 0.3, False), side_light('#ff3040', 0.2, True)], shadow=dark_top(0.4))
    # glitch slices at start
    if t < 0.35:
        r = rng_for(int(t * 60))
        for i in range(10):
            y = r.uniform(0, H); h = r.uniform(10, 60)
            c.drawRect(skia.Rect(0, y, W, y + h), P(hexc('#ff2040' if i % 2 else '#40c0ff', 0.4), blend='add'))
    vignette(c, 0.85)

def twist2(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#08060c'), hexc('#1e1020'), hexc('#3a1a24')])
        c.drawCircle(960, 600, 700, P(shader=rad(960, 600, 700, [hexc('#ff3a3a', 0.25), hexc('#ff3a3a', 0)])))
        c.drawRect(skia.Rect(-W, 940, 2 * W, 2 * H), P(hexc('#0a0608')))
        def draw():
            for nm, x, s in (('konan', 330, 0.5), ('pain', 640, 0.56), ('itachi', 1280, 0.56), ('obito', 1590, 0.5)):
                draw_figure(c, nm, x, 980, s, t=t, head_kw=dict(blink=0, mask_mode='tobi_mask' if nm == 'obito' else None))
        lit(c, draw, [], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.7), hexc('#000000', 0.7)]))
        # eye glows of the silhouettes
        def nar():
            draw_figure(c, 'naruto', 960, 1000, 0.62, t=t, wind=0.4, head_kw=dict(blink=0, band_scratch=0.0, expr='smirk', glow=1.0, look=(4 * seg(t, 1, 1.6), 0)))
        lit(c, nar, [side_light('#60b0ff', 0.35, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.25), hexc('#000000', 0.25)]))
        glow_orb(c, 960 - 0.62 * 0.95 * 48 + 2, 1000 - 0.62 * (700 + 150) + 0.62 * 0.95 * 2, 10, '#60b0ff', 0.6)
    vignette(c, 0.85)

def tobi(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 300, 1300, [hexc('#3a0a12'), hexc('#0a0206')])))
        # spiral vortex behind (Kamui)
        c.save(); c.translate(960, 380); c.rotate(t * 40)
        for k in range(10):
            p = skia.Path(); p.addArc(skia.Rect(-120 - k * 70, -120 - k * 70, 120 + k * 70, 120 + k * 70), k * 30, 220)
            c.drawPath(p, P(hexc('#ff6a2a', 0.12), stroke=20))
        c.restore()
        def draw():
            draw_bust(c, 'obito', 960, 400, 1.15, t=t, mask_mode='tobi_mask')
        lit(c, draw, [under_light('#ff3a20', 0.25)], shadow=dark_top(0.2))
        # puppet strings to the Akatsuki below
        hands = [(700, 700), (1220, 700)]
        targets = [(300, 1000), (620, 1040), (1300, 1040), (1620, 1000)]
        for i, (tx, ty) in enumerate(targets):
            hx, hy = hands[i // 2]
            p = skia.Path(); p.moveTo(hx, hy); p.quadTo((hx + tx) / 2, hy + 60, tx, ty)
            c.drawPath(p, P(hexc('#ff3030', 0.5), stroke=6, blur=5, blend='add'))
            c.drawPath(p, P(hexc('#ffc0c0', 0.8), stroke=1.5))
        for i, (tx, ty) in enumerate(targets):
            c.save(); c.translate(tx, ty + 40); c.scale(0.28, 0.28)
            c.drawPath(smooth([(-200, 0), (-160, -600), (0, -700), (160, -600), (200, 0)], True, 0.3), P(hexc('#08060a')))
            c.drawCircle(0, -800, 120, P(hexc('#08060a')))
            c.restore()
        # strings cut by blue slash
        cut = seg(t, 2.2, 2.6)
        if cut > 0:
            c.drawLine(100, 880, 100 + 1800 * cut, 820, P(hexc('#6ac0ff', 0.9), stroke=14, blur=8, blend='add'))
            c.drawLine(100, 880, 100 + 1800 * cut, 820, P(hexc('#ffffff'), stroke=4))
    flash(c, 0.5 * (1 - seg(t, 2.6, 3.0)) if t > 2.6 else 0, '#a0d8ff')
    vignette(c, 0.85)

# =====================================================================  WAR
def war(c, t, d):
    with Cam(c, 1.05, -80 * t / d, 0, 0, 3 * (seg(t, 0.5, 0.6) - seg(t, 0.6, 1.0)), t):
        battlefield(c, t, -100 * t / d, 'war')
        for k, (x, tt) in enumerate(((400, 0.4), (1300, 1.0), (900, 1.6))):
            e = seg(t, tt, tt + 1.4)
            if e > 0:
                glow_orb(c, x, 640, 60 + 260 * ease_out(e), '#ffb040', 1 - e)
                smoke_column(c, t, x, 640, 400 * e, 160, (60, 40, 40), 0.7, k * 5)
        army(c, t, 760, 120, 0.9, '#140c0c', 5, -40 * t / d, 1.0, (-200, 900))
        army(c, t, 760, 120, 0.9, '#e8e8e4', 6, 40 * t / d, 1.0, (1000, 2100), white=True)
        army(c, t, 900, 60, 1.6, '#0a0606', 7, -60 * t / d, 1.0, (-200, 800))
        army(c, t, 900, 60, 1.6, '#e8e8e4', 8, 60 * t / d, 1.0, (1100, 2100), white=True)
        particles(c, t, 70, '#ffa040', 11, (0, 0, W, H), 90)
    vignette(c, 0.75)

def war2(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 40 * t / d, 0, 0, t):
        battlefield(c, t, 0, 'war', 700)
        # giant fox chakra silhouette rising behind cliff
        a = ease(seg(t, 0.2, 1.8))
        c.saveLayer(None, P(alpha=0.65 * a))
        draw_kurama(c, 960, 300, 0.85, t, eye_glow=1, grin=0.3)
        c.restore()
        flame_aura(c, (960, 700), t, '#ff8a10', '#ffe070', 3.0, 24, 500, 900, seed=4, a=0.6 * a)
        c.drawPath(smooth([(560, 1100), (700, 740), (960, 700), (1220, 740), (1360, 1100)], True, 0.3), P(hexc('#140a08')))
        draw_figure(c, 'naruto', 960, 715, 0.16, t=t, wind=1, head_kw=dict(blink=0, band_scratch=0.0))
        army(c, t, 1010, 40, 2.6, '#0a0606', 21, 0, 0.0)
    vignette(c, 0.8)

def war3(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, -3, 4, t):
        battlefield(c, t, -200 * t / d, 'war')
        motion_lines(c, t, 0, '#ffe8c0', 60, 0.35)
        def figs():
            for i, (nm, x0, y0) in enumerate((('pain', -300, 700), ('konan', -500, 520), ('itachi', -150, 880), ('naruto', -50, 620))):
                k = ease_out(seg(t, 0.1 * i, 1.6 + 0.1 * i))
                x = x0 + 1500 * k
                y = y0 - math.sin(k * math.pi) * 200
                c.save(); c.translate(x, y); c.rotate(12)
                draw_figure(c, nm, 0, 0, 0.36, t=t, wind=1.5, arm=1.0 if nm == 'naruto' else 0,
                            head_kw=dict(blink=0, band_scratch=0.0, expr='shout' if nm == 'naruto' else 'serious', etype='sage_fox' if nm == 'naruto' else None, glow=1))
                c.restore()
                if nm == 'naruto':
                    rasengan(c, x + 140, y - 160, 60, t)
        lit(c, figs, [side_light('#ff9a40', 0.3, False)])
        c.saveLayer(None, None)
        draw_figure(c, 'obito', 1700, 880, 0.42, t=t, facing=-1, head_kw=dict(blink=0, mask_mode='tobi_mask'))
        c.restore()
    vignette(c, 0.75)

def shinra(c, t, d):
    e = seg(t, 0.4, 2.0)
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 10 * (1 - e) * (t > 0.4), t):
        battlefield(c, t, 0, 'dark')
        # zetsu army blown away
        r = rng_for(41)
        for i in range(160):
            a = r.uniform(0, 2 * math.pi)
            d0 = r.uniform(250, 900)
            dist = d0 + 1600 * ease_out(e) * r.uniform(0.6, 1.2)
            x = 960 + math.cos(a) * dist
            y = 820 + math.sin(a) * dist * 0.3 - math.sin(e * math.pi) * 200 * r.random()
            s = r.uniform(0.7, 1.3) * (0.6 + (y - 600) / 600)
            c.save(); c.translate(x, y); c.rotate(e * r.uniform(-500, 500))
            c.drawCircle(0, -58 * s, 10 * s, P(hexc('#e8e8e4')))
            c.drawPath(poly([(-12 * s, -48 * s), (12 * s, -48 * s), (9 * s, -10 * s), (-9 * s, -10 * s)]), P(hexc('#e8e8e4')))
            c.restore()
        def pain():
            draw_figure(c, 'pain', 960, 880, 0.42, t=t, arm=0.6, head_kw=dict(blink=0, glow=1.0))
        lit(c, pain, [side_light('#c0b8ff', 0.4, True)])
        shockwave(c, 960, 700, 80 + 1700 * ease_out(e), 1 - e, '#d8d0ff', 40, 0.75)
        c.drawCircle(960, 700, 80 + 1700 * ease_out(e), P(hexc('#b0a8ff', 0.15 * (1 - e)), blend='add'))
        rocks(c, 960, 850, e, 30, 3)
        dust_burst(c, 960, 880, e, 1.2, (120, 100, 110))
    flash(c, 0.85 * (1 - seg(t, 0.4, 0.7)) if t > 0.4 else 0)
    vignette(c, 0.75)

def mask(c, t, d):
    crack = ease(seg(t, 0.9, 2.2))
    hit = seg(t, 0.8, 1.0)
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, 0, 10 * (seg(t, 0.85, 0.9) - seg(t, 0.9, 1.6)) if t > 0.85 else 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 500, 1300, [hexc('#4a2a18'), hexc('#120806')])))
        speed_lines(c, 960, 520, t, '#ffd0a0', 60, 0.25 + 0.3 * hit)
        def draw():
            draw_bust(c, 'obito', 960, 520, 1.5, t=t, mask_mode='tobi_mask', crack=crack, expr='serious', angry=0.8, blink=0, glow=0.6)
        lit(c, draw, [side_light('#ffb060', 0.3, True)], shadow=dark_top(0.3))
        # naruto's glowing fist from left
        fx = -400 + 900 * ease_out(seg(t, 0.2, 0.85)) - 500 * ease_in(seg(t, 1.3, 2.2))
        c.save(); c.translate(fx, 560)
        c.drawPath(poly([(-900, -100), (0, -90), (0, 90), (-900, 120)]), P(hexc('#18171e')))
        draw_red_cloud(c, -420, 0, 60)
        fist = smooth([(-10, -105), (120, -120), (200, -80), (210, 60), (120, 120), (-10, 105)], True, 0.4)
        c.drawPath(fist, P(OUT, stroke=10)); c.drawPath(fist, P(SKIN['tan'][0]))
        c.restore()
        glow_orb(c, fx + 150, 560, 120, '#ff9a30', 0.6)
        if crack > 0.3:
            r = rng_for(5)
            for i in range(24):
                a = r.uniform(0, 6.28); v = r.uniform(300, 900) * ease_out((crack - 0.3) / 0.7)
                x, y = 960 + math.cos(a) * v, 500 + math.sin(a) * v
                c.save(); c.translate(x, y); c.rotate(v * 0.5)
                c.drawPath(poly([(-14, -10), (12, -14), (16, 8), (-8, 14)]), P(hexc('#e8641a')))
                c.restore()
    flash(c, 0.9 * (1 - seg(t, 0.85, 1.2)) if t > 0.85 else 0, '#ffe8c0')
    vignette(c, 0.8)

# =====================================================================  MADARA
def madara(c, t, d):
    with Cam(c, 1.1 - 0.08 * ease(t / d), 0, 40 - 60 * ease(t / d), 0, 2, t):
        battlefield(c, t, 0, 'dark')
        # meteor
        mx, my = 1500 - 200 * t / d, 120 + 60 * t / d
        c.drawCircle(mx, my, 160, P(shader=rad(mx - 40, my - 40, 200, [hexc('#7a5a4a'), hexc('#3a2a24'), hexc('#1a100c')])))
        c.drawCircle(mx, my, 200, P(hexc('#ff6a20', 0.35), blur=40, blend='add'))
        smoke_column(c, t, 960, 1100, 500, 300, (40, 30, 34), 0.7, 3)
        def draw():
            draw_bust(c, 'madara', 900, 560 + 80 * (1 - ease_out(t / d)), 1.5, t=t, expr='smirk', glow=1.0, wind=0.9, blink=0, angry=0.4)
        lit(c, draw, [under_light('#ff4020', 0.3), side_light('#8a70ff', 0.25, False)], shadow=dark_top(0.35))
        particles(c, t, 60, '#ff5020', 13, (0, 0, W, H), 80)
    vignette(c, 0.85)

def madara2(c, t, d):
    k = ease_out(seg(t, 0, 0.9))
    with Cam(c, 1.0, 0, 0, 0, 12 * (1 - seg(t, 0, 1.2)), t):
        battlefield(c, t, 300 * k, 'dark')
        motion_lines(c, t, 180, '#ffd0c0', 70, 0.4)
        def figs():
            draw_figure(c, 'madara', 450, 980, 0.5, t=t, arm=1.0, head_kw=dict(blink=0, glow=1, expr='smirk'))
            c.save(); c.translate(900 + 800 * k, 700 + 100 * k); c.rotate(-25 - 30 * k)
            draw_figure(c, 'naruto', 0, 0, 0.42, t=t, facing=-1, wind=2, head_kw=dict(blink=1, expr='shout', band_scratch=0.0))
            c.restore()
        lit(c, figs, [side_light('#ff4020', 0.3, True)])
        dust_burst(c, 1700, 900, seg(t, 0.6, 2.4), 1.0)
        shockwave(c, 700, 640, 100 + 900 * seg(t, 0, 0.8), 1 - seg(t, 0, 0.8), '#ff8060', 24)
    flash(c, 0.7 * (1 - seg(t, 0, 0.3)), '#ffd0c0')
    vignette(c, 0.8)

def madara3(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 3, t):
        battlefield(c, t, 0, 'dark', 560)
        def figs():
            draw_figure(c, 'madara', 1400, 1000, 0.62, t=t, facing=-1, arm=1.0, head_kw=dict(blink=0, glow=1, expr='smirk'))
            draw_figure(c, 'naruto', 600, 1040, 0.5, t=t, pose='kneel', wind=0.5, head_kw=dict(blink=0, expr='shout', angry=1, etype='sage_fox', band_scratch=0.0, look=(4, -4)))
        lit(c, figs, [under_light('#ff8a20', 0.25), side_light('#ff8a20', 0.2, True)])
        # chakra stream
        hx, hy = 1400 - 0.62 * 430, 1000 - 0.62 * 560
        sx, sy = 620, 760
        prog = seg(t, 0.2, 1.2)
        for k in range(7):
            ph = t * 2.5 + k * 0.6
            p = skia.Path(); p.moveTo(sx, sy)
            p.cubicTo(sx + 200, sy - 250 + math.sin(ph) * 80, hx - 300, hy + 200 + math.cos(ph) * 80, sx + (hx - sx) * prog, sy + (hy - sy) * prog)
            c.drawPath(p, P(hexc('#ff8a10', 0.35), stroke=22, blur=10, blend='add'))
            c.drawPath(p, P(hexc('#ffe080', 0.6), stroke=4, blend='add'))
        glow_orb(c, sx, sy, 90, '#ff8a10', 0.8)
        glow_orb(c, hx, hy, 60 * prog, '#ff8a10', 0.8)
        particles(c, t, 80, '#ffb040', 15, (sx, hy - 200, hx, sy + 100), 0, (2, 4), 0.8, drift=60)
    vignette(c, 0.85)

# =====================================================================  TEAM 7
def arrive(c, t, d):
    hit = seg(t, 0.25, 0.45)
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 12 * (1 - seg(t, 0.3, 1.2)) * (t > 0.3), t):
        battlefield(c, t, 0, 'dark')
        if t < 1.2:
            for k in range(3):
                lightning(c, 960 + (k - 1) * 120, -100, 960, 900, int(t * 20) * 3 + k, col='#6a3aff', core='#e8deff', width=9, branches=6, alpha=1 - seg(t, 0.6, 1.2))
        def sas():
            land = ease_out(seg(t, 0.25, 0.6))
            draw_figure(c, 'sasuke', 960, 1000, 0.62, t=t, wind=1.0, arm=1.0,
                        head_kw=dict(blink=0, etype='mangekyo', glow=1, angry=0.8, expr='serious'))
        lit(c, sas, [side_light('#8a6aff', 0.35, True), under_light('#6a3aff', 0.3)])
        chidori(c, 960 + 0.62 * 440, 1000 - 0.62 * 650, 120, t, black=True)
        shockwave(c, 960, 990, 100 + 1400 * seg(t, 0.3, 1.2), 1 - seg(t, 0.3, 1.2), '#a080ff', 30, 0.25)
        dust_burst(c, 960, 1000, seg(t, 0.3, 2.0), 1.0, (80, 70, 90))
    flash(c, 0.9 * (1 - seg(t, 0.3, 0.6)) if t > 0.25 else 0.3, '#e8e0ff')
    vignette(c, 0.8)

def arrive2(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 30 * t / d, 0, 0, 0, t):
        battlefield(c, t, 0, 'dark')
        def draw():
            draw_bust(c, 'kakashi', 960, 560, 1.5, t=t, etype='sharingan_reveal' if t > 1.3 else None, glow=0.8 if t > 1.3 else 0,
                      blink=0, wind=0.8, angry=0.4)
        lit(c, draw, [side_light('#8ac8ff', 0.3, True)], shadow=dark_top(0.3))
        chidori(c, 1500, 900, 140, t, col='#a8d8ff')
    flash(c, 0.5 * (1 - seg(t, 1.3, 1.6)) if t > 1.3 else 0, '#ff2020')
    vignette(c, 0.8)

def team7(c, t, d):
    with Cam(c, 1.06 - 0.06 * ease(t / d), 0, 30 - 30 * t / d, 0, 0, t):
        battlefield(c, t, 0, 'war', 700)
        light_rays(c, 960, 500, t, '#ffd0a0', 12, 0.12, 1800, 2.6, 90)
        def figs():
            draw_figure(c, 'sasuke', 560, 1050, 0.58, t=t, wind=0.8, head_kw=dict(blink=0, etype='mangekyo', expr='serious', look=(3, 0)))
            draw_figure(c, 'kakashi', 1380, 1050, 0.6, t=t, wind=0.8, head_kw=dict(blink=0, etype='sharingan_reveal', look=(-3, 0)))
            draw_figure(c, 'naruto', 960, 1070, 0.64, t=t, wind=1.0, head_kw=dict(blink=0, band_scratch=0.0, expr='smirk', etype='sage_fox', glow=1))
        lit(c, figs, [under_light('#ff9a40', 0.25)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.15), hexc('#000000', 0.45)]))
        flame_aura(c, (960, 1080), t, '#ff8a10', '#ffe070', 1.2, 16, 500, 600, seed=12, a=0.35)
        particles(c, t, 60, '#ffb060', 17, (0, 0, W, H), 50)
        fog(c, t, (120, 80, 60), 0.3, 1000, 40)
    vignette(c, 0.8)

def combo(c, t, d):
    merge = ease_in(seg(t, 1.2, 2.4))
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, 0, 3 + 12 * merge, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, W, 0, [hexc('#1a2a5a'), hexc('#0a0610'), hexc('#3a0a1a')])))
        speed_lines(c, 960, 540, t, '#ffffff', 80, 0.25)
        # arms from left (sasuke white sleeve) and right (naruto cloak)
        lx = -200 + 700 * ease_out(seg(t, 0, 0.6)) + 120 * merge
        rx = W + 200 - 700 * ease_out(seg(t, 0, 0.6)) - 120 * merge
        c.drawPath(poly([(-400, 430), (lx, 500), (lx, 620), (-400, 700)]), P(hexc('#e8e8ee')))
        c.drawCircle(lx + 40, 560, 70, P(SKIN['pale'][0]))
        c.drawPath(poly([(W + 400, 430), (rx, 500), (rx, 620), (W + 400, 700)]), P(hexc('#18171e')))
        draw_red_cloud(c, rx + 200, 560, 60)
        c.drawCircle(rx - 40, 560, 70, P(SKIN['tan'][0]))
        chidori(c, lx + 120, 560, 140 + 60 * merge, t, black=True)
        rasengan(c, rx - 130, 560, 110 + 40 * merge, t, outer='#ff2a40', inner='#ffb0c0', dark='#2a0010')
        if merge > 0.7:
            glow_orb(c, 960, 560, 400 * merge, '#d0c0ff', merge)
    flash(c, max(0, (merge - 0.85) / 0.15), '#ffffff')
    vignette(c, 0.75)

def combo2(c, t, d):
    with Cam(c, 1.0, 0, 0, 0, 6, t):
        # diagonal split screen
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ff8a10')))
        left = poly([(-100, -100), (1150, -100), (770, 1200), (-100, 1200)])
        c.save(); c.clipPath(left, doAntiAlias=True)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(500, 540, 900, [hexc('#ffb040'), hexc('#a03a00')])))
        speed_lines(c, 480, 540, t, '#fff0c0', 60, 0.5)
        draw_bust(c, 'naruto', 520, 560, 1.45, outfit='akatsuki_open', t=t, expr='shout', etype='sage_fox', glow=1, fox_marks=True, band_scratch=0.0, angry=1, blink=0, wind=1)
        c.restore()
        c.save(); c.clipPath(left, skia.ClipOp.kDifference, True)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(1400, 540, 900, [hexc('#7a5aff'), hexc('#1a0a4a')])))
        speed_lines(c, 1440, 540, t, '#e0d8ff', 60, 0.5)
        draw_bust(c, 'sasuke', 1420, 560, 1.45, t=t, expr='shout', etype='mangekyo', glow=1, angry=1, blink=0, wind=1)
        c.restore()
        c.drawPath(poly([(1150, -100), (770, 1200)], close=False), P(hexc('#ffffff'), stroke=14))
    vignette(c, 0.6)

def combo3(c, t, d):
    e = seg(t, 0.1, 1.6)
    with Cam(c, 1.0 - 0.05 * e, 0, 0, 0, 16 * (1 - seg(t, 0.2, 2.2)), t):
        battlefield(c, t, 0, 'dark', 640)
        # beam from sky
        bw = 260 * (1 - seg(t, 1.0, 2.2))
        if bw > 1:
            c.drawRect(skia.Rect(960 - bw, -100, 960 + bw, 900), P(shader=lin(960 - bw, 0, 960 + bw, 0, [hexc('#8a6aff', 0), hexc('#ffffff'), hexc('#ff6a40', 0)]), blend='add'))
        glow_orb(c, 960, 860, 200 + 700 * ease_out(e), '#e0d0ff', 1 - e * 0.6)
        shockwave(c, 960, 880, 100 + 2000 * ease_out(e), 1 - e, '#ffffff', 50, 0.3)
        rocks(c, 960, 880, seg(t, 0.15, 2.5), 50, 9, 1.4)
        dust_burst(c, 960, 900, seg(t, 0.4, 2.5), 2.0, (110, 90, 90))
        c.saveLayer(None, P(alpha=1 - seg(t, 0.2, 0.6)))
        draw_figure(c, 'madara', 960, 900, 0.35, t=t, head_kw=dict(blink=0, glow=1, expr='shout'))
        c.restore()
    flash(c, 1.0 * (1 - seg(t, 0.1, 0.5)), '#ffffff')
    vignette(c, 0.7)

# =====================================================================  ENDING
def ending(c, t, d):
    with Cam(c, 1.0 + 0.08 * ease(t / d), 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'dawn')
        light_rays(c, 960, 640, t, '#fff0c8', 16, 0.14, 1800, 3.0, 90)
        # crater rim
        c.drawOval(skia.Rect(300, 820, 1620, 1010), P(hexc('#1a1212', 0.6)))
        def figs():
            draw_figure(c, 'naruto', 960, 900, 0.34, t=t, wind=0.5, head_kw=dict(blink=None, band_scratch=0.0, expr='neutral'))
        lit(c, figs, [side_light('#ffe0a0', 0.3, False)])
        # allied ninja ring
        ring = []
        for i in range(26):
            a_ = i / 26 * 2 * math.pi
            x = 960 + math.cos(a_) * 760
            y = 960 + math.sin(a_) * 120
            if y < 920 and abs(x - 960) < 200:
                continue
            ring.append((y, x))
        for y, x in sorted(ring):
            person(c, x, y, 0.32 * (0.9 + (y - 840) / 300), hexc('#1a1416'))
        fog(c, t, (230, 200, 190), 0.3 * (1 - t / d * 0.5), 860, 30)
        particles(c, t, 40, '#fff0c8', 19, (0, 0, W, H), 20, (1, 2.5), 0.5)
    vignette(c, 0.7)

def ending_k(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'dawn')
        light_rays(c, 1500, 640, t, '#fff0c8', 12, 0.12, 1800, 2.0, 160)
        def draw():
            draw_bust(c, 'kakashi', 900, 560, 1.55, t=t, etype='closed_smile' if t > 1.4 else None, blink=0, wind=0.5, look=(5, 0))
        lit(c, draw, [side_light('#ffd8a0', 0.3, False)], shadow=lin(0, 0, W, 0, [hexc('#201030', 0.3), hexc('#201030', 0.0)]))
        particles(c, t, 30, '#fff0c8', 21, (0, 0, W, H), 20, (1, 2.5), 0.5)
    vignette(c, 0.7)

def ending2(c, t, d):
    with Cam(c, 1.06 - 0.06 * ease(t / d), 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'dawn', 760)
        light_rays(c, 1500, 500, t, '#fff0c8', 14, 0.16, 2000, 2.4, 150)
        def draw():
            draw_bust(c, 'naruto', 920, 560, 1.55, outfit='akatsuki_open', t=t, expr='grin' if t > 1.0 else 'smirk', band_scratch=0.0, wind=0.9, blink=None, look=(3, -1))
        lit(c, draw, [side_light('#ffd890', 0.35, False)], shadow=lin(0, 0, W, 0, [hexc('#201030', 0.3), hexc('#201030', 0.0)]))
        particles(c, t, 40, '#fff0c8', 22, (0, 0, W, H), 20, (1, 2.5), 0.5)
    vignette(c, 0.7)

def outro(c, t, d):
    p = t / d
    with Cam(c, 1.0 + 0.1 * ease(p), 0, 0, 0, 0, t):
        battlefield(c, t, -60 * p, 'dawn', 700)
        light_rays(c, 960, 700, t, '#fff0c8', 18, 0.16, 2000, 3.0, 90)
        # ridge
        c.drawPath(smooth([(-100, 1100), (-100, 900), (400, 860), (960, 840), (1500, 860), (2020, 900), (2020, 1100)], True, 0.3), P(hexc('#140c0c')))
        c.drawCircle(960, 760, 700, P(shader=rad(960, 760, 700, [hexc('#fff4d8', 0.55), hexc('#ffd8a0', 0.2), hexc('#ffd8a0', 0)], [0, 0.4, 1]), blend='add'))
        def figs():
            walk = 960 + 30 * math.sin(p * 3)
            draw_figure(c, 'naruto', walk, 850 - 20 * p, 0.42 - 0.06 * p, t=t * 0.6, wind=1.0, back=True, head_kw=dict(band_scratch=0.0))
            draw_figure(c, 'sasuke', walk - 330, 870, 0.36, t=t * 0.6, back=True)
            draw_figure(c, 'kakashi', walk + 330, 870, 0.37, t=t * 0.6, back=True)
        lit(c, figs, [], shadow=lin(0, 0, 0, H, [hexc('#0a0608', 0.7), hexc('#0a0608', 0.7)]))
        # floating red cloud motif
        k = ease(seg(t, 4.5, 7.0))
        if k > 0:
            c.saveLayer(None, P(alpha=k))
            c.drawCircle(960, 330, 260, P(hexc('#ff4030', 0.35), blur=60, blend='add'))
            draw_red_cloud(c, 960, 330, 150 + 20 * k)
            c.restore()
        particles(c, t, 50, '#fff0c8', 23, (0, 0, W, H), 25, (1, 2.5), 0.6)
    vignette(c, 0.7)
    flash(c, ease(seg(t, d - 1.0, d)), '#000000')

SHOTS = {
    'hook': (hook, 'cut'), 'hook2': (hook2, 'flash'), 'village': (village, 'fade'), 'village2': (village2, 'fade'),
    'valley': (valley, 'fade'), 'council': (council, 'cut'), 'cell': (cell, 'fade'), 'cell2': (cell2, 'cut'),
    'storm': (storm, 'flash'), 'pain_eyes': (pain_eyes, 'flash'), 'pain_talk': (pain_talk, 'cut'), 'pain_talk2': (pain_talk2, 'cut'),
    'hand': (hand, 'fade'), 'headband': (headband, 'cut'), 'cloak': (cloak, 'flash'),
    'rain': (rain_village, 'fade'), 'rain2': (rain2, 'cut'), 'konan': (konan, 'fade'), 'itachi': (itachi, 'fade'),
    'kurama': (kurama_seal, 'fade'), 'kurama2': (kurama2, 'cut'), 'power': (power, 'flash'), 'power2': (power2, 'cut'),
    'pain_nod': (pain_nod, 'fade'), 'kakashi': (kakashi, 'fade'), 'kakashi2': (kakashi2, 'fade'), 'sasuke': (sasuke, 'fade'),
    'sasuke2': (sasuke2, 'cut'), 'twist': (twist, 'flash'), 'twist2': (twist2, 'cut'), 'tobi': (tobi, 'fade'),
    'war': (war, 'flash'), 'war2': (war2, 'cut'), 'war3': (war3, 'cut'), 'shinra': (shinra, 'cut'), 'mask': (mask, 'cut'),
    'madara': (madara, 'fade'), 'madara2': (madara2, 'cut'), 'madara3': (madara3, 'cut'),
    'arrive': (arrive, 'flash'), 'arrive2': (arrive2, 'cut'), 'team7': (team7, 'fade'),
    'combo': (combo, 'cut'), 'combo2': (combo2, 'cut'), 'combo3': (combo3, 'flash'),
    'ending': (ending, 'fade'), 'ending_k': (ending_k, 'fade'), 'ending2': (ending2, 'cut'), 'outro': (outro, 'fade'),
}
