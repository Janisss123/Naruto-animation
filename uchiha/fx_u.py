"""Extra effects/environments for 'What If Naruto Was Born an Uchiha?'."""
import math
import skia
from gfx import *
from fx import *
from chars import *


def susanoo(c, x, yb, s, t, col='#ff7a1a', edge='#ffe08a', build=1.0, fox=False, sword=1.0, a=1.0, wings=False):
    """Giant ethereal chakra warrior. (x, yb) = base (waist level), s = scale (1 -> ~900px tall).
    build 0..1 reveals the ribcage then the armor."""
    c.save(); c.translate(x, yb); c.scale(s, s)
    fl = 1 + 0.03 * math.sin(t * 9)
    fill = P(hexc(col, 0.30 * a), blend='add')
    glow = P(hexc(col, 0.55 * a), stroke=26, blur=18, blend='add')
    rim = P(hexc(edge, 0.9 * a), stroke=6, blend='add')

    def part(path):
        c.drawPath(path, glow); c.drawPath(path, fill); c.drawPath(path, rim)

    # nine tails behind (fox version)
    if fox:
        for k in range(9):
            ang = -170 + k * 20 + 6 * math.sin(t * 2 + k)
            r = math.radians(ang)
            L = 760 + 60 * math.sin(t * 3 + k * 0.7)
            p = skia.Path(); p.moveTo(0, -150)
            cx_, cy_ = math.cos(r) * L * 0.55, -150 + math.sin(r) * L * 0.55 - 120
            ex, ey = math.cos(r + 0.25 * math.sin(t + k)) * L, -150 + math.sin(r) * L
            p.quadTo(cx_, cy_, ex, ey)
            c.drawPath(p, P(hexc(col, 0.6 * a * build), stroke=120, blur=26, blend='add'))
            c.drawPath(p, P(hexc(col, 0.35 * a * build), stroke=70, blend='add'))
            c.drawPath(p, P(hexc(edge, 0.8 * a * build), stroke=14, blur=4, blend='add'))
    if wings:
        for sd in (-1, 1):
            w = smooth([(sd * 160, -560), (sd * 520, -820), (sd * 700, -600), (sd * 620, -260), (sd * 380, -320)], True, 0.35)
            part(w)
    # ribcage stage
    rib_a = min(1.0, build * 2)
    for k in range(6):
        y = -520 + k * 70
        for sd in (-1, 1):
            p = skia.Path(); p.moveTo(0, y); p.quadTo(sd * 260, y - 40, sd * 230, y + 60)
            c.drawPath(p, P(hexc(edge, 0.7 * a * rib_a), stroke=18, blur=3, blend='add'))
    c.drawLine(0, -640, 0, -60, P(hexc(edge, 0.8 * a * rib_a), stroke=24, blur=3, blend='add'))
    arm_ = max(0.0, (build - 0.35) / 0.65)
    if arm_ > 0:
        c.saveLayer(None, P(alpha=arm_))
        # torso armor
        part(smooth([(-180, -620), (180, -620), (230, -380), (170, -60), (0, 10), (-170, -60), (-230, -380)], True, 0.3))
        for k in range(4):
            c.drawLine(-170 + k * 8, -470 + k * 100, 170 - k * 8, -470 + k * 100, P(hexc(edge, 0.5 * a), stroke=5, blend='add'))
        # pauldrons
        for sd in (-1, 1):
            part(smooth([(sd * 150, -650), (sd * 360, -700), (sd * 430, -560), (sd * 330, -470), (sd * 170, -520)], True, 0.35))
        # arms
        part(smooth([(-330, -560), (-430, -330), (-400, -120), (-330, -130), (-330, -340), (-260, -520)], True, 0.3))
        sw_ang = -35 + 25 * math.sin(t * 0.8) if sword else 0
        c.save(); c.translate(330, -540); c.rotate(sw_ang)
        part(smooth([(0, -20), (120, 180), (90, 380), (20, 380), (30, 200), (-60, 40)], True, 0.3))
        if sword:
            blade = poly([(40, 380), (80, 380), (110, 380 - 1000 * sword), (60, 360 - 1100 * sword), (10, 380 - 1000 * sword)])
            c.drawPath(blade, P(hexc(col, 0.5 * a), blur=20, blend='add'))
            c.drawPath(blade, P(hexc(edge, 0.85 * a), blend='add'))
        c.restore()
        # head / helmet
        c.save(); c.translate(0, -770)
        if fox:
            for sd in (-1, 1):
                part(poly([(sd * 60, -120), (sd * 170, -330), (sd * 200, -90)]))
            part(smooth([(-170, -140), (0, -190), (170, -140), (190, 20), (90, 160), (0, 230), (-90, 160), (-190, 20)], True, 0.4))
        else:
            for sd in (-1, 1):
                part(smooth([(sd * 40, -150), (sd * 190, -320), (sd * 230, -300), (sd * 120, -120)], True, 0.3))
            part(smooth([(-160, -150), (0, -200), (160, -150), (180, 40), (100, 150), (0, 190), (-100, 150), (-180, 40)], True, 0.4))
            c.drawLine(-120, 80, 120, 80, P(hexc(edge, 0.7 * a), stroke=8, blend='add'))
        for sd in (-1, 1):
            e = smooth([(sd * 30, -10), (sd * 90, -40), (sd * 130, -10), (sd * 80, 10)], True, 0.4)
            c.drawPath(e, P(hexc('#ffffff', a), blend='add'))
            c.drawPath(e, P(hexc(edge, a), stroke=10, blur=8, blend='add'))
        c.restore()
        c.restore()
    c.restore()


