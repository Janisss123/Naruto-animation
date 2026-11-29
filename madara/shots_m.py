"""Shots for 'What If Madara Became Naruto's Sensei?' — composed for 9:16 (world 1920x1080, vertical window centred by focus())."""
import math, os, sys
import skia
here = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(here, '..', 'uchiha'))
sys.path.append(os.path.join(here, '..', 'reborn'))
from gfx import *
from fx import *
from chars import *
from shots import Cam, lit, side_light, under_light, dark_top, lightning_flash_at
from fx_u import susanoo, kurama_full, valley_of_end, big_crow, uchiha_fan
from shots_r import gedo_cave, training_ground, kamui, memory_panel, hokage_head_top

TITLE = ('WHAT IF MADARA', 'BECAME', "NARUTO'S SENSEI?")
NC, NT, MO, MY = 'naruto_c', 'naruto_t', 'madara_old', 'madara'
KH = 0.95

# ---------------------------------------------------------------- helpers
def snow(c, t, n=220, seed=3, alpha=0.8):
    r = rng_for(seed)
    for i in range(n):
        x = (r.uniform(0, W) + math.sin(t * 0.7 + i) * 40 + t * 30) % W
        y = (r.uniform(0, H) + t * r.uniform(40, 110)) % H
        c.drawCircle(x, y, r.uniform(1.5, 4.5), P(hexc('#ffffff', alpha * r.uniform(0.4, 1))))

def hidden_valley(c, t):
    sky(c, [hexc('#03050c'), hexc('#0e1630'), hexc('#1e2a48')])
    stars(c, 11, 220, 0.9, t)
    moon(c, 960, 210, 130, ga=0.6)
    for sd in (-1, 1):  # cliffs
        c.drawPath(smooth([(960 + sd * 1100, 1100), (960 + sd * 1100, 0), (960 + sd * 420, 120), (960 + sd * 330, 600), (960 + sd * 380, 1100)], True, 0.25), P(hexc('#0c0e18')))
    c.drawRect(skia.Rect(820, 260, 1100, 900), P(shader=lin(0, 260, 0, 900, [hexc('#a8c0e8'), hexc('#5a78a8')])))
    for k in range(10):
        xx = 830 + k * 28; yy = (t * 800 + k * 151) % 640 + 260
        c.drawLine(xx, yy, xx, yy + 110, P(hexc('#ffffff', 0.5), stroke=5))
    c.drawRect(skia.Rect(-W, 880, 2 * W, 2 * H), P(shader=lin(0, 880, 0, H, [hexc('#3a5a8a'), hexc('#12203a')])))
    for k in range(6):
        c.drawLine(-100, 900 + k * 30 + math.sin(t + k) * 4, W + 100, 900 + k * 30, P(hexc('#ffffff', 0.06), stroke=3))
    fog(c, t, (200, 210, 240), 0.25, 900, 30)

def campfire(c, x, y, t, s=1.0):
    for k in range(5):
        c.drawLine(x - 70 * s + k * 30 * s, y + 10, x + 70 * s - k * 30 * s, y - 15 * s, P(hexc('#3a2414'), stroke=14 * s))
    flame_aura(c, (x, y), t, '#ff7a20', '#ffe070', 0.55 * s, 10, 200 * s, 120 * s, seed=4, a=1.0)
    glow_orb(c, x, y - 40 * s, 140 * s, '#ff9a40', 0.6)

def tsukuyomi_moon(c, x, y, r, t, a=1.0):
    c.drawCircle(x, y, r * 2.2, P(shader=rad(x, y, r * 2.2, [hexc('#ff2020', 0.4 * a), hexc('#ff2020', 0)])))
    c.drawCircle(x, y, r, P(shader=rad(x - r * 0.2, y - r * 0.2, r * 1.2, [hexc('#ff5a4a', a), hexc('#c0101a', a), hexc('#5a0008', a)])))
    for k in range(1, 5):
        c.drawCircle(x, y, r * k / 4.6, P(hexc('#2a0004', 0.85 * a), stroke=r * 0.025))
    for k in range(9):
        ang = t * 0.4 + k * 2 * math.pi / 9
        rr = r * (1 + (k % 3)) / 4.6 * 1.0
        c.drawCircle(x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * 0.05, P(hexc('#1a0002', a)))
    c.drawCircle(x, y, r * 0.06, P(hexc('#1a0002', a)))

def god_tree_roots(c, t, a=1.0):
    for k in range(9):
        x0 = -200 + k * 290
        p = skia.Path(); p.moveTo(x0, 1200)
        p.cubicTo(x0 + 120, 900, x0 - 100 + 60 * math.sin(t + k), 650, x0 + 80, 420 - (k % 3) * 80)
        c.drawPath(p, P(hexc('#5a3a2a', a), stroke=60 - (k % 3) * 10))
        c.drawPath(p, P(hexc('#8a6a4a', 0.5 * a), stroke=10))

