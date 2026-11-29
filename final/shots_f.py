"""Shots for 'What If Sasuke Killed Naruto at the Final Valley?' — composed for 9:16."""
import math, os, sys
import skia
here = os.path.dirname(os.path.abspath(__file__))
for d_ in ('uchiha', 'reborn', 'madara'):
    sys.path.append(os.path.join(here, '..', d_))
from gfx import *
from fx import *
from chars import *
from chars import _plate
from shots import Cam, lit, side_light, under_light, dark_top, lightning_flash_at
from fx_u import susanoo, valley_of_end, uchiha_fan, hokage_hat
from shots_r import kamui, memory_panel, time_spiral

TITLE = ('WHAT IF SASUKE', 'KILLED NARUTO AT', 'THE FINAL VALLEY?')
N, S = 'naruto', 'sasuke_a'

# ---------------------------------------------------------------- helpers
def stormy_valley(c, t, rain_a=0.0, dark=0.45):
    valley_of_end(c, t, 0)
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0c18', dark)))
    if rain_a > 0:
        rain(c, t, 600, 8, alpha=rain_a, seed=3)

def sun_mark(c, x, y, r, t, a=1.0):
    glow_orb(c, x, y, r * 1.6, '#ffd060', 0.8 * a)
    c.drawCircle(x, y, r, P(hexc('#fff0b0', a), stroke=r * 0.18))
    c.drawCircle(x, y, r * 0.35, P(hexc('#fff0b0', a)))
    for k in range(8):
        ang = t * 0.8 + k * math.pi / 4
        c.drawLine(x + math.cos(ang) * r * 1.2, y + math.sin(ang) * r * 1.2, x + math.cos(ang) * r * 1.6, y + math.sin(ang) * r * 1.6,
                   P(hexc('#ffe080', a), stroke=r * 0.1, blend='add'))

