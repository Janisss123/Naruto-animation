"""Shots for 'What If Naruto and Sasuke Were Reborn With All Their Memories?' (designed for 9:16).
World is 1920x1080; the vertical window (607 px wide) is centred by focus()."""
import math, os, sys
import skia
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uchiha'))
from gfx import *
from fx import *
from chars import *
from chars import _plate
from shots import Cam, lit, side_light, under_light, dark_top, lightning_flash_at, kid_sitting
from fx_u import susanoo, kurama_full, uchiha_compound, valley_of_end, big_crow, uchiha_fan

TITLE = ('WHAT IF NARUTO', 'AND SASUKE WERE', 'REBORN WITH ALL THEIR', 'MEMORIES?')
NC, SC = 'naruto_c', 'sasuke_kid'
KH = 0.95  # kid head scale for figures

# ---------------------------------------------------------------- helpers
def time_spiral(c, x, y, r, t, col='#9ad8ff', a=1.0, crack=0.0):
    c.save(); c.translate(x, y); c.rotate(-t * 60)
    for k in range(7):
        p = skia.Path()
        rr = r * (0.2 + k * 0.13)
        p.addArc(skia.Rect(-rr, -rr, rr, rr), k * 47, 260)
        c.drawPath(p, P(hexc(col, 0.35 * a), stroke=18, blur=10, blend='add'))
        c.drawPath(p, P(hexc('#ffffff', 0.6 * a), stroke=3, blend='add'))
    for k in range(12):  # clock ticks
        ang = k * math.pi / 6
        c.drawLine(math.cos(ang) * r * 0.95, math.sin(ang) * r * 0.95, math.cos(ang) * r * 1.08, math.sin(ang) * r * 1.08,
                   P(hexc('#ffffff', 0.7 * a), stroke=6, blend='add'))
    c.restore()
    if crack > 0:
        pts = jag_path(x - r * 1.3, y - r * 0.4, x + r * 1.3, y + r * 0.5, 13, 0.15, 5)
        n = max(2, int(len(pts) * crack))
        c.drawPath(poly(pts[:n], close=False), P(hexc('#ff2020', 0.9), stroke=10, blur=6, blend='add'))
        c.drawPath(poly(pts[:n], close=False), P(hexc('#ffffff'), stroke=3))

def kamui(c, x, y, r, t, a=1.0):
    c.save(); c.translate(x, y); c.rotate(t * 200)
    for k in range(9):
        p = skia.Path(); rr = r * (1 - k / 10)
        p.addArc(skia.Rect(-rr, -rr * 0.9, rr, rr * 0.9), k * 40, 220)
        c.drawPath(p, P(hexc('#2a1a3a', 0.6 * a), stroke=r * 0.12))
        c.drawPath(p, P(hexc('#b08aff', 0.4 * a), stroke=3, blend='add'))
    c.drawCircle(0, 0, r * 0.2, P(hexc('#000000', a)))
    c.restore()

def wobbly_rasengan(c, x, y, r, t, stab=1.0):
    jit = (1 - stab) * 0.35
    rr = r * (1 + jit * math.sin(t * 40))
    rasengan(c, x + jit * 20 * math.sin(t * 33), y + jit * 20 * math.cos(t * 29), rr, t, a=0.5 + 0.5 * stab)

def room(c, t, warm=True):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#d8c8a8' if warm else '#3a3a4a'), hexc('#a89070' if warm else '#22222c')])))
    c.drawRect(skia.Rect(-W, 860, 2 * W, 2 * H), P(hexc('#8a6a4a' if warm else '#2a2430')))
    for x in range(-200, 2200, 140):
        c.drawLine(x, 860, x - 120, 1080, P(hexc('#6a4a30', 0.5), stroke=4))

def window_view(c, x0, y0, x1, y1, t, mood='day'):
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
    c.translate(x0, y0); c.scale((x1 - x0) / W, (y1 - y0) / H)
    from fx import konoha
    konoha(c, t, 0, mood)
    c.restore()
    c.drawRect(skia.Rect(x0, y0, x1, y1), P(hexc('#4a3020'), stroke=24))
    c.drawLine((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, P(hexc('#4a3020'), stroke=14))

def hokage_head_top(c, t, mood='night'):
    if mood == 'night':
        sky(c, [hexc('#03050c'), hexc('#0e1630'), hexc('#24304e')])
        stars(c, 4, 260, 0.9, t)
        moon(c, 1300, 230, 120, ga=0.6)
    else:
        sky(c, [hexc('#2a1a3a'), hexc('#a85a5a'), hexc('#ffc080')])
        c.drawCircle(1300, 700, 200, P(shader=rad(1300, 700, 600, [hexc('#fff0c0', 0.9), hexc('#ffb070', 0.3), hexc('#ffb070', 0)], [0, 0.3, 1])))
    # village lights below
    r = rng_for(21)
    for i in range(400):
        x = r.uniform(-100, W + 100); y = r.uniform(780, 1080)
        c.drawCircle(x, y, r.uniform(1.5, 4), P(hexc('#ffcf80', r.uniform(0.3, 0.9))))
    # top of the stone head
    c.drawPath(smooth([(400, 1100), (520, 830), (760, 780), (1160, 780), (1400, 830), (1520, 1100)], True, 0.3),
               P(shader=lin(0, 780, 0, 1080, [hexc('#8a7a6a' if mood != 'night' else '#4a4658'), hexc('#3a3030' if mood != 'night' else '#1a1820')])))
    for k in range(9):  # carved hair spikes of the 4th's face
        x = 560 + k * 100
        c.drawPath(poly([(x - 40, 820), (x, 740 - (k % 3) * 25), (x + 40, 820)]), P(hexc('#6a5e58' if mood != 'night' else '#3a3646')))

def training_ground(c, t, night=True):
    if night:
        sky(c, [hexc('#04060e'), hexc('#121a30'), hexc('#1e2a40')])
        stars(c, 6, 200, 0.8, t)
        moon(c, 1350, 200, 110, ga=0.5)
    else:
        sky(c, [hexc('#5a8ad0'), hexc('#a0c8f0')])
    for i in range(14):
        x = i * 150 - 80
        c.drawRect(skia.Rect(x + 30, 380, x + 70, 900), P(hexc('#1a1410')))
        c.drawCircle(x + 50, 360, 120, P(hexc('#0e1a14')))
    c.drawRect(skia.Rect(-W, 880, 2 * W, 2 * H), P(shader=lin(0, 880, 0, H, [hexc('#1e2a1e'), hexc('#0c120c')])))
    for x in (760, 960, 1160):  # training posts
        c.drawRect(skia.Rect(x - 22, 760, x + 22, 900), P(hexc('#5a3e28')))
        c.drawRect(skia.Rect(x - 22, 760, x + 22, 900), P(OUT, stroke=4))

def gedo_cave(c, t, glow=1.0):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 500, 1300, [hexc('#2a2030'), hexc('#06040a')])))
    for k in range(10):
        x = k * 220 - 100
        c.drawPath(poly([(x, -100), (x + 80, 260 + (k % 3) * 60), (x + 160, -100)]), P(hexc('#0e0a14')))
    # Gedo statue
    c.save(); c.translate(960, 760)
    body = smooth([(-420, 300), (-380, -200), (-260, -420), (0, -480), (260, -420), (380, -200), (420, 300)], True, 0.3)
    c.drawPath(body, P(shader=lin(0, -480, 0, 300, [hexc('#6a6470'), hexc('#2a2630')])))
    head = smooth([(-150, -460), (-130, -640), (0, -700), (130, -640), (150, -460), (0, -420)], True, 0.35)
    c.drawPath(head, P(hexc('#5a5460')))
    c.drawRect(skia.Rect(-150, -600, 150, -540), P(hexc('#2a2430')))  # blindfold
    for k in range(9):
        c.drawCircle(-120 + k * 30, -570, 10, P(hexc('#b8a8ff', 0.5 * glow), blend='add'))
    for sd in (-1, 1):
        c.drawLine(sd * 380, -100, sd * 900, 300, P(hexc('#3a3440'), stroke=40))
        for k in range(6):
            c.drawOval(skia.Rect(sd * 380 + sd * k * 90 - 26, -100 + k * 70 - 18, sd * 380 + sd * k * 90 + 26, -100 + k * 70 + 18), P(hexc('#22202a'), stroke=10))
    c.restore()
    c.drawRect(skia.Rect(-W, 1000, 2 * W, 2 * H), P(hexc('#0a080e')))