def gunbai(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawRect(skia.Rect(-12, 0, 12, 360), P(hexc('#3a2414')))
    fan = smooth([(-150, -20), (-140, -230), (0, -300), (140, -230), (150, -20), (0, 20)], True, 0.35)
    c.drawPath(fan, P(OUT, stroke=10)); c.drawPath(fan, P(hexc('#e8e4d8')))
    for k in range(3):
        c.drawCircle(-60 + k * 60, -150, 30, P(hexc('#2a2a34'), stroke=6))
    c.restore()

def clone_crowd(c, t, n=40, seed=7, y0=900, scale=0.22, teen=True):
    r = rng_for(seed)
    items = sorted([(r.uniform(y0 - 60, y0 + 120), r.uniform(-100, W + 100), i) for i in range(n)])
    for yy, x, i in items:
        s = scale * (0.8 + (yy - y0 + 60) / 400)
        bob = abs(math.sin(t * 8 + i)) * 10
        draw_figure(c, NT if teen else NC, x, yy - bob, s, t=t + i, arm=0.6 + 0.4 * math.sin(t * 5 + i),
                    head_kw=dict(blink=0, expr='shout'), head_scale=0.75 if teen else KH)

# ================================================================ HOOK
def hook(c, t, d):
    with Cam(c, 1.0 + 0.07 * t / d, 0, 0, 0, 2, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#160014'), hexc('#3a0612'), hexc('#5a1808')])))
        def draw():
            draw_bust(c, MO, 960, 300, 0.95, t=t, expr='smirk', glow=1, blink=0 if t > 0.4 else 1, wind=0.5)
        lit(c, draw, [side_light('#9a80ff', 0.35, True)], shadow=dark_top(0.35))
        flame_aura(c, (960, 1250), t, '#ff8a10', '#ffe070', 1.3, 20, 700, 600, seed=3, a=0.8)
        def nar():
            draw_bust(c, NC, 960, 830, 0.75, t=t, expr='serious', etype='fox', glow=ease(seg(t, 0.8, 1.4)), angry=0.6, blink=0, look=(0, -6))
        lit(c, nar, [under_light('#ff8a20', 0.4)])
        c.drawLine(560, 540, 1360, 540, P(hexc('#ffffff', 0.6), stroke=6, blur=4, blend='add'))
    flash(c, 0.8 * (1 - seg(t, 0.0, 0.35)), '#ffffff')
    vignette(c, 0.8)

def hook2(c, t, d):
    e = ease_in(seg(t, 0.3, 1.8))
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 4 + 12 * seg(t, 1.7, 1.9) * (1 - seg(t, 1.9, 3.2)), t):
        battlefield(c, t, 0, 'dark', 820)
        susanoo(c, 700 + 180 * e, 1300, 0.8, t, col='#3a5aff', edge='#c0d8ff', wings=True)
        susanoo(c, 1220 - 180 * e, 1300, 0.8, t, fox=True)
        if t > 1.8:
            k = seg(t, 1.8, 3.6)
            glow_orb(c, 960, 560, 200 + 700 * k, '#ffffff', 1 - k * 0.6)
            shockwave(c, 960, 560, 100 + 1800 * k, 1 - k, '#ffffff', 40)
    flash(c, 0.9 * (1 - seg(t, 1.8, 2.2)) * (t > 1.8))
    vignette(c, 0.8)

# ================================================================ MADARA SURVIVES
def cave(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 0, t):
        gedo_cave(c, t, 0.8)
        def m():
            draw_bust(c, MO, 960, 760, 0.95, t=t, expr='neutral', blink=None, glow=0.6, wind=0.2)
        lit(c, m, [side_light('#b8a8ff', 0.3, True)], shadow=dark_top(0.4))
        for sd in (-1, 1):
            p = skia.Path(); p.moveTo(960 + sd * 100, 900); p.cubicTo(960 + sd * 300, 1000, 960 + sd * 500, 600, 960 + sd * 420, 400)
            c.drawPath(p, P(hexc('#4a3a5a'), stroke=14))
    vignette(c, 0.85)

def cave2(c, t, d):
    with Cam(c, 1.08 - 0.06 * ease(t / d), 0, 0, 0, 0, t):
        konoha(c, t, 0, 'night')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#2a1a40', 0.35)))
        # rinnegan ripple overlay (his gaze)
        for k in range(5):
            rr = 150 + ((t * 120 + k * 160) % 800)
            c.drawCircle(960, 540, rr, P(hexc('#b8a8ff', 0.25 * (1 - rr / 950)), stroke=8, blend='add'))
        crows(c, t, 10, 5, (0, 0, W, H * 0.5), 40)
        c.saveLayer(None, P(alpha=0.35))
        c.save(); c.translate(960, 380); c.scale(3.0, 3.0)
        draw_head(c, MO, t=t, blink=0, glow=1)
        c.restore(); c.restore()
    vignette(c, 0.85)

def find(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        training_ground(c, t)
        c.drawRect(skia.Rect(-W, 880, 2 * W, 2 * H), P(shader=lin(0, 880, 0, H, [hexc('#c8d0e0'), hexc('#7a8498')])))
        hit = (t * 2.2) % 1
        def kid():
            draw_figure(c, NC, 900, 1000, 0.42, head_scale=KH, t=t, arm=1 if hit < 0.3 else 0.3, head_kw=dict(blink=0, expr='shout' if hit < 0.3 else 'serious', angry=0.6))
        lit(c, kid, [side_light('#a8c0ff', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.2), hexc('#000010', 0.2)]))
        if hit < 0.15:
            shockwave(c, 1050, 760, 30 + 200 * hit / 0.15, 1 - hit / 0.15, '#ffffff', 6)
        snow(c, t)
    vignette(c, 0.8)

def find2(c, t, d):
    with Cam(c, 1.15 + 0.06 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0a14')))
        draw_figure(c, NC, 960, 1400, 0.9, head_scale=KH, t=t, head_kw=dict(blink=0, expr='serious', look=(0, 8)))
        c.save(); c.translate(960, 760); c.rotate(t * 90)
        sp = skia.Path()
        for k in range(120):
            a_ = k / 119 * 6 * math.pi; r_ = 6 + k / 119 * 130
            (sp.moveTo if k == 0 else sp.lineTo)(math.cos(a_) * r_, math.sin(a_) * r_)
        c.drawPath(sp, P(hexc('#ffb040', 0.9), stroke=8, blur=3, blend='add'))
        c.restore()
        glow_orb(c, 960, 760, 160, '#ff8a20', 0.6)
        draw_kurama(c, 960, 380, 0.45, t, eye_glow=1, grin=0, only_eyes=True)
    vignette(c, 0.85)

def find3(c, t, d):
    with Cam(c, 1.0 + 0.08 * ease(t / d), 0, 0, 0, 0, t):
        training_ground(c, t)
        c.drawRect(skia.Rect(-W, 880, 2 * W, 2 * H), P(shader=lin(0, 880, 0, H, [hexc('#c8d0e0'), hexc('#7a8498')])))
        def m():
            draw_figure(c, MO, 960, 1000, 0.55, t=t, outfit='robe', wind=0.4, head_kw=dict(blink=0, glow=1, expr='smirk' if t > 2.4 else 'neutral'))
        lit(c, m, [side_light('#b8a8ff', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.45), hexc('#000010', 0.45)]))
        snow(c, t, seed=5)
    vignette(c, 0.85)

def offer(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        training_ground(c, t)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#000010', 0.35)))
        def draw():
            draw_bust(c, MO, 960, 300, 0.85, t=t, expr='smirk', glow=0.6, blink=0, look=(0, 6))
            c.save(); c.translate(1050, 560 + 30 * (1 - ease(seg(t, 0.2, 1.4))))
            c.drawRoundRect(skia.Rect(-50, -150, 50, 40), 30, 30, P(hexc('#f2f0f6')))
            c.drawOval(skia.Rect(-55, 20, 55, 110), P(OUT, stroke=7)); c.drawOval(skia.Rect(-55, 20, 55, 110), P(SKIN['pale'][0]))
            c.restore()
            draw_bust(c, NC, 900, 860, 0.8, t=t, expr='neutral', blink=0, look=(4, -9), sad=0.4 * (1 - seg(t, 1.5, 3)))
        lit(c, draw, [side_light('#b8a8ff', 0.3, True)])
        snow(c, t, 120, seed=9, alpha=0.6)
    vignette(c, 0.8)

# ================================================================ TRAINING
def train(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        hidden_valley(c, t)
        def figs():
            draw_figure(c, MO, 1060, 880, 0.36, t=t, outfit='robe', head_kw=dict(blink=None, expr='neutral'))
            kick = (t * 1.5) % 1
            draw_figure(c, NC, 880, 920, 0.34, head_scale=KH, t=t, arm=1 if kick < 0.5 else 0, head_kw=dict(blink=0, expr='shout', angry=0.5))
        lit(c, figs, [side_light('#a8c0ff', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.25), hexc('#000010', 0.25)]))
    vignette(c, 0.8)

def train2(c, t, d):
    with Cam(c, 1.05, 0, 0, 0, 0, t):
        if t < 2.2:   # standing on water
            hidden_valley(c, t)
            def k1():
                draw_figure(c, NC, 960, 960, 0.4, head_scale=KH, t=t, head_kw=dict(blink=0, expr='serious', angry=0.4))
            lit(c, k1, [under_light('#80c0ff', 0.3)])
            for k in range(3):
                rr = 60 + ((t * 120 + k * 60) % 200)
                c.drawOval(skia.Rect(960 - rr, 960 - rr * 0.2, 960 + rr, 960 + rr * 0.2), P(hexc('#bfe6ff', 0.6 * (1 - rr / 260)), stroke=4, blend='add'))
            glow_orb(c, 960, 960, 50, '#80c0ff', 0.5)
        elif t < 4.3:  # punching log
            tt = t - 2.2
            training_ground(c, t)
            c.drawRect(skia.Rect(990, 520, 1110, 900), P(shader=lin(990, 0, 1110, 0, [hexc('#3a2414'), hexc('#7a5434'), hexc('#3a2414')])))
            def k2():
                draw_bust(c, NC, 860, 620, 1.0, t=t, expr='shout', angry=0.9, blink=0, look=(6, 0), sad=0.2)
            lit(c, k2, [side_light('#a8c0ff', 0.25, True)])
            hit = (tt * 3) % 1
            fx_ = 960 + 60 * (1 - hit)
            c.drawOval(skia.Rect(fx_ - 50, 820, fx_ + 50, 900), P(OUT, stroke=7)); c.drawOval(skia.Rect(fx_ - 50, 820, fx_ + 50, 900), P(SKIN['tan'][0]))
            c.drawLine(fx_ + 20, 835, fx_ + 40, 880, P(hexc('#b00010'), stroke=6))
            if hit > 0.85:
                shockwave(c, 1000, 860, 40 + 300 * (hit - 0.85) / 0.15, 1, '#ffffff', 8)
        else:          # clones by the hundred
            training_ground(c, t)
            clone_crowd(c, t, 45, 3, 880, 0.2, teen=False)
            tt = t - 4.3
            for i in range(5):
                pk = seg(tt, i * 0.3, 0.3 + i * 0.3)
                if 0 < pk < 1:
                    smoke(c, 0, 800 + i * 90, 800, 120 * pk + 40, (230, 230, 240), 0.8 * (1 - pk), 40 + i)
    vignette(c, 0.8)

def laugh(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        hidden_valley(c, t)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#000010', 0.4)))
        campfire(c, 960, 1000, t, 1.0)
        def figs():
            if t < d * 0.45:
                draw_bust(c, NC, 960, 600, 1.15, t=t, expr='grin', blink=None, look=(0, 0), wind=0.2)
            else:
                draw_bust(c, MO, 960, 600, 1.1, t=t, expr='grin' if t > d * 0.65 else 'smirk', blink=None, look=(-4, 4), etype='normal')
        lit(c, figs, [under_light('#ff9a40', 0.45), side_light('#ff9a40', 0.25, True)], shadow=dark_top(0.35))
        particles(c, t, 40, '#ffb060', 21, (700, 500, 1220, 1000), 120, (1.5, 3))
    vignette(c, 0.75)

# ================================================================ KURAMA
def kurama(c, t, d):
    with Cam(c, 1.0 + 0.1 * ease(t / d), 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#0a0604'), hexc('#20140a')])))
        c.drawRect(skia.Rect(-W, 800, 2 * W, 2 * H), P(shader=lin(0, 800, 0, H, [hexc('#2a1a10'), hexc('#120a06')])))
        draw_kurama(c, 960, 330, 0.7, t, eye_glow=1.0, grin=0.8)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#000000', 0.3)))
        for i in range(-1, 14):
            x = 80 + i * 140
            c.drawRect(skia.Rect(x, -100, x + 46, 780), P(shader=lin(x, 0, x + 46, 0, [hexc('#2a1c10'), hexc('#7a5a3a'), hexc('#2a1c10')])))
        def figs():
            draw_figure(c, MO, 1040, 1060, 0.42, t=t, outfit='robe', back=True)
            draw_figure(c, NC, 880, 1060, 0.33, head_scale=KH, t=t, back=True)
        lit(c, figs, [side_light('#ff8a30', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.35), hexc('#000000', 0.35)]))
        glow_orb(c, 1040 - 0.42 * 40, 1060 - 0.42 * 860, 18, '#b8a8ff', 0.7)
    vignette(c, 0.85)

def kurama2(c, t, d):
    k = ease(seg(t, 0.2, 1.6))
    with Cam(c, 1.0 + 0.08 * k, 0, 0, 0, 3 + 6 * k * (1 - seg(t, 2.0, 4.0)), t):
        hidden_valley(c, t)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ff7a10', 0.15 * k), blend='add'))
        c.saveLayer(None, P(alpha=0.35 * k))
        draw_kurama(c, 960, 250, 0.55, t, eye_glow=1, grin=0.6)
        c.restore()
        flame_aura(c, (960, 1100), t, '#ff8a10', '#ffe070', 1.4, 24, 800, 520, seed=2, a=0.95 * k)
        def kid():
            draw_figure(c, NC, 960, 1060, 0.5, head_scale=KH, t=t, wind=1, head_kw=dict(blink=0, expr='grin', etype='sage_fox', glow=k, fox_marks=True))
        lit(c, kid, [under_light('#ffb030', 0.5 * k)])
        particles(c, t, 70, '#ffd060', 5, (0, 0, W, H), 160, (2, 4))
    flash(c, 0.6 * (1 - seg(t, 0.2, 0.6)) * (t > 0.2), '#ffd080')
    vignette(c, 0.75)

# ================================================================ THE WORLD NOTICES
def academy(c, t, d):
    with Cam(c, 1.0, 0, 0, 0, 8 * seg(t, 1.0, 1.15) * (1 - seg(t, 1.15, 1.8)), t):
        konoha(c, t, 0, 'day')
        c.drawRect(skia.Rect(-W, 880, 2 * W, 2 * H), P(hexc('#b8a080')))
        dash = ease_in(seg(t, 0.5, 1.0))
        def figs():
            c.save(); c.translate(1200 + 300 * ease_out(seg(t, 1.0, 2.0)), 1000); c.rotate(-40 * ease_out(seg(t, 1.0, 2.0)))
            person(c, 0, 0, 1.6, hexc('#3a4a5a'))
            c.restore()
            draw_figure(c, NT, 700 + 420 * dash, 1000, 0.4, head_scale=0.8, t=t, arm=dash, wind=dash,
                        head_kw=dict(blink=0, expr='shout' if dash > 0.3 else 'smirk'))
        lit(c, figs, [side_light('#fff0c8', 0.25, False)])
        if 0.5 < t < 1.2:
            motion_lines(c, t, 0, '#ffffff', 40, 0.5)
        if t > 1.0:
            shockwave(c, 1180, 760, 40 + 500 * seg(t, 1.0, 1.6), 1 - seg(t, 1.0, 1.6), '#ffffff', 12)
    vignette(c, 0.55)

def kakashi(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        konoha(c, t, 0, 'dusk')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#1a0a10', 0.35)))
        if t > d * 0.45:  # ghost of the Warring States: Madara with gunbai
            k = ease(seg(t, d * 0.45, d * 0.65))
            c.saveLayer(None, P(alpha=0.35 * k))
            draw_figure(c, MY, 960, 1250, 0.95, t=t, arm=0.5, head_kw=dict(blink=0, glow=1, expr='smirk'))
            gunbai(c, 960 + 0.95 * 330, 1250 - 0.95 * 600, 1.2, -20)
            c.restore()
        def draw():
            draw_bust(c, 'kakashi', 960, 640, 1.35, t=t, etype='sharingan_reveal' if t > d * 0.7 else None, glow=0.6 if t > d * 0.7 else 0,
                      blink=None if t < d * 0.7 else 0, look=(0, 2), angry=0.4 * seg(t, 2, 4))
        lit(c, draw, [side_light('#ffb070', 0.3, False)], shadow=dark_top(0.3))
    flash(c, 0.5 * (1 - seg(t, d * 0.7, d * 0.7 + 0.3)) * (t > d * 0.7), '#ff2020')
    vignette(c, 0.8)

def sasuke(c, t, d):
    with Cam(c, 1.0 + 0.07 * t / d, 0, 0, 0, 1 + 2 * seg(t, 3, 5), t):
        sky(c, [hexc('#08080e'), hexc('#1a1a2a'), hexc('#2a2638')])
        clouds(c, t, (70, 60, 90), 0.6, 45)
        c.saveLayer(None, P(alpha=0.3))
        flame_aura(c, (960, 1100), t, '#ff8a10', '#ffe070', 1.0, 14, 500, 300, seed=6, a=0.7)
        draw_figure(c, NT, 960, 1100, 0.45, head_scale=0.8, t=t, head_kw=dict(blink=0, etype='sage_fox', glow=1))
        c.restore()
        def draw():
            draw_bust(c, 'sasuke', 960, 620, 1.35, t=t, expr='serious', angry=ease(seg(t, 1.5, 3.5)), blink=0, look=(0, 4),
                      etype='sharingan' if t > 3.5 else None, glow=seg(t, 3.5, 4.0), wind=0.5)
        lit(c, draw, [side_light('#a0a0ff', 0.3, True)], shadow=dark_top(0.3))
        chidori(c, 960, 1020, 60 + 50 * seg(t, 2, 5), t)
    vignette(c, 0.85)

def akatsuki(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 300, 1300, [hexc('#4a0810'), hexc('#0a0206')])))
        moon(c, 960, 220, 150, col='#ff4030', glow='#ff2010', ga=0.6)
        for nm, x, s in (('pain', 760, 0.34), ('konan', 1160, 0.32)):
            c.saveLayer(None, P(alpha=0.7))
            draw_figure(c, nm, x, 1000, s, t=t, head_kw=dict(blink=0, glow=1))
            c.restore()
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0004', 0.4)))
        def draw():
            draw_bust(c, 'itachi', 960, 700, 1.25, t=t, etype='mangekyo' if t > d * 0.6 else 'sharingan', glow=0.8, blink=0, expr='neutral')
        lit(c, draw, [side_light('#ff3020', 0.35, False)], shadow=dark_top(0.3))
        crows(c, t, 14, 8, (0, 0, W, H * 0.6), 40)
    flash(c, 0.4 * (1 - seg(t, d * 0.6, d * 0.6 + 0.3)) * (t > d * 0.6), '#ff2020')
    vignette(c, 0.85)

# ================================================================ THE DREAM
def reveal(c, t, d):
    with Cam(c, 1.1 - 0.06 * ease(t / d), 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 200, 1200, [hexc('#5a0a14'), hexc('#0a0206')])))
        tsukuyomi_moon(c, 960, 210, 150, t, 0.9)
        def draw():
            draw_bust(c, MO, 960, 720, 1.2, t=t, expr='smirk', glow=1, blink=0, look=(0, -4))
        lit(c, draw, [side_light('#ff3030', 0.3, True)], shadow=dark_top(0.25))
    vignette(c, 0.85)