def kurama_full(c, x, y, s, t, alpha=1.0, glow=1.0):
    """Nine-Tails full body silhouette (side-ish), feet at y."""
    c.save(); c.translate(x, y); c.scale(s, s)
    col = hexc('#e8581a', alpha)
    dark = hexc('#8a2a08', alpha)
    for k in range(9):
        ang = math.radians(-160 + k * 16 + 8 * math.sin(t * 1.5 + k))
        p = skia.Path(); p.moveTo(300, -500)
        p.cubicTo(300 + math.cos(ang) * 400, -500 + math.sin(ang) * 300, 300 + math.cos(ang) * 900, -500 + math.sin(ang) * 700,
                  300 + math.cos(ang) * 1150, -500 + math.sin(ang) * 900)
        c.drawPath(p, P(dark, stroke=150))
        c.drawPath(p, P(col, stroke=110))
    body = smooth([(-450, -900), (-250, -1050), (100, -950), (400, -700), (420, -300), (300, 0), (150, 0), (120, -260),
                   (-100, -300), (-160, 0), (-320, 0), (-330, -400), (-500, -650)], True, 0.35)
    c.drawPath(body, P(hexc('#1a0402', alpha), stroke=24)); c.drawPath(body, P(col))
    head = smooth([(-760, -980), (-560, -1120), (-380, -1200), (-250, -1080), (-300, -880), (-520, -820), (-720, -880)], True, 0.35)
    c.drawPath(head, P(hexc('#1a0402', alpha), stroke=20)); c.drawPath(head, P(col))
    for ex in (-380, -290):
        c.drawPath(poly([(ex - 40, -1180), (ex + 20, -1420), (ex + 70, -1150)]), P(col))
    eye = smooth([(-560, -1040), (-480, -1080), (-420, -1050), (-490, -1015)], True, 0.4)
    c.drawPath(eye, P(hexc('#ff2a10', glow), blur=20, blend='add'))
    c.drawPath(eye, P(hexc('#ffd040', alpha)))
    c.drawLine(-490, -1070, -490, -1020, P(hexc('#110000', alpha), stroke=8))
    c.drawPath(smooth([(-760, -930), (-600, -900), (-560, -860)], False), P(hexc('#fff0e0', alpha), stroke=10))
    c.restore()