def moon_surface(c, t):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#020208')))
    stars(c, 9, 400, 1.0, t)
    c.drawCircle(1450, 250, 140, P(shader=rad(1420, 220, 160, [hexc('#7ab4ff'), hexc('#2a5ab0'), hexc('#0a1a40')])))
    c.drawCircle(1450, 250, 150, P(hexc('#8ac0ff', 0.35), stroke=10, blur=8, blend='add'))
    c.drawPath(smooth([(-100, 1100), (-100, 820), (500, 760), (960, 780), (1500, 750), (2020, 800), (2020, 1100)], True, 0.3),
               P(shader=lin(0, 750, 0, 1080, [hexc('#c8c8d0'), hexc('#4a4a54')])))
    for x, y, rr in ((300, 900, 90), (1200, 950, 130), (1700, 860, 60), (700, 1000, 70)):
        c.drawOval(skia.Rect(x - rr, y - rr * 0.25, x + rr, y + rr * 0.25), P(hexc('#6a6a74')))

def memory_panel(c, x, y, s, name, t, rot=0, tint='#ffcf90', **kw):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRect(skia.Rect(-420, -330, 420, 360), P(hexc('#2a1a10')))
    c.drawRect(skia.Rect(-420, -330, 420, 360), P(hexc(tint, 0.8), stroke=10))
    c.save(); c.clipRect(skia.Rect(-410, -320, 410, 350))
    c.saveLayer(None, None)
    draw_bust(c, name, 0, 0, 1.0, t=t, blink=0, **kw)
    c.drawRect(skia.Rect(-500, -500, 500, 900), P(hexc(tint, 0.35), blend='srcatop'))
    c.restore(); c.restore(); c.restore()

def dissolve(c, x, y, w, h, t, k, col='#ffffff', seed=5):
    r = rng_for(seed)
    for i in range(int(300 * k)):
        px = x + r.uniform(-w / 2, w / 2) + (t * 120 + i * 7) % 200 * k
        py = y + r.uniform(-h / 2, h / 2) - (t * 200 + i * 13) % 400 * k
        rr = r.uniform(2, 7)
        c.drawCircle(px, py, rr, P(hexc(col, 0.8), blend='add'))

# ================================================================ HOOK
def hook(c, t, d):
    k = ease(seg(t, 0.6, 2.3))
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, 0, 2 + 4 * k, t):
        battlefield(c, t, 0, 'dark')
        time_spiral(c, 960, 380, 520, t, a=0.4 + 0.6 * k)
        def draw():
            draw_bust(c, 'naruto', 960, 560, 1.45, t=t, expr='sad', blink=0 if t < 1.8 else 1, look=(0, -3), wind=0.6, sad=0.4)
        c.saveLayer(None, P(alpha=1 - 0.6 * k))
        lit(c, draw, [side_light('#9ad8ff', 0.3 + 0.4 * k, True), under_light('#ffffff', 0.3 * k)], shadow=dark_top(0.4))
        c.restore()
        dissolve(c, 960, 700, 700, 900, t, k)
        glow_orb(c, 960, 560, 200 + 600 * k, '#bfe6ff', 0.5 * k)
    flash(c, ease(seg(t, 2.0, 2.4)), '#ffffff')
    vignette(c, 0.8)

def hook2(c, t, d):
    with Cam(c, 1.15 - 0.1 * ease_out(t / d), 0, 0, 0, 6 * (1 - seg(t, 0.2, 0.8)), t):
        room(c, t, warm=False)
        def draw():
            c.save(); c.translate(960, 600); c.scale(4.6, 4.6)
            draw_head(c, NC, t=t, expr='shout', blink=1 if t < 0.25 else 0, look=(0, -2), angry=0.0, sad=0.0)
            c.restore()
        lit(c, draw, [side_light('#9ad8ff', 0.25, True)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.5), hexc('#000010', 0.0), hexc('#000010', 0.5)], [0, 0.5, 1]))
        speed_lines(c, 960, 560, t, '#ffffff', 60, 0.35 * (1 - seg(t, 0.3, 1.4)))
    flash(c, 0.9 * (1 - seg(t, 0.0, 0.3)), '#ffffff')
    vignette(c, 0.75)