def palm(c, x, y, s, skin, mark=None, t=0.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRoundRect(skia.Rect(-60, 40, 60, 400), 40, 40, P(hexc('#1d2233')))
    pal = smooth([(-90, 60), (-100, -60), (-70, -140), (70, -140), (100, -60), (90, 60)], True, 0.4)
    c.drawPath(pal, P(OUT, stroke=10)); c.drawPath(pal, P(skin))
    for k in range(4):
        fx_ = -66 + k * 44
        c.drawRoundRect(skia.Rect(fx_ - 18, -300 + abs(k - 1.5) * 25, fx_ + 18, -120), 18, 18, P(OUT, stroke=8))
        c.drawRoundRect(skia.Rect(fx_ - 18, -300 + abs(k - 1.5) * 25, fx_ + 18, -120), 18, 18, P(skin))
    c.restore()
    if mark == 'sun':
        sun_mark(c, x, y - 40 * s, 55 * s, t, a)

def kage_hats(c, x0, y, s, n=5, tilt=0.0):
    cols = ['#c81a1a', '#2a6ad0', '#4aa040', '#c8a020', '#8a5ad0']
    for i in range(n):
        x = x0 + (i - (n - 1) / 2) * 260 * s
        c.save(); c.translate(x, y); c.rotate(tilt * (i - 2) * 8)
        hat = poly([(-150 * s, 30 * s), (0, -90 * s), (150 * s, 30 * s), (130 * s, 44 * s), (-130 * s, 44 * s)])
        c.drawPath(hat, P(OUT, stroke=6)); c.drawPath(hat, P(hexc('#f2f0ea')))
        c.drawPath(poly([(-55 * s, -48 * s), (0, -90 * s), (55 * s, -48 * s), (42 * s, -38 * s), (-42 * s, -38 * s)]), P(hexc(cols[i % 5])))
        c.restore()

def sky_tear(c, t, k):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#0a0410'), hexc('#3a0a20'), hexc('#6a1a1a')])))
    pts = jag_path(960, -100, 960, 700, 31, 0.25, 6)
    n = max(2, int(len(pts) * k))
    w = 30 + 140 * k
    c.drawPath(poly(pts[:n], close=False), P(hexc('#ff60a0', 0.6), stroke=w, blur=w * 0.6, blend='add'))
    c.drawPath(poly(pts[:n], close=False), P(hexc('#ffffff'), stroke=w * 0.25))

def momo_figure(c, x, y, s, t, a=1.0, glow=1.0):
    c.saveLayer(None, P(alpha=a))
    draw_figure(c, 'momoshiki', x, y, s, t=t, wind=0.6, head_kw=dict(blink=0, glow=glow, expr='smirk'))
    c.restore()
    glow_orb(c, x, y - 500 * s, 300 * s, '#e0d0ff', 0.3 * a)

def kinshiki(c, x, y, s, t):
    c.saveLayer(None, P(alpha=0.9))
    draw_figure(c, 'momoshiki', x, y + 1000 * s, s * 1.4, t=t, wind=0.4, head_kw=dict(blink=0, glow=1, expr='serious'))
    c.restore()

def rinne_light(c, t, k):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#c0ffd8', 0.25 * k), blend='add'))
    for i in range(14):
        x = (i * 151 + t * 30) % (W + 200) - 100
        y = H - ((t * 180 + i * 97) % (H + 200))
        c.drawCircle(x, y, 18, P(hexc('#d8ffe8', 0.7 * k), blur=8, blend='add'))
    light_rays(c, 960, -200, t, '#d8ffe8', 16, 0.2 * k, 1800, 1.2)

# ================================================================ FINAL BATTLE
def hook(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 3 + 4 * seg(t, 1.8, 2.2), t):
        stormy_valley(c, t, 0.0, 0.5)
        def draw():
            draw_bust(c, S, 960, 300, 0.85, t=t, outfit='sasuke', expr='serious', etype='dual', glow=1, blink=0, angry=0.8, wind=0.8, look=(0, 6))
            draw_bust(c, N, 960, 840, 0.85, t=t, expr='shout', etype='sage_fox', glow=1, blink=0, angry=1, wind=0.8, fox_marks=True, look=(0, -6))
        lit(c, draw, [side_light('#a080ff', 0.3, True), under_light('#ff9a30', 0.3)])
        chidori(c, 960, 560, 90 + 30 * t, t, black=True)
        rasengan(c, 960, 640, 70 + 20 * t, t)
    flash(c, 0.85 * (1 - seg(t, 0.0, 0.3)), '#ffffff')
    vignette(c, 0.8)

def hook2(c, t, d):
    e = ease_in(seg(t, 0.3, 1.8))
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 4 + 14 * seg(t, 1.7, 1.9) * (1 - seg(t, 1.9, 4.0)), t):
        stormy_valley(c, t, 0.0, 0.4)
        def figs():
            c.save(); c.translate(500 + 380 * e, 760 - 120 * math.sin(e * math.pi)); c.rotate(12)
            draw_figure(c, N, 0, 0, 0.36, t=t, arm=1, wind=1.4, outfit='naruto_jacket', head_kw=dict(blink=0, etype='sage_fox', glow=1, expr='shout', angry=1))
            c.restore()
            c.save(); c.translate(1420 - 380 * e, 760 - 120 * math.sin(e * math.pi)); c.rotate(-12)
            draw_figure(c, S, 0, 0, 0.36, t=t, facing=-1, arm=1, wind=1.4, outfit='sasuke', head_kw=dict(blink=0, etype='dual', glow=1, expr='shout', angry=1))
            c.restore()
        lit(c, figs, [side_light('#ffd0a0', 0.3, True)])
        if t > 1.8:
            k = seg(t, 1.8, 3.4)
            glow_orb(c, 960, 520, 200 + 600 * k, '#ffffff', (1 - k) ** 2)
            shockwave(c, 960, 520, 100 + 1800 * k, 1 - k, '#ffffff', 40)
        else:
            rasengan(c, 500 + 380 * e + 150, 640 - 120 * math.sin(e * math.pi), 60, t)
            chidori(c, 1420 - 380 * e - 150, 640 - 120 * math.sin(e * math.pi), 70, t, black=True)
    flash(c, 0.95 * (1 - seg(t, 1.8, 2.2)) * (t > 1.8))
    vignette(c, 0.8)

def clash(c, t, d):
    beat = int(t / 0.9); lt = t - beat * 0.9
    with Cam(c, 1.0 + 0.02 * math.sin(t), 0, 0, (-4 if beat % 2 else 4), 3 + 8 * (lt < 0.15), t):
        stormy_valley(c, t, 0.15, 0.45)
        motion_lines(c, t, 0 if beat % 2 else 180, '#ffffff', 50, 0.3)
        cx = 960 + (40 if beat % 2 else -40)
        def figs():
            draw_figure(c, N, cx - 150, 1040, 0.48, t=t, arm=1, wind=1.2, outfit='naruto_jacket',
                        head_kw=dict(blink=0, etype='sage_fox', glow=1, expr='shout', angry=1, fox_marks=True, sad=0.3))
            draw_figure(c, S, cx + 150, 1040, 0.48, t=t, facing=-1, arm=1, wind=1.2, outfit='sasuke', head_kw=dict(blink=0, etype='dual', glow=1, expr='shout', angry=1))
        lit(c, figs, [side_light('#ff9a40', 0.3, True), side_light('#8a70ff', 0.3, False)])
        if lt < 0.35:
            glow_orb(c, cx, 760, 80 + 200 * lt / 0.35, '#ffffff', 1 - lt / 0.35)
            shockwave(c, cx, 760, 60 + 600 * lt / 0.35, 1 - lt / 0.35, '#ffffff', 16)
    vignette(c, 0.8)