def uchiha_compound(c, t, px=0.0, mood='night', fire=0.0):
    if mood == 'night':
        sky(c, [hexc('#04050c'), hexc('#121a34'), hexc('#24304e')])
        stars(c, 8, 200, 0.8, t)
        moon(c, 1480 + px * 0.05, 230, 110, ga=0.5)
    elif mood == 'blood':
        sky(c, [hexc('#0a0204'), hexc('#3a0610'), hexc('#7a1018')])
        moon(c, 1480 + px * 0.05, 230, 130, col='#ff4030', glow='#ff2010', ga=0.6)
    else:
        sky(c, [hexc('#3a2a5a'), hexc('#b06a6a'), hexc('#ffc890')])
        c.drawCircle(1400, 700, 300, P(shader=rad(1400, 700, 500, [hexc('#fff0c0', 0.8), hexc('#fff0c0', 0)])))
    clouds(c, t, (90, 90, 120) if mood != 'blood' else (120, 30, 40), 0.3, 10, -100, 500, 6)
    mountains(c, 620, hexc('#0e1020') if mood != 'day' else hexc('#4a3a5a'), 31, 80, 160, px * 0.15)
    r = rng_for(51)
    wall = hexc('#1a1c2a') if mood != 'day' else hexc('#5a4a50')
    roofc = hexc('#141622') if mood != 'day' else hexc('#3a2a34')
    x = -300 + px * 0.5
    while x < W + 300:
        w = r.uniform(240, 380); h = r.uniform(170, 250)
        base = 860
        c.drawRect(skia.Rect(x, base - h, x + w, base), P(wall))
        c.drawPath(poly([(x - 40, base - h + 10), (x + w * 0.5, base - h - 90), (x + w + 40, base - h + 10)]), P(roofc))
        c.drawRect(skia.Rect(x - 40, base - h + 4, x + w + 40, base - h + 18), P(mix(roofc, hexc('#000000'), 0.3)))
        for k in range(2):
            wx = x + 40 + k * (w - 120)
            c.drawRect(skia.Rect(wx, base - h + 60, wx + 70, base - h + 130), P(hexc('#ffcf80', 0.75 if mood != 'day' and r.random() < 0.6 else 0.15)))
        uchiha_fan(c, x + w / 2, base - h * 0.45, 0.55)
        x += w + r.uniform(40, 90)
    # wall + lanterns
    c.drawRect(skia.Rect(-W, 860, 2 * W, 960), P(mix(wall, hexc('#000000'), 0.25)))
    for i in range(12):
        lx = (i * 180 + px * 0.8) % (W + 400) - 200
        c.drawLine(lx, 860, lx, 800, P(hexc('#2a1a1a'), stroke=4))
        c.drawOval(skia.Rect(lx - 18, 770, lx + 18, 820), P(hexc('#e03a2a')))
        c.drawCircle(lx, 795, 40, P(hexc('#ff7a40', 0.25), blur=14, blend='add'))
    c.drawRect(skia.Rect(-W, 960, 2 * W, 2 * H), P(hexc('#121420') if mood != 'day' else hexc('#5a4a44')))
    if fire > 0:
        for i in range(8):
            fx_ = 100 + i * 250
            flame_aura(c, (fx_, 900), t + i, '#ff5a10', '#ffd060', 1.0, 10, 300 * fire, 260, seed=60 + i, a=0.6 * fire)
            smoke_column(c, t, fx_, 700, 500 * fire, 150, (40, 30, 34), 0.5 * fire, 70 + i)


def valley_of_end(c, t, px=0.0):
    sky(c, [hexc('#2a3448'), hexc('#5a6478'), hexc('#8a90a0')])
    clouds(c, t, (140, 140, 160), 0.6, 30, -100, 700, 12, 1.2)
    c.drawRect(skia.Rect(760 + px * 0.3, 300, 1160 + px * 0.3, 1200), P(shader=lin(0, 300, 0, 1080, [hexc('#c8d8ec'), hexc('#8aa0c0')])))
    for k in range(14):
        xx = 770 + px * 0.3 + k * 28
        yy = (t * 900 + k * 137) % 800 + 300
        c.drawLine(xx, yy, xx, yy + 120, P(hexc('#ffffff', 0.5), stroke=5))
    c.drawOval(skia.Rect(600 + px * 0.3, 960, 1320 + px * 0.3, 1100), P(hexc('#ffffff', 0.5), blur=30))
    for sd, ccol in ((-1, '#4a4a54'), (1, '#3e3e48')):
        bx = 960 + sd * 520 + px * 0.35
        c.drawPath(smooth([(bx - 260, 1100), (bx - 230, 500), (bx - 180, 260), (bx, 200), (bx + 180, 260), (bx + 230, 500), (bx + 260, 1100)], True, 0.3), P(hexc(ccol)))
        c.drawCircle(bx, 160, 110, P(hexc(ccol)))
        if sd == 1:  # Madara: wild hair
            for k in range(9):
                a_ = math.radians(200 + k * 18)
                c.drawPath(poly([(bx + math.cos(a_) * 90, 150 + math.sin(a_) * 90), (bx + math.cos(a_) * 200, 170 + math.sin(a_) * 170),
                                 (bx + math.cos(a_ + 0.2) * 90, 150 + math.sin(a_ + 0.2) * 90)]), P(hexc(ccol)))
        c.drawRect(skia.Rect(bx - 40, 220, bx + 40, 260), P(hexc('#2a2a32')))
        c.drawLine(bx - 140, 520, bx - 40, 640, P(hexc('#2a2a32'), stroke=18))
        c.drawLine(bx + 140, 520, bx + 40, 640, P(hexc('#2a2a32'), stroke=18))
    c.drawRect(skia.Rect(-W, 1000, 2 * W, 2 * H), P(hexc('#6a86a8')))
    fog(c, t, (220, 230, 240), 0.35, 960, 40)