def tsuki(c, t, d):
    with Cam(c, 1.0 + 0.1 * ease(t / d), 0, 0, 0, 0, t):
        sky(c, [hexc('#2a0004'), hexc('#7a0a14'), hexc('#d0402a')])
        tsukuyomi_moon(c, 960, 330, 260, t)
        light_rays(c, 960, 330, t, '#ff6050', 16, 0.15, 1600, 6.28, 0)
        god_tree_roots(c, t)
        c.drawRect(skia.Rect(-W, 900, 2 * W, 2 * H), P(hexc('#1a0608')))
        army(c, t, 1000, 60, 1.3, '#0e0608', 4, 0, 0)
    vignette(c, 0.8)

def parents(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#ffe0f0'), hexc('#ffd8c0'), hexc('#fff4e0')])
        light_rays(c, 960, -100, t, '#ffffff', 14, 0.18, 1500, 1.4)
        paper_bits(c, t, 30, 4, swirl=(960, 500, 900), col='#ffc8dc', size=20, alpha=0.7)
        def draw():
            draw_bust(c, 'minato', 820, 520, 0.95, t=t, expr='grin', blink=None, look=(3, 4))
            draw_bust(c, 'kushina', 1100, 540, 0.95, t=t, expr='grin', blink=None, look=(-3, 4))
        lit(c, draw, [side_light('#ffffff', 0.25, True)])
        def nar():
            draw_figure(c, NT, 960, 1300, 0.5, head_scale=0.8, t=t, back=True)
        lit(c, nar, [], shadow=lin(0, 0, 0, H, [hexc('#3a1a1a', 0.4), hexc('#3a1a1a', 0.4)]))
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ff4040', 0.1 * math.sin(t * 2) ** 2), blend='multiply'))
    vignette(c, 0.5, '#ffd0e0')

def choice(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#2a0004'), hexc('#5a0a14'), hexc('#8a2a1a')])
        tsukuyomi_moon(c, 960, 200, 120, t, 0.8)
        def draw():
            draw_bust(c, MO, 960, 650, 1.3, t=t, expr='smirk', glow=0.7, blink=0, look=(0, 6), sad=0.3)
        lit(c, draw, [side_light('#ff5040', 0.3, False)], shadow=dark_top(0.3))
        c.save(); c.translate(960, 1060 - 80 * ease(seg(t, 0.2, 1.4)))
        c.drawOval(skia.Rect(-70, -60, 70, 60), P(OUT, stroke=8)); c.drawOval(skia.Rect(-70, -60, 70, 60), P(SKIN['pale'][0]))
        c.restore()
    vignette(c, 0.8)

def choice2(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#1a0610'), hexc('#3a1028'), hexc('#5a2a40')])
        clouds(c, t, (120, 60, 90), 0.4, 30)
        def draw():
            phase = 'sad' if t < 2.5 else ('neutral' if t < 4.0 else 'smirk')
            draw_bust(c, NT, 960, 620, 1.35, t=t, expr=phase, blink=1 if 2.4 < t < 3.4 else 0, look=(0, 6) if t < 2.5 else (0, 0),
                      sad=0.6 if t < 2.5 else 0, angry=0.5 if t > 4.0 else 0, wind=0.7, etype='sage_fox' if t > 4.0 else None, glow=seg(t, 4.0, 4.5))
        lit(c, draw, [side_light('#ffb070', 0.3, True)], shadow=dark_top(0.3))
        if t > 4.0:
            flame_aura(c, (960, 1250), t, '#ff8a10', '#ffe070', 1.0, 16, 600, 500, seed=8, a=0.6 * seg(t, 4.0, 4.6))
    vignette(c, 0.8)

# ================================================================ BATTLE
def young(c, t, d):
    k = ease(seg(t, 0.6, 2.6))
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 3 + 8 * k * (1 - k) * 4, t):
        gedo_cave(c, t, 1.0)
        glow_orb(c, 960, 640, 200 + 500 * k, '#c0b0ff', 0.6)
        c.saveLayer(None, P(alpha=1 - k))
        draw_bust(c, MO, 960, 640, 1.2, t=t, expr='shout', glow=1, blink=0, wind=1)
        c.restore()
        c.saveLayer(None, P(alpha=k))
        draw_bust(c, MY, 960, 640, 1.2, t=t, expr='smirk', glow=1, blink=0, wind=1)
        c.restore()
        speed_lines(c, 960, 560, t, '#d8d0ff', 60, 0.3 * k)
        rocks(c, 960, 900, seg(t, 0.6, 3.0), 30, 6)
    flash(c, 0.7 * (1 - seg(t, 2.4, 2.8)) * (t > 2.4), '#e0d8ff')
    vignette(c, 0.8)

def battle(c, t, d):
    e = ease_in(seg(t, 0.2, 1.4))
    with Cam(c, 1.0, 0, 0, 0, 4 + 14 * seg(t, 1.3, 1.5) * (1 - seg(t, 1.5, 3.4)), t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#100818', 0.45)))
        susanoo(c, 700 + 220 * e, 1300, 0.85, t, col='#3a5aff', edge='#c0d8ff', wings=True)
        susanoo(c, 1220 - 220 * e, 1300, 0.85, t, fox=True)
        if t > 1.4:
            k = seg(t, 1.4, 3.4)
            glow_orb(c, 960, 560, 200 + 600 * k, '#ffffff', 1 - k * 0.6)
            shockwave(c, 960, 560, 100 + 1800 * k, 1 - k, '#ffffff', 40)
    flash(c, 0.95 * (1 - seg(t, 1.4, 1.8)) * (t > 1.4))
    vignette(c, 0.75)

def battle2(c, t, d):
    beat = int(t / 1.05)
    lt = t - beat * 1.05
    with Cam(c, 1.0 + 0.03 * math.sin(t), 0, 0, (-4 if beat % 2 else 4), 3 + 8 * (lt < 0.2), t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#100818', 0.35)))
        motion_lines(c, t, 0 if beat % 2 else 180, '#ffffff', 50, 0.35)
        clash_x = 960 + (40 if beat % 2 else -40)
        def figs():
            draw_figure(c, MY, clash_x + 150, 1040, 0.5, t=t, facing=-1, arm=1, wind=1.2, head_kw=dict(blink=0, glow=1, expr='smirk', etype='rinnegan'))
            draw_figure(c, NT, clash_x - 150, 1040, 0.48, head_scale=0.8, t=t, arm=1, wind=1.2,
                        head_kw=dict(blink=0, etype='sage_fox', glow=1, expr='shout', angry=1, fox_marks=True))
        flame_aura(c, (clash_x - 150, 1040), t, '#ff8a10', '#ffe070', 0.9, 14, 560, 300, seed=11, a=0.6)
        lit(c, figs, [side_light('#ff9a40', 0.3, True), side_light('#8a70ff', 0.3, False)])
        gunbai(c, clash_x + 40, 820, 0.6, -30)
        if lt < 0.35:
            glow_orb(c, clash_x, 760, 80 + 200 * lt / 0.35, '#ffffff', 1 - lt / 0.35)
            shockwave(c, clash_x, 760, 60 + 600 * lt / 0.35, 1 - lt / 0.35, '#ffffff', 16)
    vignette(c, 0.75)

def friends(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 3, t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#100818', 0.3)))
        if t > 2.6:
            clone_crowd(c, t, 50, 9, 900, 0.2, teen=True)
        def figs():
            draw_figure(c, 'sasuke', 780, 1060, 0.46, t=t, arm=1, wind=1, head_kw=dict(blink=0, etype='sharingan', glow=1, expr='shout'))
            draw_figure(c, 'kakashi', 1140, 1060, 0.48, t=t, facing=-1, arm=1, wind=1, head_kw=dict(blink=0, etype='sharingan_reveal', glow=1))
            draw_figure(c, NT, 960, 1080, 0.5, head_scale=0.8, t=t, wind=1, head_kw=dict(blink=0, etype='sage_fox', glow=1, expr='grin', fox_marks=True))
        lit(c, figs, [side_light('#a0c0ff', 0.3, True)])
        chidori(c, 780 + 0.46 * 440, 1060 - 0.46 * 650, 80, t)
        chidori(c, 1140 - 0.48 * 440, 1060 - 0.48 * 650, 80, t, col='#d8f0ff')
        flame_aura(c, (960, 1080), t, '#ff8a10', '#ffe070', 0.9, 14, 560, 320, seed=12, a=0.6)
    vignette(c, 0.75)

# ================================================================ TWIST & ENDING
def twist(c, t, d):
    with Cam(c, 1.1 + 0.05 * t / d, 0, 0, 0, 0, t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#1a1020', 0.45)))
        c.drawOval(skia.Rect(560, 900, 1360, 1060), P(hexc('#2a2028')))
        def draw():
            draw_bust(c, MY, 960, 640, 1.3, t=t, expr='smirk' if t > 1.5 else 'neutral', blink=1 if t > 3.6 else 0, etype='normal',
                      look=(0, -4), tilt=-14, wind=0.4)
        lit(c, draw, [side_light('#ffb080', 0.3, True)], shadow=dark_top(0.3))
        particles(c, t, 40, '#fff0c8', 7, (0, 0, W, H), 30, (1, 2.5), 0.5, None)
    vignette(c, 0.8)

def twist2(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 500, 1200, [hexc('#6a4a2a'), hexc('#1a0e06')])))
        memory_panel(c, 960, 300, 0.5, MO, t, rot=-3, expr='smirk')
        memory_panel(c, 960, 780, 0.5 * ease_out(seg(t, 0.8, 1.6)) + 0.01, NC, t, rot=4, expr='grin')
        particles(c, t, 40, '#ffe0b0', 17, (0, 0, W, H), 30, (1, 2.5), 0.5, None)
    vignette(c, 0.7, '#2a1404')

def twist3(c, t, d):
    with Cam(c, 1.2 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0e0a10')))
        def draw():
            draw_bust(c, MY, 960, 620, 1.4, t=t, expr='smirk', etype='normal', blink=0, look=(0, -3), tears=ease(seg(t, 0.4, 2.2)), sad=0.4)
        lit(c, draw, [side_light('#ffd0a0', 0.3, True)], shadow=dark_top(0.35))
    vignette(c, 0.85)

def ending(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#ff9a50', 0.25), hexc('#401020', 0.35)]), blend='multiply'))
        light_rays(c, 1300, 300, t, '#ffd8a0', 12, 0.14, 1600, 1.2, 140)
        def figs():
            draw_figure(c, NT, 960, 1080, 0.5, head_scale=0.8, t=t, pose='stand', wind=0.6, head_kw=dict(blink=0, expr='sad', sad=0.8, look=(0, 8), tears=ease(seg(t, 0.8, 3.0))))
        lit(c, figs, [side_light('#ffd8a0', 0.35, False)])
        c.drawRect(skia.Rect(880, 1000, 1040, 1080), P(hexc('#6a6470')))  # grave stone base
        gunbai(c, 1100, 1060, 0.35, 15)
    vignette(c, 0.75)

def outro(c, t, d):
    with Cam(c, 1.0 + 0.06 * ease(t / d), 0, 0, 0, 0, t):
        hokage_head_top(c, t, 'dusk')
        def figs():
            draw_figure(c, NT, 960, 830, 0.42, head_scale=0.8, t=t, back=True, wind=0.6)
        lit(c, figs, [], shadow=lin(0, 0, 0, H, [hexc('#1a0a08', 0.5), hexc('#1a0a08', 0.5)]))
        k = ease(seg(t, 1.0, 4.0))
        c.saveLayer(None, P(alpha=0.25 * k))
        c.save(); c.translate(960, 300); c.scale(2.2, 2.2)
        draw_head(c, MY, t=t, expr='smirk', etype='normal', blink=None)
        c.restore(); c.restore()
        particles(c, t, 40, '#fff0c8', 31, (0, 0, W, H), 20, (1, 2.5), 0.5)
    vignette(c, 0.7)
    flash(c, ease(seg(t, d - 1.0, d)), '#000000')

SHOTS = {
    'hook': (hook, 'cut'), 'hook2': (hook2, 'flash'), 'cave': (cave, 'fade'), 'cave2': (cave2, 'fade'),
    'find': (find, 'fade'), 'find2': (find2, 'cut'), 'find3': (find3, 'cut'), 'offer': (offer, 'fade'),
    'train': (train, 'fade'), 'train2': (train2, 'cut'), 'laugh': (laugh, 'fade'), 'kurama': (kurama, 'fade'),
    'kurama2': (kurama2, 'flash'), 'academy': (academy, 'flash'), 'kakashi': (kakashi, 'fade'), 'sasuke': (sasuke, 'fade'),
    'akatsuki': (akatsuki, 'fade'), 'reveal': (reveal, 'flash'), 'tsuki': (tsuki, 'fade'), 'parents': (parents, 'fade'),
    'choice': (choice, 'fade'), 'choice2': (choice2, 'cut'), 'young': (young, 'flash'), 'battle': (battle, 'flash'),
    'battle2': (battle2, 'cut'), 'friends': (friends, 'flash'), 'twist': (twist, 'fade'), 'twist2': (twist2, 'fade'),
    'twist3': (twist3, 'cut'), 'ending': (ending, 'fade'), 'outro': (outro, 'fade'),
}

def focus(shot, t, d):
    from vertical import pan
    if shot == 'train':
        return pan(880, 1060, t, d, 1.0, d - 1.0)
    if shot == 'train2' and 2.2 <= t < 4.3:
        return 920
    if shot == 'academy':
        return pan(720, 1150, t, d, 0.4, 1.2)
    if shot == 'parents':
        return pan(820, 1100, t, d, 0.6, d - 0.6)
    if shot == 'friends':
        return 960 if t < 0.8 else (780 if t < 1.8 else (1140 if t < 2.6 else 960))
    if shot == 'ending':
        return 1000
    return 960