def fall(c, t, d):
    hit = 2.4
    with Cam(c, 1.0 + 0.1 * seg(t, 0, hit), 0, 0, 0, 12 * seg(t, hit, hit + 0.1) * (1 - seg(t, hit + 0.1, hit + 1.5)), t):
        if t < hit:
            stormy_valley(c, t, 0.0, 0.55)
            k = ease_in(seg(t, 0.2, hit))
            def figs():
                draw_figure(c, S, 1300 - 260 * k, 1060, 0.55, t=t * 0.3, facing=-1, arm=1, wind=1.4, outfit='sasuke',
                            head_kw=dict(blink=0, etype='dual', glow=1, expr='shout', angry=1))
                draw_figure(c, N, 700, 1060, 0.55, t=t * 0.3, arm=1, wind=1.4, outfit='naruto_jacket',
                            head_kw=dict(blink=0, etype='sage_fox', glow=1, expr='shout', angry=1))
            lit(c, figs, [side_light('#a080ff', 0.3, False)])
            chidori(c, 1300 - 260 * k - 0.55 * 440, 1060 - 0.55 * 650, 90, t * 0.4, black=True)
            rasengan(c, 700 + 0.55 * 440, 1060 - 0.55 * 650, 70 * (1 - 0.5 * k), t * 0.4)
            c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ffffff', 0.08), blend='overlay'))
        else:
            c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#120004')))
            def draw():
                draw_bust(c, N, 960, 620, 1.4, t=t, expr='shout', etype='normal', blink=0, look=(0, 0), sad=0.8, wind=0.6)
            lit(c, draw, [side_light('#ff2020', 0.35, True)], shadow=dark_top(0.4))
            speed_lines(c, 960, 600, t, '#ff3030', 60, 0.3 * (1 - seg(t, hit, d)))
    flash(c, 0.9 * (1 - seg(t, hit, hit + 0.4)) * (t > hit), '#ff2020')
    vignette(c, 0.85)