def hook3(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, W, 0, [hexc('#4a2a0a'), hexc('#140a10'), hexc('#0a1430')])))
        # Naruto composition (x~600)
        time_spiral(c, 600, 420, 300, t, '#ffb060', 0.5)
        c.saveLayer(None, P(alpha=0.4))
        draw_bust(c, 'naruto', 600, 380, 1.25, t=t, expr='serious', etype='sage_fox', glow=1, blink=0, wind=0.6)
        c.restore()
        draw_bust(c, NC, 600, 760, 1.0, t=t, expr='grin', blink=None, look=(0, -2))
        # Sasuke composition (x~1320)
        time_spiral(c, 1320, 420, 300, t, '#a08aff', 0.5)
        c.saveLayer(None, P(alpha=0.4))
        draw_bust(c, 'sasuke_a', 1320, 380, 1.25, t=t, expr='serious', etype='dual', glow=1, blink=0, wind=0.6)
        c.restore()
        draw_bust(c, SC, 1320, 760, 1.0, t=t, expr='smirk', blink=None, look=(0, -2))
        particles(c, t, 70, '#ffe0b0', 5, (0, 0, W, H), 40, (1.5, 3))
    vignette(c, 0.7)

# ================================================================ WAKING UP
def wake_n(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        room(c, t)
        window_view(c, 1180, 120, 1620, 520, t, 'day')
        c.drawRect(skia.Rect(1180, 120, 1620, 520), P(hexc('#fff4d0', 0.15), blend='add'))
        light_rays(c, 1400, 300, t, '#fff4d0', 8, 0.12, 1400, 0.8, 150)
        c.drawRect(skia.Rect(400, 760, 1500, 900), P(hexc('#e8e0d0')))  # bed
        c.drawRect(skia.Rect(400, 820, 1500, 900), P(hexc('#4a80c0')))
        def draw():
            draw_bust(c, NC, 960, 620, 1.2, t=t, expr='neutral', look=(0, 8), blink=None, sad=0.2)
            for sd in (-1, 1):  # small hands
                hx, hy = 960 + sd * 120, 980 - 40 * ease(seg(t, 0.5, 1.5))
                c.drawOval(skia.Rect(hx - 55, hy - 45, hx + 55, hy + 45), P(OUT, stroke=8))
                c.drawOval(skia.Rect(hx - 55, hy - 45, hx + 55, hy + 45), P(SKIN['tan'][0]))
        lit(c, draw, [side_light('#fff0c8', 0.3, False)])
    vignette(c, 0.6)

def wake_n2(c, t, d):
    with Cam(c, 1.1 - 0.08 * ease(t / d), 0, 0, 0, 0, t):
        konoha(c, t, 0, 'day')
        light_rays(c, 960, 200, t, '#fff4d0', 10, 0.12, 1400, 1.2)
        c.drawCircle(960 + 160, 480, 180, P(hexc('#fff4d0', 0.25), blur=40, blend='add'))  # the 4th's face glow
        # window frame + Naruto from behind
        c.drawRect(skia.Rect(0, 0, W, H), P(hexc('#3a2418'), stroke=200))
        def nar():
            draw_figure(c, NC, 960, 1260, 0.62, head_scale=KH, t=t, back=True)
        lit(c, nar, [], shadow=lin(0, 0, 0, H, [hexc('#1a1008', 0.6), hexc('#1a1008', 0.6)]))
    vignette(c, 0.6)

def wake_s(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        room(c, t)
        uchiha_fan(c, 960, 260, 1.3)
        c.drawRect(skia.Rect(400, 760, 1500, 900), P(hexc('#e8e0d0')))
        c.drawRect(skia.Rect(400, 820, 1500, 900), P(hexc('#2a3450')))
        def draw():
            draw_bust(c, SC, 960, 620, 1.2, t=t, expr='neutral', look=(0, 2), blink=None)
        lit(c, draw, [side_light('#fff0c8', 0.3, True)])
    vignette(c, 0.6)

def wake_s2(c, t, d):
    with Cam(c, 1.05 + 0.08 * t / d, 0, 0, 0, 0, t):
        room(c, t)
        # doorway with warm light and mother silhouette (pans to door at x~1350)
        c.drawRect(skia.Rect(1200, 120, 1520, 900), P(shader=lin(1200, 0, 1520, 0, [hexc('#fff0c0'), hexc('#ffd890')])))
        person(c, 1360, 900, 2.4, hexc('#3a2430'))
        light_rays(c, 1360, 400, t, '#fff0c0', 10, 0.12, 1200, 0.9, 180)
        def draw():
            draw_bust(c, SC, 800, 620, 1.2, t=t, expr='sad', look=(8, 0), blink=0, tears=ease(seg(t, 0.4, 2.4)), sad=0.6)
        lit(c, draw, [side_light('#fff0c8', 0.4, False)])
    vignette(c, 0.6)

# ================================================================ REUNION & TRAINING
def meet(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        hokage_head_top(c, t, 'night')
        def kids():
            jump = ease_out(seg(t, 0.2, 1.0))
            draw_figure(c, NC, 870, 820, 0.36, head_scale=KH, t=t, head_kw=dict(blink=0, look=(4, 0), expr='serious'))
            draw_figure(c, SC, 1060, 820 - 200 * (1 - jump), 0.36, head_scale=KH, t=t, facing=-1, head_kw=dict(blink=0, look=(-4, 0), expr='serious'))
        lit(c, kids, [side_light('#a8c0ff', 0.3, False)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.25), hexc('#000010', 0.25)]))
    vignette(c, 0.8)

def meet2(c, t, d):
    with Cam(c, 1.05, 0, 0, 0, 0, t):
        hokage_head_top(c, t, 'night')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#000010', 0.3)))
        def draw():
            draw_bust(c, NC, 790, 620, 1.05, t=t, expr='grin' if t > 1.6 else 'shout', blink=0, look=(6, 0))
            draw_bust(c, SC, 1130, 620, 1.05, t=t, expr='smirk', blink=0, look=(-6, 0))
        lit(c, draw, [side_light('#a8c0ff', 0.3, False)])
        if t > 2.2:  # fist bump spark
            k = seg(t, 2.2, 3.2)
            glow_orb(c, 960, 900, 40 + 120 * k, '#ffe0a0', 1 - k)
            shockwave(c, 960, 900, 40 + 400 * k, 1 - k, '#ffffff', 10)
            for sd, col in ((-1, SKIN['tan'][0]), (1, SKIN['pale'][0])):
                c.drawCircle(960 + sd * 45, 900, 45, P(OUT, stroke=8)); c.drawCircle(960 + sd * 45, 900, 45, P(col))
    vignette(c, 0.75)

def weak(c, t, d):
    with Cam(c, 1.1 + 0.05 * t / d, 0, 0, 0, 1, t):
        training_ground(c, t)
        def draw():
            draw_bust(c, NC, 960, 600, 1.25, t=t, expr='serious', angry=0.6, blink=0, look=(0, 8))
        lit(c, draw, [under_light('#80c0ff', 0.3)], shadow=dark_top(0.4))
        wobbly_rasengan(c, 960, 960, 60, t, stab=0.2)
    vignette(c, 0.8)

def weak2(c, t, d):
    fall = ease_in(seg(t, 1.2, 2.0))
    with Cam(c, 1.0, 0, 0, 0, 3 * seg(t, 1.9, 2.1) * (1 - seg(t, 2.1, 2.6)), t):
        training_ground(c, t)
        r_ = 60 * (1 - seg(t, 0.0, 1.0))
        if r_ > 2:
            wobbly_rasengan(c, 980, 700, r_, t, stab=0.1)
        particles(c, t, 40, '#c0e8ff', 3, (700, 400, 1300, 900), -60, (1, 3), 0.6 * (1 - seg(t, 1.0, 2.0)), drift=120)
        def figs():
            c.save(); c.translate(960, 900); c.rotate(-80 * fall)
            draw_figure(c, NC, 0, 0, 0.36, head_scale=KH, t=t, arm=1 - fall, head_kw=dict(blink=1 if t > 1.6 else 0, expr='shout' if t > 1.0 else 'serious'))
            c.restore()
            draw_figure(c, SC, 1240, 900, 0.34, head_scale=KH, t=t, facing=-1, head_kw=dict(blink=0, expr='grin' if t > 2.2 else 'smirk', look=(-5, 2)))
        lit(c, figs, [side_light('#a8c0ff', 0.25, True)])
        if t > 2.0:
            for k in range(3):  # dizzy stars
                a_ = t * 5 + k * 2.1
                x_, y_ = 760 + math.cos(a_) * 60, 840 + math.sin(a_) * 20
                c.drawPath(poly([(x_, y_ - 14), (x_ + 5, y_ - 4), (x_ + 15, y_ - 4), (x_ + 7, y_ + 3), (x_ + 10, y_ + 14), (x_, y_ + 7),
                                 (x_ - 10, y_ + 14), (x_ - 7, y_ + 3), (x_ - 15, y_ - 4), (x_ - 5, y_ - 4)]), P(hexc('#ffe040')))
    vignette(c, 0.8)

def train(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        training_ground(c, t)
        n = 1 + int(ease(seg(t, 0.3, 2.5)) * 6)
        def figs():
            for i in range(n):
                x = 960 + ((i + 1) // 2) * 150 * (1 if i % 2 else -1)
                draw_figure(c, NC, x, 940 + (i % 2) * 20, 0.33 - 0.02 * (i > 0), head_scale=KH, t=t + i, arm=0.5 + 0.5 * math.sin(t * 6 + i),
                            head_kw=dict(blink=0, expr='shout', angry=0.6))
        lit(c, figs, [side_light('#a8c0ff', 0.25, True)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.2), hexc('#000010', 0.2)]))
        for i in range(1, n):
            pk = seg(t, 0.3 + i * 0.3, 0.6 + i * 0.3)
            if 0 < pk < 1:
                x = 960 + ((i + 1) // 2) * 150 * (1 if i % 2 else -1)
                smoke(c, 0, x, 800, 120 * pk + 40, (230, 230, 240), 0.8 * (1 - pk), 40 + i)
    vignette(c, 0.8)

def train2(c, t, d):
    with Cam(c, 1.05, 0, 0, 0, 0, t):
        if t < 2.3:  # chidori in a small hand
            training_ground(c, t)
            def s():
                draw_bust(c, SC, 960, 600, 1.25, t=t, expr='serious', angry=0.7, blink=0, look=(0, 8))
            lit(c, s, [under_light('#80b0ff', 0.4)], shadow=dark_top(0.5))
            chidori(c, 960, 960, 55 + 25 * seg(t, 0, 2.0), t)
        else:  # tree walking up a vertical trunk
            tt = t - 2.3
            sky(c, [hexc('#04060e'), hexc('#121a30')])
            moon(c, 1250, 200, 90, ga=0.5)
            c.drawRect(skia.Rect(860, -100, 1060, 1200), P(shader=lin(860, 0, 1060, 0, [hexc('#2a1a10'), hexc('#5a3e28'), hexc('#2a1a10')])))
            for k in range(12):
                c.drawLine(880, k * 100, 1040, k * 100 + 30, P(hexc('#1a1008'), stroke=5))
            y = 1000 - 700 * ease(seg(tt, 0.1, 2.4))
            c.save(); c.translate(1060, y); c.rotate(-90)
            draw_figure(c, NC, 0, 0, 0.3, head_scale=KH, t=t * 2, head_kw=dict(blink=0, expr='grin'))
            c.restore()
            glow_orb(c, 1060, y, 30, '#80c0ff', 0.6)
    vignette(c, 0.8)

def sharingan_shot(c, t, d):
    with Cam(c, 1.25 - 0.15 * ease_out(t / d), 0, 0, 0, 2 + 4 * seg(t, 2.0, 2.4) * (1 - seg(t, 2.4, 3.2)), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0e0204')))
        et = 'normal' if t < 1.0 else ('sharingan1' if t < 2.2 else 'sharingan2')
        def draw():
            c.save(); c.translate(960, 600); c.scale(4.8, 4.8)
            draw_head(c, SC, t=t, expr='serious', etype=et, glow=seg(t, 1.0, 1.4), blink=0, angry=0.6)
            c.restore()
        lit(c, draw, [side_light('#ff3030', 0.25, False)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.5), hexc('#000000', 0.0), hexc('#000000', 0.5)], [0, 0.5, 1]))
    flash(c, 0.7 * (1 - seg(t, 1.0, 1.3)) * (t > 1.0) + 0.6 * (1 - seg(t, 2.2, 2.5)) * (t > 2.2), '#ff1010')
    vignette(c, 0.8)

# ================================================================ ITACHI
def itachi(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        uchiha_compound(c, t, 0, 'day')
        def figs():
            draw_figure(c, 'itachi_y', 1100, 1060, 0.5, t=t, outfit='uchiha_adult', facing=-1, head_kw=dict(blink=0, look=(-4, 4)))
            draw_figure(c, SC, 830 + 80 * ease(seg(t, 0.2, 3.0)), 1060, 0.36, head_scale=KH, t=t * 1.5, back=True)
        lit(c, figs, [side_light('#ffd8a0', 0.3, False)])
    vignette(c, 0.6)

def itachi2(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        uchiha_compound(c, t, 0, 'day')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#1a0a10', 0.4)))
        def draw():
            draw_bust(c, SC, 960, 620, 1.35, t=t, expr='serious', angry=0.5, blink=0, look=(4, -6))
        lit(c, draw, [side_light('#ffb070', 0.35, False)], shadow=dark_top(0.3))
    vignette(c, 0.7)

def itachi3(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 400, 1200, [hexc('#5a2a30'), hexc('#100608')])))
        c.saveLayer(None, P(alpha=0.25 * ease(seg(t, 1.5, 3.5))))
        draw_bust(c, 'sasuke_a', 960, 300, 1.4, t=t, expr='serious', etype='dual', glow=1, blink=0)
        c.restore()
        def draw():
            draw_bust(c, 'itachi_y', 960, 640, 1.4, t=t, outfit='uchiha', expr='neutral', etype='sharingan' if t > 1.0 else 'normal', glow=0.5,
                      blink=0, look=(0, 6), tears=ease(seg(t, 2.5, 4.5)))
        lit(c, draw, [side_light('#ff8060', 0.3, True)], shadow=dark_top(0.3))
    vignette(c, 0.8)

def shisui(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 3 * seg(t, 1.8, 2.2) * (1 - seg(t, 2.2, 3.0)), t):
        training_ground(c, t)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#100008', 0.35)))
        def figs():
            person(c, 1450, 1000, 2.6, hexc('#0a080a'), hexc('#ff2020'))  # Danzo-like shadow
            draw_figure(c, 'shisui', 960, 1020, 0.55, t=t, head_kw=dict(blink=0, etype='mangekyo', glow=1))
            draw_figure(c, 'itachi_y', 720, 1040, 0.5, t=t, outfit='anbu', head_kw=dict(blink=0, etype='sharingan', glow=1))
            draw_figure(c, SC, 1180, 1050, 0.33, head_scale=KH, t=t, arm=1, head_kw=dict(blink=0, etype='sharingan2', glow=1, angry=0.8))
        lit(c, figs, [side_light('#ff4040', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.3), hexc('#000000', 0.3)]))
        k = ease_out(seg(t, 2.0, 4.5))
        big_crow(c, 960 + 400 * k, 520 - 250 * k, 0.3 + 0.5 * k, t)
        chidori(c, 1180 + 0.33 * 440, 1050 - 0.33 * 650, 50, t)
        if t > 2.0:
            shockwave(c, 960, 500, 100 + 1400 * seg(t, 2.0, 4.0), 1 - seg(t, 2.0, 4.0), '#ff3030', 20)
    vignette(c, 0.85)