def baby(c, x, y, s, t, seal=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    wrap = smooth([(-170, -40), (-120, -150), (60, -170), (200, -60), (190, 80), (40, 150), (-150, 110)], True, 0.4)
    c.drawPath(wrap, P(OUT, stroke=8)); c.drawPath(wrap, P(shader=lin(0, -170, 0, 150, [hexc('#f2f0ec'), hexc('#c8c4bc')])))
    uchiha_fan(c, 80, 40, 0.5)
    head = smooth([(-200, -60), (-170, -170), (-80, -200), (-20, -150), (-20, -40), (-100, 10)], True, 0.45)
    c.drawPath(head, P(OUT, stroke=7)); c.drawPath(head, P(SKIN['tan'][0]))
    for k in range(5):
        c.drawPath(poly([(-150 + k * 25, -190), (-140 + k * 25, -250 - (k % 2) * 20), (-125 + k * 25, -185)]), P(hexc('#f6c12c')))
    c.drawPath(smooth([(-150, -110), (-130, -118), (-110, -110)], False), P(OUT, stroke=4))
    c.drawPath(smooth([(-80, -110), (-60, -118), (-40, -110)], False), P(OUT, stroke=4))
    for k in range(3):
        c.drawLine(-170, -80 + k * 12, -145, -78 + k * 12, P(OUT, stroke=3))
        c.drawLine(-55, -80 + k * 12, -30, -78 + k * 12, P(OUT, stroke=3))
    if seal > 0:
        c.save(); c.translate(40, 20); c.rotate(t * 90)
        sp = skia.Path()
        for k in range(120):
            a_ = k / 119 * 6 * math.pi; r_ = 4 + k / 119 * 80 * seal
            (sp.moveTo if k == 0 else sp.lineTo)(math.cos(a_) * r_, math.sin(a_) * r_)
        c.drawPath(sp, P(hexc('#ffb040', 0.9), stroke=5, blur=2, blend='add'))
        for k in range(8):
            a_ = k * math.pi / 4
            c.drawLine(math.cos(a_) * 90 * seal, math.sin(a_) * 90 * seal, math.cos(a_) * 120 * seal, math.sin(a_) * 120 * seal,
                       P(hexc('#ffd080', 0.9), stroke=5, blend='add'))
        c.restore()
    c.restore()


def hokage_hat(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    hat = poly([(-260, 40), (0, -150), (260, 40), (230, 60), (-230, 60)])
    c.drawPath(hat, P(OUT, stroke=8)); c.drawPath(hat, P(shader=lin(0, -150, 0, 60, [hexc('#ffffff'), hexc('#d8d8d8')])))
    band = poly([(-90, -80), (0, -150), (90, -80), (70, -64), (-70, -64)])
    c.drawPath(band, P(hexc('#c81a1a')))
    c.drawPath(smooth([(-30, -100), (0, -128), (30, -100), (0, -86)], True, 0.4), P(hexc('#ffffff')))
    c.restore()


def big_crow(c, x, y, s, t, eye=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    flap = math.sin(t * 10)
    for sd in (-1, 1):
        wing = smooth([(0, 0), (sd * 200, -120 - 120 * flap), (sd * 420, -60 - 160 * flap), (sd * 300, 40), (sd * 120, 50)], True, 0.35)
        c.drawPath(wing, P(hexc('#07060a')))
        for k in range(4):
            c.drawLine(sd * (180 + k * 60), -60 - 100 * flap + k * 20, sd * (240 + k * 60), 10 + k * 8, P(hexc('#1a1a26'), stroke=6))
    body = smooth([(-60, -40), (60, -40), (80, 80), (0, 200), (-80, 80)], True, 0.4)
    c.drawPath(body, P(hexc('#07060a')))
    head = smooth([(-55, -150), (40, -160), (70, -90), (0, -30), (-60, -70)], True, 0.4)
    c.drawPath(head, P(hexc('#07060a')))
    c.drawPath(poly([(50, -120), (140, -100), (55, -85)]), P(hexc('#1a1a20')))
    if eye:
        c.drawCircle(20, -110, 30, P(hexc('#ff2010', 0.7), blur=14, blend='add'))
        c.drawCircle(20, -110, 16, P(hexc('#d0121a')))
        c.drawCircle(20, -110, 5, P(hexc('#110000')))
        for k in range(3):
            a_ = t * 4 + k * 2.09
            c.drawCircle(20 + math.cos(a_) * 10, -110 + math.sin(a_) * 10, 3, P(hexc('#110000')))
    c.restore()


def sharingan_eye_xl(c, x, y, r, t, kind='sharingan', glow=1.0):
    """Huge isolated eye for transitions."""
    c.drawCircle(x, y, r * 1.6, P(hexc('#ff1010', 0.35 * glow), blur=r * 0.4, blend='add'))
    c.save(); c.translate(x, y); s = r / 20.0
    cfg = dict(eye='#d0121a', eye_dark='#5a0408', eye_shape='round')
    c.scale(s, s)
    c.drawOval(skia.Rect(-40, -22, 40, 22), P(hexc('#fbf8f4')))
    c.restore()
    draw_eye(c, x, y, 1, dict(eye='#d0121a', eye_dark='#5a0408', eye_shape='round'), (0, 0), 0, kind, 0, t, glow, r / 20.0)