def words(c, t, d):
    with Cam(c, 1.1 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#14182a'), hexc('#2a3448')])))
        def draw():
            draw_bust(c, N, 960, 620, 1.35, t=t, expr='grin' if t > 1.0 else 'neutral', blink=0, look=(0, -6), sad=0.5, tilt=-10, wind=0.2,
                      tears=ease(seg(t, 2.0, 4.5)))
            c.drawLine(960 + 30, 620 + 1.35 * 120, 960 + 46, 620 + 1.35 * 180, P(hexc('#a00010'), stroke=8))
        lit(c, draw, [side_light('#b8c8ff', 0.3, True)], shadow=dark_top(0.35))
        rain(c, t, int(300 * seg(t, 2.0, 5.0)) + 1, 6, alpha=0.3)
    vignette(c, 0.85)

def rain_shot(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        stormy_valley(c, t, 0.45, 0.55)
        def figs():
            c.save(); c.translate(900, 1040); c.rotate(-88)
            draw_figure(c, N, 0, 0, 0.38, t=0, outfit='naruto_jacket', head_kw=dict(blink=1, expr='neutral'))
            c.restore()
            draw_figure(c, S, 1080, 1040, 0.46, t=t, back=False, outfit='sasuke', head_kw=dict(blink=0, etype='normal', look=(-6, 8), expr='sad'))
        lit(c, figs, [side_light('#b8c8ff', 0.25, True)], shadow=lin(0, 0, 0, H, [hexc('#000010', 0.4), hexc('#000010', 0.4)]))
        splashes(c, t, 1040, 30)
    vignette(c, 0.85)

def haunt(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#06060e')))
        c.saveLayer(None, P(alpha=0.22 * (0.6 + 0.4 * math.sin(t * 3))))
        draw_bust(c, N, 960, 330, 0.9, t=t, expr='grin', blink=0)
        c.restore()
        for k in range(4):
            rr = 120 + ((t * 160 + k * 140) % 600)
            c.drawCircle(960, 330, rr, P(hexc('#ffb060', 0.25 * (1 - rr / 720)), stroke=5, blend='add'))
        def draw():
            draw_bust(c, S, 960, 760, 1.05, t=t, outfit='uchiha', expr='sad', blink=1 if t < 2.2 else 0, etype='dual', glow=0.4, sad=0.7, look=(0, -6))
        lit(c, draw, [side_light('#8a90c0', 0.25, True)], shadow=dark_top(0.3))
    vignette(c, 0.9)

def kakashi(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        stormy_valley(c, t, 0.35, 0.5)
        if t < d * 0.5:
            c.save(); c.translate(960, 820 + 8 * math.sin(t * 2)); c.scale(4.2, 4.2); c.rotate(-6)
            band = skia.Path(); band.addRect(skia.Rect(-150, -112, 150, -72))
            c.drawPath(band, P(hexc('#1b2238')))
            _plate(c, 'leaf', 0.0, 0)
            c.restore()
            for k in range(3):
                rr = 100 + ((t * 120 + k * 90) % 300)
                c.drawOval(skia.Rect(960 - rr, 1000 - rr * 0.2, 960 + rr, 1000 + rr * 0.2), P(hexc('#bfe6ff', 0.4 * (1 - rr / 400)), stroke=4))
        else:
            def draw():
                draw_bust(c, 'kakashi', 960, 560, 1.2, t=t, blink=0, sad=1, look=(0, 8))
            lit(c, draw, [side_light('#b8c8ff', 0.25, True)], shadow=dark_top(0.3))
    vignette(c, 0.85)

def sakura(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        stormy_valley(c, t, 0.25, 0.6)
        pulse = 0.6 + 0.4 * math.sin(t * 4)
        def draw():
            draw_bust(c, 'sakura', 960, 600, 1.3, t=t, expr='sad', blink=0, look=(0, 8), tears=ease(seg(t, 0.5, 3.0)), sad=1)
        lit(c, draw, [under_light('#60ff90', 0.35 * pulse)], shadow=dark_top(0.3))
        glow_orb(c, 960, 1000, 160, '#60ff90', 0.6 * pulse * (1 - seg(t, 3.5, d)))
        for sd in (-1, 1):
            c.drawOval(skia.Rect(960 + sd * 110 - 50, 960, 960 + sd * 110 + 50, 1040), P(OUT, stroke=7))
            c.drawOval(skia.Rect(960 + sd * 110 - 50, 960, 960 + sd * 110 + 50, 1040), P(SKIN['pale'][0]))
    vignette(c, 0.85)

def hinata(c, t, d):
    with Cam(c, 1.05 + 0.08 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 500, 1200, [hexc('#2a3a6a'), hexc('#06081a')])))
        k = ease(seg(t, 0.5, 1.5))
        for i in range(5):  # byakugan sight rings
            rr = 150 + ((t * 200 + i * 150) % 900)
            c.drawCircle(960, 560, rr, P(hexc('#d0d8ff', 0.3 * k * (1 - rr / 1050)), stroke=6, blend='add'))
        def draw():
            draw_bust(c, 'hinata', 960, 620, 1.35, t=t, expr='sad', blink=0, look=(0, 0), sad=0.6, glow=k, tears=ease(seg(t, 3.0, 5.0)))
        lit(c, draw, [side_light('#c0d0ff', 0.3, True)], shadow=dark_top(0.3))
    flash(c, 0.4 * (1 - seg(t, 0.5, 0.8)) * (t > 0.5), '#e0e8ff')
    vignette(c, 0.85)

def hinata2(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        stormy_valley(c, t, 0.2, 0.6)
        def draw():
            draw_bust(c, 'hinata', 960, 560, 1.2, t=t, expr='sad', blink=0, look=(0, 8), sad=1, tears=1.0)
            jac = smooth([(700, 900), (960, 840), (1220, 900), (1260, 1150), (660, 1150)], True, 0.3)
            c.drawPath(jac, P(OUT, stroke=10)); c.drawPath(jac, P(hexc('#f47b20')))
            c.drawPath(smooth([(700, 900), (960, 840), (1220, 900), (1200, 960), (720, 960)], True, 0.3), P(hexc('#1d1d24')))
            c.drawLine(820, 960, 1100, 1120, P(hexc('#8a3a10'), stroke=6))
        lit(c, draw, [side_light('#c0d0ff', 0.25, True)], shadow=dark_top(0.3))
    vignette(c, 0.85)

# ================================================================ REVOLUTION
def revolution(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'dark')
        kage_hats(c, 960, 1020, 0.6, 5, tilt=1.0)
        def figs():
            draw_figure(c, S, 960, 980, 0.5, t=t * 0.5, outfit='uchiha_adult', wind=0.8, head_kw=dict(blink=0, etype='dual', glow=1, expr='neutral'))
        lit(c, figs, [side_light('#a080ff', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.35), hexc('#000000', 0.35)]))
        smoke_column(c, t, 400, 900, 400, 160, (50, 40, 50), 0.5, 4)
        smoke_column(c, t, 1500, 900, 400, 160, (50, 40, 50), 0.5, 9)
    vignette(c, 0.85)

def feared(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 250, 1300, [hexc('#3a0a40'), hexc('#06020a')])))
        moon(c, 960, 210, 140, col='#c8b0ff', glow='#8a60ff', ga=0.6)
        def draw():
            draw_bust(c, S, 960, 680, 1.3, t=t, outfit='uchiha', expr='neutral', etype='dual', glow=1, blink=0, wind=0.6)
        lit(c, draw, [side_light('#a080ff', 0.35, True)], shadow=dark_top(0.25))
        crows(c, t, 14, 8, (0, 0, W, H * 0.6), 40)
    vignette(c, 0.85)

def nations(c, t, d):
    with Cam(c, 1.05 - 0.05 * ease(t / d), 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'war')
        army(c, t, 820, 160, 1.0, '#140c0c', 21, 0, 0.5)
        kage_hats(c, 960, 560, 0.7 + 0.1 * ease(seg(t, 0.3, 1.5)), 5)
        glow_orb(c, 960, 520, 260, '#ffe0a0', 0.4)
    vignette(c, 0.75)

def leaders(c, t, d):
    with Cam(c, 1.0 + 0.04 * t / d, 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'war')
        def draw():
            draw_bust(c, 'kakashi', 480, 620, 1.15, t=t, etype='sharingan_reveal', glow=0.6, blink=0, wind=0.6)
            hokage_hat(c, 480, 620 - 1.15 * 200, 1.1)
            draw_bust(c, 'sakura', 960, 620, 1.15, t=t, expr='serious', angry=0.8, blink=0, wind=0.6)
            draw_bust(c, 'hinata', 1440, 620, 1.15, t=t, expr='serious', glow=1, blink=0, wind=0.6)
        lit(c, draw, [side_light('#ffb070', 0.3, False)], shadow=dark_top(0.25))
    vignette(c, 0.75)

def war(c, t, d):
    with Cam(c, 1.0 + 0.04 * t / d, 0, 0, 0, 3, t):
        battlefield(c, t, 0, 'war')
        susanoo(c, 960, 1250, 0.9, t, col='#7a4aff', edge='#e0d0ff', wings=True, sword=1.0)
        e = seg(t, 1.0, 3.5)
        r = rng_for(7)
        for i in range(90):
            x0 = r.uniform(200, 1720); y0 = r.uniform(880, 1040)
            dx = (x0 - 960)
            x = x0 + dx * 0.8 * ease_out(e); y = y0 - 300 * math.sin(e * math.pi) * r.random()
            person(c, x, y, 0.3, hexc('#1a1010'))
        shockwave(c, 960, 900, 100 + 1500 * e, 1 - e, '#c0a0ff', 30, 0.3)
    vignette(c, 0.8)

# ================================================================ OTSUTSUKI
def sky_shot(c, t, d):
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, 0, 4 * seg(t, 0.2, 0.6), t):
        sky_tear(c, t, ease_out(seg(t, 0.1, 1.4)))
        konoha(c, t, 0, 'night') if False else None
        c.drawPath(smooth([(-100, 1100), (-100, 860), (600, 820), (1300, 840), (2020, 860), (2020, 1100)], True, 0.3), P(hexc('#0a0608')))
    flash(c, 0.7 * (1 - seg(t, 0.1, 0.4)), '#ffc0e0')
    vignette(c, 0.8)