def family(c, t, d):
    with Cam(c, 1.05 - 0.05 * ease(t / d), 0, 0, 0, 0, t):
        uchiha_compound(c, t, 0, 'night')
        for i in range(30):  # every window lit, lanterns glowing
            x = (i * 137) % 1900 + 10; y = 640 + (i * 53) % 200
            c.drawRect(skia.Rect(x, y, x + 50, y + 50), P(hexc('#ffd890', 0.85)))
            c.drawCircle(x + 25, y + 25, 60, P(hexc('#ffb060', 0.15), blur=20, blend='add'))
        for k in range(4):  # little sky lanterns rising
            x = 700 + k * 170
            y = 900 - (t * 80 + k * 150) % 800
            c.drawRoundRect(skia.Rect(x - 20, y - 30, x + 20, y + 30), 10, 10, P(hexc('#ffb060')))
            c.drawCircle(x, y, 50, P(hexc('#ff9040', 0.3), blur=20, blend='add'))
        def figs():
            draw_figure(c, 'itachi_y', 900, 1080, 0.44, t=t, outfit='uchiha_adult', back=True)
            draw_figure(c, SC, 1040, 1080, 0.33, head_scale=KH, t=t, back=True)
        lit(c, figs, [], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.4), hexc('#000010', 0.4)]))
    vignette(c, 0.7)