def otsutsuki(c, t, d):
    k = ease_out(seg(t, 0.0, 2.0))
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        sky_tear(c, t, 1.0)
        kinshiki(c, 1180, 700 - 200 * (1 - k), 0.42, t)
        momo_figure(c, 900, 800 - 250 * (1 - k), 0.5, t)
    vignette(c, 0.8)

def momo(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 2, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 500, 1200, [hexc('#3a1040'), hexc('#08020a')])))
        def draw():
            draw_bust(c, 'momoshiki', 960, 560, 1.3, t=t, expr='grin' if t > 2.0 else 'smirk', glow=1, blink=0, wind=0.4)
        lit(c, draw, [side_light('#e0c0ff', 0.3, True)], shadow=dark_top(0.25))
        for i in range(6):  # jutsu streaming into his palm
            ph = (t * 0.8 + i / 6) % 1
            x = 960 + (1 - ph) * (600 if i % 2 else -600)
            y = 1000 + (1 - ph) * (-400 + i * 80)
            glow_orb(c, x, y, 40 * (1 - ph) + 10, ['#ff7a20', '#80c0ff', '#a0ff80'][i % 3], 0.9)
        c.drawCircle(960, 1000, 60, P(hexc('#b8a8ff', 0.8), blur=10, blend='add'))
    vignette(c, 0.8)

def nonaruto(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#2a2a38'), hexc('#4a4a58')])
        rain(c, t, 300, 6, alpha=0.3)
        stone = smooth([(780, 1100), (800, 640), (960, 560), (1120, 640), (1140, 1100)], True, 0.3)
        c.drawPath(stone, P(shader=lin(780, 0, 1140, 0, [hexc('#6a6470'), hexc('#3a3440')])))
        c.save(); c.translate(960, 760); c.scale(1.6, 1.6)
        band = skia.Path(); band.addRect(skia.Rect(-120, -112, 120, -72))
        c.drawPath(band, P(hexc('#1b2238')))
        _plate(c, 'leaf', 1.0, 0)
        c.restore()
        c.drawPath(smooth([(820, 1060), (960, 1000), (1100, 1060), (1110, 1100), (810, 1100)], True, 0.3), P(hexc('#f47b20')))
        c.drawRect(skia.Rect(-W, 1080, 2 * W, 2 * H), P(hexc('#1a1a22')))
    vignette(c, 0.85)

def falls(c, t, d):
    with Cam(c, 1.0 + 0.04 * t / d, 0, 0, 0, 4, t):
        konoha(c, t, 0, 'night')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ff3010', 0.18), blend='add'))
        for i in range(6):
            x = 200 + i * 300
            flame_aura(c, (x, 1000), t + i, '#ff5a10', '#ffd060', 1.0, 10, 300, 260, seed=50 + i, a=0.7)
            smoke_column(c, t, x, 800, 500, 150, (40, 30, 34), 0.5, 60 + i)
        k = ease_in(seg(t, 0.5, 2.5))
        c.save(); c.translate(960, 600 + 400 * k); c.rotate(-60 * k)
        draw_figure(c, 'kakashi', 0, 0, 0.36, t=t, head_kw=dict(blink=1, expr='neutral'))
        c.restore()
    vignette(c, 0.85)

def realize(c, t, d):
    with Cam(c, 1.1 + 0.08 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 1000, 1300, [hexc('#7a2a0a'), hexc('#100404')])))
        def draw():
            draw_bust(c, S, 960, 620, 1.4, t=t, outfit='uchiha', expr='neutral', etype='dual', glow=0.4, blink=0, sad=0.8, look=(0, 2),
                      tears=ease(seg(t, 1.5, 4.0)))
        lit(c, draw, [under_light('#ff7a30', 0.4)], shadow=dark_top(0.35))
        particles(c, t, 50, '#ff9a40', 9, (0, 0, W, H), 90, (1.5, 3.5))
    vignette(c, 0.85)

def alone(c, t, d):
    k = seg(t, 0.6, 2.4)
    with Cam(c, 1.0, 0, 0, 0, 6 + 10 * seg(t, 0.5, 0.7) * (1 - k), t):
        battlefield(c, t, 0, 'dark')
        if t < 0.7:
            susanoo(c, 960, 1250, 0.9, t, col='#7a4aff', edge='#e0d0ff', wings=True, a=1 - seg(t, 0.4, 0.7))
        r = rng_for(3)
        for i in range(40):
            a_ = r.uniform(0, 6.28); v = r.uniform(200, 900) * ease_out(k)
            x, y = 960 + math.cos(a_) * v, 600 + math.sin(a_) * v
            c.save(); c.translate(x, y); c.rotate(v * 0.6)
            c.drawPath(poly([(-30, -20), (30, -26), (36, 16), (-16, 28)]), P(hexc('#9a7aff', 0.6 * (1 - k)), blend='add'))
            c.restore()
        momo_figure(c, 1300, 800, 0.38, t, 0.9)
        def figs():
            draw_figure(c, S, 800, 1060, 0.45, t=t, outfit='uchiha_adult', pose='kneel', head_kw=dict(blink=0, etype='dual', glow=0.6, expr='shout'))
        lit(c, figs, [side_light('#a080ff', 0.3, True)])
    flash(c, 0.7 * (1 - seg(t, 0.6, 1.0)) * (t > 0.6), '#c0a0ff')
    vignette(c, 0.85)

# ================================================================ TWIST
def twist(c, t, d):
    k = ease(seg(t, 0.5, 2.5))
    with Cam(c, 1.1 + 0.1 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#08060e')))
        palm(c, 960, 700, 1.4, SKIN['pale'][0], 'sun', t, k)
        light_rays(c, 960, 640, t, '#ffd060', 14, 0.2 * k, 1400, 6.28, 0)
    vignette(c, 0.85)

def twist2(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        if t < 4.0:  # flashback (sepia): dying Naruto's hand on Sasuke's
            stormy_valley(c, t, 0.3, 0.5)
            palm(c, 860, 900, 1.0, SKIN['tan'][0], None, t)
            palm(c, 1060, 860, 1.0, SKIN['pale'][0], None, t)
            k = seg(t, 0.8, 3.5)
            for i in range(10):
                ph = (t * 1.2 + i / 10) % 1
                glow_orb(c, 860 + 200 * ph, 700 - 30 * math.sin(ph * math.pi), 20, '#ffb040', 0.8 * k)
            sun_mark(c, 1060, 820, 50, t, k)
            c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#704a20', 0.35), blend='multiply'))
            vignette(c, 0.85, '#2a1404')
        else:
            c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 500, 1200, [hexc('#4a2a10'), hexc('#0a0604')])))
            k = ease(seg(t, 4.0, 6.0))
            c.saveLayer(None, P(alpha=0.5 * k))
            draw_bust(c, N, 960, 380, 1.0, t=t, expr='grin', etype='sage_fox', glow=1, blink=0)
            c.restore()
            def draw():
                draw_bust(c, S, 960, 820, 1.0, t=t, outfit='uchiha', expr='neutral', etype='dual', glow=0.5, blink=0, look=(0, -8), tears=0.6)
            lit(c, draw, [under_light('#ffb040', 0.35 * k)], shadow=dark_top(0.3))
            vignette(c, 0.8)