# ================================================================ NARUTO'S LIST & KURAMA
def list_shot(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 300, 1300, [hexc('#4a3420'), hexc('#120a06')])))
        memory_panel(c, 960, 230, 0.42 * ease_out(seg(t, 0.4, 1.2)) + 0.01, 'jiraiya', t, rot=-4, expr='grin')
        memory_panel(c, 960 - 0 + 120 * (1 - ease_out(seg(t, 1.6, 2.4))), 520, 0.4 * ease_out(seg(t, 1.6, 2.4)) + 0.01, 'neji', t, rot=5)
        def draw():
            draw_bust(c, NC, 960, 880, 0.95, t=t, expr='sad', sad=0.8, blink=0, look=(0, -8), tears=ease(seg(t, 1.5, 4.0)))
        lit(c, draw, [side_light('#ffcf90', 0.3, True)])
        particles(c, t, 40, '#ffe0b0', 7, (0, 0, W, H), 30, (1, 2.5), 0.5, None)
    vignette(c, 0.7)

def kurama_shot(c, t, d):
    with Cam(c, 1.0 + 0.1 * ease(t / d), 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#0a0604'), hexc('#20140a')])))
        c.drawRect(skia.Rect(-W, 800, 2 * W, 2 * H), P(shader=lin(0, 800, 0, H, [hexc('#2a1a10'), hexc('#120a06')])))
        a = ease(seg(t, 0.2, 1.5))
        c.saveLayer(None, P(alpha=a))
        draw_kurama(c, 960, 430, 0.75, t, eye_glow=1.0, grin=0.0)
        c.restore()
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#000000', 0.35)))
        for i in range(-1, 14):
            x = 80 + i * 140
            c.drawRect(skia.Rect(x, -100, x + 46, 800), P(shader=lin(x, 0, x + 46, 0, [hexc('#2a1c10'), hexc('#7a5a3a'), hexc('#2a1c10')])))
        c.save(); c.translate(983, 380)
        c.drawRect(skia.Rect(-55, -140, 55, 140), P(hexc('#f0e6c8')))
        for k in range(7):
            c.drawLine(-28, -110 + k * 36, 28, -100 + k * 36, P(hexc('#2a1a12'), stroke=6))
        c.restore()
        particles(c, t, 40, '#ff8a30', 8, (0, 0, W, H), 40, (1, 3), 0.5)
    vignette(c, 0.85)

def kurama2(c, t, d):
    with Cam(c, 1.05, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#1a0e06'), hexc('#2a1a0a')])))
        c.saveLayer(None, P(alpha=0.8))
        draw_kurama(c, 960, 250, 0.6, t, eye_glow=1.0, grin=0.3)
        c.restore()
        for i in range(-1, 14):
            x = 80 + i * 140
            c.drawRect(skia.Rect(x, -100, x + 46, 760), P(shader=lin(x, 0, x + 46, 0, [hexc('#2a1c10'), hexc('#7a5a3a'), hexc('#2a1c10')])))
        def draw():
            draw_bust(c, NC, 960, 760, 1.05, t=t, expr='grin', blink=0, look=(0, -8))
        lit(c, draw, [side_light('#ff9a40', 0.35, False), under_light('#ff8a30', 0.2)])
    vignette(c, 0.8)

# ================================================================ RAIN / NAGATO
def rain_shot(c, t, d):
    with Cam(c, 1.0 + 0.05 * t, -30 * t / d, 0, 0, 0, t):
        amegakure(c, t, -60 * t / d)
        def kids():
            draw_figure(c, NC, 900, 560, 0.24, head_scale=0.85, t=t, wind=0.5, head_kw=dict(blink=0))
            draw_figure(c, SC, 1020, 560, 0.24, head_scale=0.85, t=t, wind=0.5, head_kw=dict(blink=0))
        c.drawRect(skia.Rect(820, 560, 1100, 1100), P(hexc('#141820')))
        lit(c, kids, [], shadow=lin(0, 0, 0, H, [hexc('#0a0c10', 0.35), hexc('#0a0c10', 0.35)]))
        rain(c, t, 700, 6, alpha=0.35, seed=4)
    vignette(c, 0.8)

def nagato_shot(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#2a3140'), hexc('#4a5566')])
        clouds(c, t, (80, 88, 104), 0.6, 25)
        def draw():
            draw_bust(c, 'nagato', 960, 600, 1.4, t=t, outfit='robe', expr='sad' if t < 2.5 else 'neutral', glow=0.6, blink=0, look=(0, 4), sad=0.6)
        lit(c, draw, [side_light('#c0c8ff', 0.25, True)], shadow=dark_top(0.35))
        # Naruto's small hand reaching in from the bottom (warm light)
        k = ease(seg(t, 1.5, 3.5))
        c.save(); c.translate(960, 1180 - 200 * k)
        c.drawRoundRect(skia.Rect(-60, -40, 60, 200), 30, 30, P(hexc('#f47b20')))
        c.drawOval(skia.Rect(-55, -110, 55, 10), P(OUT, stroke=8)); c.drawOval(skia.Rect(-55, -110, 55, 10), P(SKIN['tan'][0]))
        c.restore()
        glow_orb(c, 960, 1100 - 200 * k, 80 * k, '#ffd890', 0.6 * k)
        rain(c, t, 350, 6, alpha=0.3 * (1 - k * 0.7))
        light_rays(c, 960, -100, t, '#fff0c8', 10, 0.12 * k, 1400, 0.6)
    vignette(c, 0.8)

# ================================================================ THE ENEMY NOTICES
def notice(c, t, d):
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, 0, 4 * seg(t, 0.6, 1.0), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#06040a')))
        time_spiral(c, 960, 540, 450, t, '#9ad8ff', 0.8, crack=ease(seg(t, 0.4, 1.4)))
    if t < 1.0 and t > 0.5:
        r = rng_for(int(t * 60))
        for i in range(8):
            y = r.uniform(0, H); h = r.uniform(10, 50)
            c.drawRect(skia.Rect(0, y, W, y + h), P(hexc('#ff2040' if i % 2 else '#40c0ff', 0.35), blend='add'))
    vignette(c, 0.8)

def madara_shot(c, t, d):
    with Cam(c, 1.0 + 0.1 * ease(t / d), 0, -60 * ease(t / d), 0, 0, t):
        gedo_cave(c, t, glow=seg(t, 1.5, 2.5))
        def m():
            draw_bust(c, 'madara_old', 960, 760, 0.95, t=t, expr='neutral' if t < 2.8 else 'smirk', blink=1 if t < 1.6 else 0, glow=seg(t, 1.6, 2.2), wind=0.2)
        lit(c, m, [side_light('#b8a8ff', 0.25 + 0.3 * seg(t, 1.6, 2.2), True)], shadow=dark_top(0.4))
        for sd in (-1, 1):  # tubes from the statue
            p = skia.Path(); p.moveTo(960 + sd * 100, 900); p.cubicTo(960 + sd * 300, 1000, 960 + sd * 500, 600, 960 + sd * 420, 400)
            c.drawPath(p, P(hexc('#4a3a5a'), stroke=14))
    flash(c, 0.4 * (1 - seg(t, 1.6, 1.9)) * (t > 1.6), '#b8a8ff')
    vignette(c, 0.85)

def obito_shot(c, t, d):
    with Cam(c, 1.2 - 0.1 * ease_out(t / d), 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#08040a')))
        kamui(c, 960, 560, 600, t, 0.4)
        def draw():
            draw_bust(c, 'obito', 960, 600, 1.4, t=t, mask_mode='tobi_mask', glow=1)
        lit(c, draw, [side_light('#ff5030', 0.25, True)], shadow=dark_top(0.3))
    vignette(c, 0.85)

def obito2(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        training_ground(c, t)
        def figs():
            draw_figure(c, NC, 900, 1000, 0.33, head_scale=KH, t=t, arm=0.8, head_kw=dict(blink=0, expr='serious', angry=0.5))
            draw_figure(c, SC, 1030, 1000, 0.33, head_scale=KH, t=t, arm=0.8, head_kw=dict(blink=0, expr='serious', etype='sharingan2', glow=1))
        lit(c, figs, [side_light('#a8c0ff', 0.25, True)])
        # Obito watching from the treetop, one red eye
        c.saveLayer(None, None)
        draw_figure(c, 'obito', 1180, 520, 0.24, t=t, facing=-1, head_kw=dict(blink=0, mask_mode='tobi_mask'))
        c.restore()
        glow_orb(c, 1180 - 0.24 * 46, 520 - 0.24 * 860, 14, '#ff2020', 0.9)
        for k in range(4):  # chakra hand-sign sparks
            a_ = t * 4 + k * 1.57
            glow_orb(c, 965 + math.cos(a_) * 120, 760 + math.sin(a_) * 40, 10, '#9ad8ff', 0.8)
    vignette(c, 0.85)

# ================================================================ BATTLE
def fight(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        valley_of_end(c, t, 0)
        def figs():
            draw_figure(c, 'obito', 960, 820, 0.34, t=t, head_kw=dict(blink=0, mask_mode='tobi_mask'))
            draw_figure(c, NC, 860, 1100, 0.42, head_scale=0.85, t=t, back=True, wind=0.6)
            draw_figure(c, SC, 1060, 1100, 0.42, head_scale=0.85, t=t, back=True, wind=0.6)
        lit(c, figs, [side_light('#c0d0ff', 0.2, True)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.2), hexc('#000010', 0.45)]))
    vignette(c, 0.8)

def fight2(c, t, d):
    with Cam(c, 1.0, 0, 0, 0, 4 + 6 * seg(t, 0.4, 0.6), t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0618', 0.4)))
        kamui(c, 960, 560, 220 + 40 * math.sin(t * 6), t, 0.9)
        c.saveLayer(None, P(alpha=0.45))  # intangible Obito
        draw_figure(c, 'obito', 960, 900, 0.5, t=t, head_kw=dict(blink=0, mask_mode='tobi_mask'))
        c.restore()
        k1 = ease_in(seg(t, 0.2, 0.9)); k2 = ease_in(seg(t, 1.4, 2.1))
        chidori(c, 500 + 900 * k1, 620, 70, t)
        rasengan(c, 1420 - 900 * k2, 500, 70 * (1 - 0.6 * seg(t, 2.0, 2.6)), t)
        motion_lines(c, t, 0, '#c0d8ff', 40, 0.3)
    vignette(c, 0.8)

def fight3(c, t, d):
    k = ease(seg(t, 0.2, 1.6))
    with Cam(c, 1.0 + 0.1 * k, 0, 0, 0, 3 + 10 * k * (1 - seg(t, 2.0, 4.0)), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 600, 1300, [hexc('#ff8a20'), hexc('#6a1a04'), hexc('#140402')], [0, 0.5, 1])))
        c.saveLayer(None, P(alpha=0.5 * k))
        draw_kurama(c, 960, 260, 0.7, t, eye_glow=1, grin=1)
        c.restore()
        flame_aura(c, (960, 1250), t, '#ff8a10', '#ffe070', 1.8, 26, 1000, 750, seed=2, a=0.9 * k)
        def draw():
            draw_bust(c, NC, 960, 680, 1.25, t=t, expr='shout', etype='fox', glow=k, blink=0, angry=1, fox_marks=True, wind=1)
        lit(c, draw, [under_light('#ffb030', 0.45 * k), side_light('#ff7010', 0.3, True)])
        speed_lines(c, 960, 600, t, '#fff0c0', 70, 0.35 * k)
    flash(c, 0.7 * (1 - seg(t, 0.2, 0.6)) * (t > 0.2), '#ffd080')
    vignette(c, 0.7)

def twist(c, t, d):
    crack = ease(seg(t, 0.2, 1.6))
    with Cam(c, 1.1 + 0.06 * t / d, 0, 0, 0, 2 * seg(t, 0.2, 0.4), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 500, 1300, [hexc('#3a2a40'), hexc('#0a0610')])))
        def draw():
            draw_bust(c, 'obito', 960, 600, 1.4, t=t, mask_mode='tobi_mask', crack=crack, expr='smirk' if t > 1.8 else 'neutral', blink=0, glow=0.5)
        lit(c, draw, [side_light('#ffb080', 0.3, True)], shadow=dark_top(0.3))
    vignette(c, 0.8)

def twist2(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 2, t):
        battlefield(c, t, 0, 'dark')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ffffff', 0.15), blend='overlay'))
        k = ease(seg(t, 0.5, 4.0))
        kamui(c, 960, 480, 250 + 150 * k, t, 0.95)
        for nm, sx in (('naruto', -1), ('sasuke_a', 1)):  # adults pulled into the vortex
            c.save(); c.translate(960 + sx * 260 * (1 - k), 900 - 380 * k); c.scale(1 - 0.8 * k, 1 - 0.8 * k); c.rotate(sx * 200 * k)
            c.saveLayer(None, P(alpha=1 - k * 0.6))
            draw_figure(c, nm, 0, 0, 0.4, t=t, outfit='naruto_jacket' if nm == 'naruto' else 'sasuke', head_kw=dict(blink=1, etype=None))
            c.restore(); c.restore()
        def ob():
            draw_figure(c, 'obito', 960, 1100, 0.5, t=t, pose='kneel', head_kw=dict(blink=0, expr='smirk'))
        lit(c, ob, [side_light('#b08aff', 0.35, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.3), hexc('#000000', 0.3)]))
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#704a30', 0.18), blend='multiply'))
    vignette(c, 0.85, '#1a0a04')