def together(c, t, d):
    k = ease(seg(t, 0.3, 2.0))
    with Cam(c, 1.0 + 0.08 * k, 0, 0, 0, 4 + 8 * k, t):
        battlefield(c, t, 0, 'dark')
        c.saveLayer(None, P(alpha=0.45))
        draw_figure(c, N, 960, 1100, 0.7, t=t, wind=1, outfit='naruto_jacket', head_kw=dict(blink=0, etype='sage_fox', glow=1, expr='shout'))
        c.restore()
        flame_aura(c, (960, 1100), t, '#ff8a10', '#ffe070', 1.3, 20, 800, 500, seed=4, a=0.6 * k)
        def figs():
            draw_figure(c, S, 960, 1080, 0.55, t=t, arm=1, wind=1, outfit='uchiha_adult', head_kw=dict(blink=0, etype='dual', glow=1, expr='shout', angry=1))
        lit(c, figs, [side_light('#a080ff', 0.35, True), under_light('#ffb040', 0.3)])
        hx, hy = 960 + 0.55 * 440, 1080 - 0.55 * 650
        rasengan(c, hx, hy, 80 + 40 * k, t)
        chidori(c, hx, hy, 110 + 50 * k, t, black=True)
    vignette(c, 0.8)

def win(c, t, d):
    e = ease_out(seg(t, 0.0, 1.2))
    with Cam(c, 1.0, 0, 0, 0, 16 * (1 - e), t):
        sky_tear(c, t, 1.0)
        c.saveLayer(None, P(alpha=1 - e))
        momo_figure(c, 960, 900, 0.5, t)
        c.restore()
        glow_orb(c, 960, 560, 200 + 900 * e, '#fff0c0', 1 - e * 0.5)
        shockwave(c, 960, 560, 100 + 1800 * e, 1 - e, '#ffffff', 40)
    flash(c, 0.95 * (1 - seg(t, 0.0, 0.35)))
    vignette(c, 0.75)

def fade_shot(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'dawn')
        def figs():
            draw_figure(c, S, 960, 1060, 0.55, t=t, pose='kneel', outfit='uchiha_adult', head_kw=dict(blink=0, etype='dual', glow=0.3, sad=0.6, expr='smirk'))
        c.saveLayer(None, P(alpha=1 - 0.4 * seg(t, 0.5, d)))
        lit(c, figs, [side_light('#ffd8a0', 0.35, False)])
        c.restore()
        dissolveish = seg(t, 0.5, d)
        r = rng_for(4)
        for i in range(int(120 * dissolveish)):
            x = 960 + r.uniform(-140, 140); y = 1060 - r.uniform(0, 500) - (t * 80 + i * 13) % 300
            c.drawCircle(x, y, r.uniform(2, 6), P(hexc('#ffe0a0', 0.7), blend='add'))
        sun_mark(c, 1110, 760, 30, t, 1 - 0.8 * seg(t, 0.3, d))
    vignette(c, 0.75)

# ================================================================ ENDING
def rinne(c, t, d):
    k = ease(seg(t, 1.5, 4.5))
    with Cam(c, 1.2 - 0.15 * ease(t / d), 0, 0, 0, 2, t):
        if t < 2.2:
            c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#06040a')))
            def draw():
                c.save(); c.translate(960 - 48 * 4.5, 600); c.scale(4.5, 4.5)
                draw_head(c, S, t=t, expr='neutral', etype='dual', glow=1, blink=0)
                c.restore()
            lit(c, draw, [], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.5), hexc('#000000', 0.0), hexc('#000000', 0.5)], [0, 0.5, 1]))
            for i in range(4):
                rr = 120 + ((t * 300 + i * 120) % 600)
                c.drawCircle(960 + 48 * 0, 600, rr, P(hexc('#c8b8ff', 0.35 * (1 - rr / 720)), stroke=8, blend='add'))
        else:
            valley_of_end(c, t, 0)
            rinne_light(c, t, k)
            def figs():
                draw_figure(c, N, 900, 1060, 0.45, t=t, pose='kneel', outfit='naruto_jacket', head_kw=dict(blink=1, expr='neutral'))
            lit(c, figs, [side_light('#d8ffe8', 0.4 * k, True)])
    flash(c, 0.6 * (1 - seg(t, 2.2, 2.6)) * (t > 2.2), '#d8ffe8')
    vignette(c, 0.8)