def final(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        gedo_cave(c, t, 1.0)
        draw_bust(c, 'madara_old', 960, 640, 0.42, t=t, expr='shout', glow=1, blink=0)
        def figs():
            draw_figure(c, 'obito', 960, 1080, 0.46, t=t, back=True)
            draw_figure(c, NC, 820, 1090, 0.33, head_scale=0.85, t=t, back=True)
            draw_figure(c, SC, 1100, 1090, 0.33, head_scale=0.85, t=t, back=True)
        lit(c, figs, [], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.55), hexc('#000000', 0.55)]))
    vignette(c, 0.85)

def final2(c, t, d):
    e = ease_out(seg(t, 0.1, 1.6))
    with Cam(c, 1.0, 0, 0, 0, 14 * (1 - seg(t, 0.1, 2.0)), t):
        gedo_cave(c, t, 1.0)
        c.saveLayer(None, P(alpha=1 - seg(t, 0.2, 1.2)))
        draw_bust(c, 'madara_old', 960, 760, 0.6, t=t, expr='shout', glow=1, blink=0)
        c.restore()
        dust_burst(c, 960, 800, seg(t, 0.2, 2.5), 1.3, (120, 110, 130))
        glow_orb(c, 960, 640, 150 + 900 * e, '#e0d8ff', 1 - e * 0.5)
        rasengan(c, 800, 640, 90 * (1 - e), t)
        chidori(c, 1120, 640, 90 * (1 - e) + 1, t)
        shockwave(c, 960, 640, 100 + 1800 * e, 1 - e, '#ffffff', 40)
    flash(c, 0.9 * (1 - seg(t, 0.1, 0.4)))
    vignette(c, 0.75)

# ================================================================ KAGUYA
def kaguya_shot(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 0, t):
        moon_surface(c, t)
        def draw():
            draw_bust(c, 'kaguya', 960, 600, 1.35, t=t, expr='neutral', blink=1 if t < 1.8 else 0, glow=seg(t, 2.6, 3.4), wind=0.3)
        lit(c, draw, [side_light('#8ac0ff', 0.3, True)], shadow=dark_top(0.3))
        if t > 2.6:
            glow_orb(c, 960, 600 - 1.35 * 61, 30 + 50 * seg(t, 2.6, 3.4), '#ff2020', 0.8)
    vignette(c, 0.85)

def kaguya2(c, t, d):
    with Cam(c, 1.3 - 0.15 * ease_out(t / d), 0, 0, 0, 3, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#040208')))
        def draw():
            c.save(); c.translate(960, 900); c.scale(5.5, 5.5)
            draw_head(c, 'kaguya', t=t, expr='neutral', blink=0, glow=1)
            c.restore()
        lit(c, draw, [], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.4), hexc('#000000', 0.0), hexc('#000000', 0.6)], [0, 0.4, 1]))
        speed_lines(c, 960, 560, t, '#ff3030', 50, 0.3)
    flash(c, 0.8 * (1 - seg(t, 0.0, 0.3)), '#ff2020')
    vignette(c, 0.8)