def wake(c, t, d):
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ffd8a0', 0.12), blend='add'))
        light_rays(c, 1300, 200, t, '#fff0c8', 12, 0.14, 1600, 1.2, 140)
        def draw():
            draw_bust(c, N, 960, 560, 1.25, t=t, expr='neutral', blink=1 if t < 1.0 else 0, look=(0, 8), sad=0.4)
        lit(c, draw, [side_light('#fff0c8', 0.35, False)])
        c.save(); c.translate(960, 980); c.scale(1.5, 1.5)
        band = skia.Path(); band.addRect(skia.Rect(-110, -112, 110, -72))
        c.drawPath(band, P(hexc('#1b2238')))
        _plate(c, 'leaf_slash', 1.0, 0)
        c.restore()
    vignette(c, 0.7)

def wake2(c, t, d):
    with Cam(c, 1.15 + 0.06 * t / d, 0, 0, 0, 0, t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ffd8a0', 0.12), blend='add'))
        def draw():
            draw_bust(c, N, 960, 600, 1.4, t=t, expr='grin' if t > 1.6 else 'sad', blink=0, look=(0, 6), tears=1.0, sad=0.8)
        lit(c, draw, [side_light('#fff0c8', 0.35, False)])
    vignette(c, 0.7)

def outro(c, t, d):
    with Cam(c, 1.0 + 0.06 * ease(t / d), 0, 0, 0, 0, t):
        valley_of_end(c, t, 0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#ff9a50', 0.3), hexc('#401020', 0.35)]), blend='multiply'))
        light_rays(c, 960, 300, t, '#ffd8a0', 14, 0.15, 1600, 2.0, 90)
        def figs():
            draw_figure(c, N, 900, 1060, 0.48, t=t, back=True, wind=0.6, outfit='naruto_jacket')
        lit(c, figs, [], shadow=lin(0, 0, 0, H, [hexc('#1a0a08', 0.5), hexc('#1a0a08', 0.5)]))
        k = ease(seg(t, 1.0, 4.0)) * (1 - seg(t, 6.0, 8.5))
        c.saveLayer(None, P(alpha=0.35 * k))
        draw_figure(c, S, 1040, 1060, 0.48, t=t, back=True, wind=0.6, outfit='uchiha_adult')
        c.restore()
        particles(c, t, 40, '#fff0c8', 31, (0, 0, W, H), 20, (1, 2.5), 0.5)
    vignette(c, 0.7)
    flash(c, ease(seg(t, d - 1.0, d)), '#000000')

SHOTS = {
    'hook': (hook, 'cut'), 'hook2': (hook2, 'flash'), 'clash': (clash, 'cut'), 'fall': (fall, 'cut'), 'words': (words, 'fade'),
    'rain': (rain_shot, 'fade'), 'haunt': (haunt, 'fade'), 'kakashi': (kakashi, 'fade'), 'sakura': (sakura, 'fade'),
    'hinata': (hinata, 'fade'), 'hinata2': (hinata2, 'fade'), 'revolution': (revolution, 'flash'), 'feared': (feared, 'fade'),
    'nations': (nations, 'fade'), 'leaders': (leaders, 'cut'), 'war': (war, 'flash'), 'sky': (sky_shot, 'flash'),
    'otsutsuki': (otsutsuki, 'cut'), 'momo': (momo, 'cut'), 'nonaruto': (nonaruto, 'fade'), 'falls': (falls, 'flash'),
    'realize': (realize, 'cut'), 'alone': (alone, 'cut'), 'twist': (twist, 'fade'), 'twist2': (twist2, 'fade'),
    'together': (together, 'flash'), 'win': (win, 'flash'), 'fade': (fade_shot, 'fade'), 'rinne': (rinne, 'fade'),
    'wake': (wake, 'fade'), 'wake2': (wake2, 'cut'), 'outro': (outro, 'fade'),
}

def focus(shot, t, d):
    from vertical import pan
    if shot == 'rain':
        return pan(900, 1080, t, d, 0.5, d - 0.5)
    if shot == 'leaders':
        return 480 if t < d / 3 else (960 if t < 2 * d / 3 else 1440)
    if shot == 'otsutsuki':
        return pan(900, 1180, t, d, 1.0, d)
    if shot == 'alone':
        return pan(800, 1250, t, d, 1.0, d)
    if shot == 'twist2' and t < 4.0:
        return 960
    if shot == 'outro':
        return 960
    if shot == 'rinne' and t < 2.2:
        return 960 - 48 * 4.5 + 48 * 4.5
    return 960