def outro(c, t, d):
    with Cam(c, 1.0 + 0.06 * ease(t / d), 0, 0, 0, 0, t):
        hokage_head_top(c, t, 'dusk')
        def kids():
            draw_figure(c, NC, 900, 830, 0.36, head_scale=KH, t=t, back=True, wind=0.4)
            draw_figure(c, SC, 1020, 830, 0.36, head_scale=KH, t=t, back=True, wind=0.4)
        lit(c, kids, [], shadow=lin(0, 0, 0, H, [hexc('#1a0a08', 0.55), hexc('#1a0a08', 0.55)]))
        particles(c, t, 40, '#fff0c8', 31, (0, 0, W, H), 20, (1, 2.5), 0.5)
    vignette(c, 0.7)
    flash(c, ease(seg(t, d - 1.0, d)), '#000000')

SHOTS = {
    'hook': (hook, 'cut'), 'hook2': (hook2, 'flash'), 'hook3': (hook3, 'flash'),
    'wake_n': (wake_n, 'fade'), 'wake_n2': (wake_n2, 'fade'), 'wake_s': (wake_s, 'fade'), 'wake_s2': (wake_s2, 'cut'),
    'meet': (meet, 'fade'), 'meet2': (meet2, 'cut'), 'weak': (weak, 'fade'), 'weak2': (weak2, 'cut'), 'train': (train, 'fade'),
    'train2': (train2, 'cut'), 'sharingan': (sharingan_shot, 'flash'), 'itachi': (itachi, 'fade'), 'itachi2': (itachi2, 'cut'),
    'itachi3': (itachi3, 'cut'), 'shisui': (shisui, 'fade'), 'family': (family, 'fade'), 'list': (list_shot, 'fade'),
    'kurama': (kurama_shot, 'fade'), 'kurama2': (kurama2, 'cut'), 'rain': (rain_shot, 'fade'), 'nagato': (nagato_shot, 'cut'),
    'notice': (notice, 'flash'), 'madara': (madara_shot, 'cut'), 'obito': (obito_shot, 'flash'), 'obito2': (obito2, 'fade'),
    'fight': (fight, 'fade'), 'fight2': (fight2, 'cut'), 'fight3': (fight3, 'flash'), 'twist': (twist, 'cut'),
    'twist2': (twist2, 'fade'), 'final': (final, 'fade'), 'final2': (final2, 'flash'), 'kaguya': (kaguya_shot, 'fade'),
    'kaguya2': (kaguya2, 'flash'), 'outro': (outro, 'fade'),
}

def focus(shot, t, d):
    from vertical import pan
    if shot == 'hook3':
        return 600 if t < d * 0.5 else 1320
    if shot == 'wake_n':
        return 960 if t < d * 0.6 else pan(960, 1400, t, d, d * 0.6, d)
    if shot == 'wake_s2':
        return pan(820, 1300, t, d, 1.8, 3.0)
    if shot == 'meet2':
        return pan(800, 1120, t, d, 0.5, 1.6) if t < 2.0 else 960
    if shot == 'weak2':
        return 960 if t < 2.0 else pan(960, 1180, t, d, 2.0, 3.0)
    if shot == 'train2' and t >= 2.3:
        return 980
    if shot == 'itachi':
        return 980
    if shot == 'shisui':
        return pan(720, 1180, t, d, 0.3, 1.8)
    if shot == 'obito2':
        return pan(960, 1180, t, d, 2.0, 3.2)
    if shot == 'fight2':
        return pan(700, 1200, t, d, 0.0, 2.2)
    return 960
