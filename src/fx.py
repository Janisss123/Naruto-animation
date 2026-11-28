"""Effects and environments."""
import math, random
import skia
from gfx import *

def rng_for(seed):
    return random.Random(seed)

# ------------------------------------------------------------ sky / atmosphere
def sky(c, cols, pos=None, y0=0, y1=H):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, y0, 0, y1, cols, pos)))

def stars(c, seed=3, n=160, alpha=1.0, t=0.0):
    r = rng_for(seed)
    for i in range(n):
        x, y = r.uniform(-200, W + 200), r.uniform(-100, H * 0.6)
        tw = 0.5 + 0.5 * math.sin(t * r.uniform(1, 4) + i)
        c.drawCircle(x, y, r.uniform(0.8, 2.2), P(hexc('#ffffff', alpha * (0.3 + 0.7 * tw))))

def moon(c, x, y, r, col='#f4f0e0', glow='#a0b8ff', ga=0.5):
    c.drawCircle(x, y, r * 3, P(shader=rad(x, y, r * 3, [hexc(glow, ga), hexc(glow, 0)])))
    c.drawCircle(x, y, r, P(hexc(col)))
    c.drawCircle(x - r * 0.3, y - r * 0.2, r * 0.25, P(hexc('#000000', 0.06)))
    c.drawCircle(x + r * 0.35, y + r * 0.3, r * 0.18, P(hexc('#000000', 0.06)))

def clouds(c, t, tint=(200, 200, 220), alpha=0.6, speed=20, y=0, h=H, seed=5, scale=1.0, blend=None):
    img = noise_image('cloud', 512, 6, seed, tint, 2.2, -0.15)
    draw_noise_layer(c, img, -W, y, 1400 * scale, 900 * scale, alpha, blend, (t * speed, 0))

def fog(c, t, col=(220, 220, 235), alpha=0.35, y=H * 0.6, speed=30, seed=11):
    img = noise_image('fog', 512, 5, seed, col, 1.8, -0.1)
    c.save(); c.clipRect(skia.Rect(-W, y - 200, 2 * W, 2 * H))
    draw_noise_layer(c, img, -W, y - 200, 1600, 500, alpha, None, (t * speed, 0))
    c.restore()

def rain(c, t, density=500, angle=12, col='#b8c8ff', alpha=0.45, speed=1900, seed=7, length=55, width=1.6, area=None):
    r = rng_for(seed)
    x0, y0, x1, y1 = area or (-200, -100, W + 200, H + 100)
    dx = math.sin(math.radians(angle)); dy = math.cos(math.radians(angle))
    pth = skia.Path()
    for i in range(density):
        bx = r.uniform(x0, x1); by = r.uniform(y0, y1); sp = speed * r.uniform(0.7, 1.3)
        L = length * r.uniform(0.6, 1.3)
        yy = (by + t * sp) % (y1 - y0 + 200) + y0 - 100
        xx = bx + (yy - by) * dx / dy * 0.0 + t * sp * dx
        xx = (xx - x0) % (x1 - x0) + x0
        pth.moveTo(xx, yy); pth.lineTo(xx - dx * L, yy - dy * L)
    c.drawPath(pth, P(hexc(col, alpha), stroke=width, cap='butt'))

def splashes(c, t, y_floor, n=40, seed=9, col='#d0dcff'):
    r = rng_for(seed)
    for i in range(n):
        x = r.uniform(0, W); ph = (t * r.uniform(1.5, 3) + r.random()) % 1
        rr = ph * 22
        c.drawOval(skia.Rect(x - rr, y_floor + r.uniform(0, 120) - rr * 0.25, x + rr, y_floor + r.uniform(0, 120) + rr * 0.25),
                   P(hexc(col, 0.5 * (1 - ph)), stroke=1.5))

def jag_path(x0, y0, x1, y1, seed, rough=0.18, depth=6):
    r = rng_for(seed)
    pts = [(x0, y0), (x1, y1)]
    disp = math.hypot(x1 - x0, y1 - y0) * rough
    for d in range(depth):
        np_ = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) + 1e-6
            off = r.uniform(-disp, disp)
            np_ += [(mx - dy / L * off, my + dx / L * off), b]
        pts = np_
        disp *= 0.55
    return pts

def lightning(c, x0, y0, x1, y1, seed, col='#cfe0ff', core='#ffffff', width=5, alpha=1.0, branches=4, glow=True):
    pts = jag_path(x0, y0, x1, y1, seed)
    main = poly(pts, close=False)
    paths = [(main, width)]
    r = rng_for(seed + 99)
    for b in range(branches):
        i = r.randint(len(pts) // 5, len(pts) - 2)
        bx, by = pts[i]
        L = math.hypot(x1 - x0, y1 - y0) * r.uniform(0.15, 0.35)
        ang = math.atan2(y1 - y0, x1 - x0) + r.uniform(-0.9, 0.9)
        bp = jag_path(bx, by, bx + math.cos(ang) * L, by + math.sin(ang) * L, seed + b * 7, 0.25, 4)
        paths.append((poly(bp, close=False), width * 0.5))
    for pth, w in paths:
        if glow:
            c.drawPath(pth, P(hexc(col, 0.55 * alpha), stroke=w * 6, blur=w * 3, blend='add'))
        c.drawPath(pth, P(hexc(col, alpha), stroke=w * 1.6, blend='add'))
        c.drawPath(pth, P(hexc(core, alpha), stroke=w * 0.7))

def flash(c, a, col='#ffffff'):
    if a > 0:
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc(col, a)))

VIEW = None  # (cx, cy, radius) override for vertical framing

def vignette(c, a=0.7, col='#000000'):
    cx, cy, r = VIEW if VIEW else (W / 2, H / 2, W * 0.75)
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(cx, cy, r, [hexc(col, 0), hexc(col, 0), hexc(col, a)], [0, 0.55, 1])))

def grade(c, col, a, blend='overlay'):
    c.drawRect(skia.Rect(0, 0, W, H), P(hexc(col, a), blend=blend))

def light_rays(c, x, y, t, col='#ffe8b0', n=14, alpha=0.18, length=2200, spread=1.2, base_ang=90):
    r = rng_for(4)
    for i in range(n):
        a = math.radians(base_ang) + (i / n - 0.5) * spread + math.sin(t * 0.3 + i) * 0.02
        w = r.uniform(0.01, 0.05)
        p = poly([(x, y), (x + math.cos(a - w) * length, y + math.sin(a - w) * length), (x + math.cos(a + w) * length, y + math.sin(a + w) * length)])
        c.drawPath(p, P(hexc(col, alpha * r.uniform(0.4, 1)), blur=18, blend='add'))

def speed_lines(c, cx, cy, t, col='#ffffff', n=90, alpha=0.6, r0=380, seed=1, width=6):
    r = rng_for(seed + int(t * 30))
    for i in range(n):
        a = r.uniform(0, 6.283)
        rr = r0 * r.uniform(0.8, 1.5)
        L = r.uniform(400, 1400)
        w = r.uniform(1, width)
        x0, y0 = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        x1, y1 = cx + math.cos(a) * (rr + L), cy + math.sin(a) * (rr + L)
        nx, ny = -math.sin(a) * w, math.cos(a) * w
        c.drawPath(poly([(x0, y0), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny)]), P(hexc(col, alpha * r.uniform(0.4, 1))))

def motion_lines(c, t, angle=0, col='#ffffff', n=60, alpha=0.4, seed=2):
    r = rng_for(seed)
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    for i in range(n):
        off = r.uniform(-H, H)
        pos = (r.uniform(0, 3000) + t * r.uniform(2500, 5000)) % 3600 - 1200
        L = r.uniform(200, 700)
        x0 = W / 2 + ca * pos - sa * off; y0 = H / 2 + sa * pos + ca * off
        c.drawLine(x0, y0, x0 + ca * L, y0 + sa * L, P(hexc(col, alpha * r.uniform(0.3, 1)), stroke=r.uniform(1, 4)))

def particles(c, t, n=80, col='#ffb060', seed=3, area=(0, 0, W, H), rise=80, size=(1.5, 4), alpha=0.8, blend='add', drift=20):
    r = rng_for(seed)
    x0, y0, x1, y1 = area
    for i in range(n):
        bx, by = r.uniform(x0, x1), r.uniform(y0, y1)
        sp = r.uniform(0.5, 1.5) * rise
        y = (by - t * sp - y0) % (y1 - y0) + y0
        x = bx + math.sin(t * r.uniform(0.5, 2) + i) * drift
        s = r.uniform(*size)
        fl = 0.6 + 0.4 * math.sin(t * 6 + i)
        c.drawCircle(x, y, s * 2.5, P(hexc(col, alpha * 0.3 * fl), blur=s * 2, blend=blend))
        c.drawCircle(x, y, s, P(hexc(col, alpha * fl), blend=blend))

def shockwave(c, x, y, r, a, col='#ffffff', w=30, squash=1.0):
    if a <= 0:
        return
    rect = skia.Rect(x - r, y - r * squash, x + r, y + r * squash)
    c.drawOval(rect, P(hexc(col, a * 0.5), stroke=w * 2.2, blur=w, blend='add'))
    c.drawOval(rect, P(hexc(col, a), stroke=w * 0.4, blend='add'))

def glow_orb(c, x, y, r, col, a=1.0):
    c.drawCircle(x, y, r * 2.4, P(shader=rad(x, y, r * 2.4, [hexc(col, 0.5 * a), hexc(col, 0)]), blend='add'))
    c.drawCircle(x, y, r, P(shader=rad(x, y, r, [hexc('#ffffff', a), hexc(col, 0.9 * a), hexc(col, 0)], [0, 0.4, 1]), blend='add'))

def rasengan(c, x, y, r, t, outer='#4aa8ff', inner='#ffffff', dark=None, a=1.0):
    """Spiralling chakra sphere; dark= core color for the black/crimson version."""
    glow_orb(c, x, y, r * 1.5, outer, a)
    c.save(); c.translate(x, y)
    for k in range(12):
        c.save(); c.rotate(t * 720 + k * 30 + k * k * 7)
        sw = r * (0.55 + 0.45 * ((k * 37) % 10) / 10)
        p = skia.Path()
        p.addArc(skia.Rect(-sw, -sw * 0.6, sw, sw * 0.6), 0, 200)
        c.drawPath(p, P(hexc(inner if k % 3 == 0 else outer, 0.75 * a), stroke=r * 0.06 + 2, blend='add'))
        c.restore()
    if dark:
        c.drawCircle(0, 0, r * 0.55, P(shader=rad(0, 0, r * 0.55, [hexc('#000000', a), hexc(dark, a * 0.9), hexc(dark, 0)], [0, 0.6, 1])))
        for k in range(8):
            c.save(); c.rotate(-t * 900 + k * 45)
            p = skia.Path(); p.addArc(skia.Rect(-r * 0.5, -r * 0.3, r * 0.5, r * 0.3), 0, 160)
            c.drawPath(p, P(hexc('#ff2a3a', 0.8 * a), stroke=3, blend='add'))
            c.restore()
    else:
        c.drawCircle(0, 0, r * 0.35, P(hexc('#ffffff', 0.9 * a), blur=r * 0.15))
    c.restore()

def chidori(c, x, y, r, t, col='#9fd0ff', a=1.0, black=False):
    glow_orb(c, x, y, r * 0.9, '#5a7cff' if not black else '#6a2aff', a)
    fr = int(t * 30)
    for k in range(9):
        ang = (k / 9) * 6.283 + (fr % 7) * 0.4
        L = r * (1.2 + 0.8 * ((fr * 13 + k * 7) % 10) / 10)
        lightning(c, x, y, x + math.cos(ang) * L, y + math.sin(ang) * L, fr * 31 + k, col='#3a1a6a' if black else col,
                  core='#ffffff' if not black else '#d8c8ff', width=2.4, alpha=a, branches=1, glow=(k % 2 == 0))

def flame_aura(c, base, t, col='#ff8a1a', core='#ffe070', scale=1.0, n=26, height=260, width=420, seed=1, a=1.0, dark=False):
    """Chakra cloak: soft glow body + flickering tongues flowing up from an ellipse around (x, base_y)."""
    x, yb = base
    rx, ry = width / 2, height / 2
    cy = yb - ry
    c.drawOval(skia.Rect(x - rx * 1.15, cy - ry * 1.1, x + rx * 1.15, cy + ry * 1.05),
               P(shader=rad(x, cy, max(rx, ry) * 1.2, [hexc(col, 0.45 * a), hexc(col, 0.2 * a), hexc(col, 0)], [0, 0.6, 1]), blend='add'))
    r = rng_for(seed)
    for i in range(n * 2):
        th = r.uniform(-math.pi * 1.05, math.pi * 0.05)
        bx, by = x + math.cos(th) * rx * 0.95, cy + math.sin(th) * ry * 0.95
        nx, ny = math.cos(th), math.sin(th)
        dx, dy = nx * 0.45, ny * 0.45 - 0.75
        L0 = math.hypot(dx, dy); dx /= L0; dy /= L0
        ph = (t * r.uniform(1.2, 2.2) + r.random()) % 1.0
        L = (50 + 130 * r.random()) * scale * (0.5 + ph)
        wd = (14 + 22 * r.random()) * scale * (1 - ph * 0.5)
        sway = math.sin(t * 6 + i) * 0.35
        px, py = -dy, dx
        tipx, tipy = bx + dx * L + px * sway * L * 0.4, by + dy * L + py * sway * L * 0.4
        pth = skia.Path()
        pth.moveTo(bx + px * wd, by + py * wd)
        pth.quadTo(bx + dx * L * 0.5 + px * wd * 0.9, by + dy * L * 0.5 + py * wd * 0.9, tipx, tipy)
        pth.quadTo(bx + dx * L * 0.5 - px * wd * 0.9, by + dy * L * 0.5 - py * wd * 0.9, bx - px * wd, by - py * wd)
        pth.close()
        al = a * (1 - ph) ** 0.7
        c.drawPath(pth, P(hexc(col, 0.55 * al), blur=5 * scale, blend='add'))
        c.drawPath(pth, P(hexc(core, 0.35 * al), blur=2 * scale, blend='add'))

def smoke(c, t, x, y, r, col=(90, 80, 80), alpha=0.7, seed=21, rise=40):
    rr_ = rng_for(seed)
    cy = y - t * rise
    for k in range(5):
        ox, oy = rr_.uniform(-0.45, 0.45) * r, rr_.uniform(-0.35, 0.35) * r
        rad_ = r * rr_.uniform(0.55, 0.95)
        sh = 1.0 - 0.25 * k / 4
        cc = (int(col[0] * sh + 20 * (k == 4)), int(col[1] * sh + 20 * (k == 4)), int(col[2] * sh + 20 * (k == 4)))
        c.drawCircle(x + ox + t * 8, cy + oy, rad_, P(shader=rad(x + ox + t * 8, cy + oy - rad_ * 0.2, rad_,
                     [rgba(*cc, alpha * 0.55), rgba(*cc, alpha * 0.3), rgba(*cc, 0)], [0, 0.6, 1])))

def smoke_column(c, t, x, y, h, w, col=(70, 60, 60), alpha=0.6, seed=1):
    r = rng_for(seed)
    for i in range(9):
        k = i / 8
        smoke(c, t, x + math.sin(i * 1.3 + t * 0.3) * w * 0.3 * k, y - h * k, w * (0.4 + 0.6 * k), col, alpha * (1 - k * 0.5), seed + i, rise=10)

def dust_burst(c, x, y, prog, scale=1.0, col=(140, 120, 100), seed=3):
    r = rng_for(seed)
    for i in range(16):
        a = r.uniform(math.pi, 2 * math.pi)
        d = ease_out(prog) * r.uniform(150, 500) * scale
        rr = (40 + prog * 120) * scale * r.uniform(0.6, 1.2)
        smoke(c, 0, x + math.cos(a) * d, y + math.sin(a) * d * 0.4, rr, col, 0.7 * (1 - prog * 0.8), seed + i, 0)

def rocks(c, x, y, prog, n=20, seed=5, scale=1.0, col='#4a3e38'):
    r = rng_for(seed)
    for i in range(n):
        a = r.uniform(-math.pi * 0.95, -math.pi * 0.05)
        v = r.uniform(600, 1500) * scale
        tt = prog * 1.2
        px = x + math.cos(a) * v * tt
        py = y + math.sin(a) * v * tt + 900 * tt * tt * scale
        s = r.uniform(8, 30) * scale
        c.save(); c.translate(px, py); c.rotate(tt * r.uniform(-400, 400))
        c.drawPath(poly([(-s, -s * 0.6), (s * 0.7, -s), (s, s * 0.4), (-s * 0.3, s)]), P(hexc(col)))
        c.restore()

def paper_bits(c, t, n=40, seed=8, area=(0, 0, W, H), col='#f4f0f6', size=24, alpha=0.95, swirl=None):
    r = rng_for(seed)
    for i in range(n):
        if swirl:
            cx, cy, R = swirl
            a = t * r.uniform(0.6, 1.4) + r.uniform(0, 6.28)
            rr = R * r.uniform(0.4, 1.2)
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.5 + math.sin(t * 2 + i) * 30
        else:
            x = (r.uniform(area[0], area[2]) + t * r.uniform(40, 140)) % (area[2] - area[0]) + area[0]
            y = r.uniform(area[1], area[3]) + math.sin(t * 2 + i) * 40
        s = size * r.uniform(0.6, 1.2)
        flap = abs(math.sin(t * 10 + i)) * 0.8 + 0.2
        c.save(); c.translate(x, y); c.rotate(r.uniform(-40, 40))
        for sd in (-1, 1):
            wing = smooth([(0, 0), (sd * s * flap, -s * 0.8), (sd * s * 1.1 * flap, s * 0.1), (sd * s * 0.6 * flap, s * 0.7)], True, 0.4)
            c.drawPath(wing, P(hexc(col, alpha)))
            c.drawPath(wing, P(hexc('#a090a8', alpha * 0.6), stroke=1.2))
        c.restore()

def crows(c, t, n=12, seed=4, area=(0, 0, W, H * 0.6), size=40):
    r = rng_for(seed)
    for i in range(n):
        x = (r.uniform(area[0], area[2]) + t * r.uniform(150, 320)) % (area[2] - area[0] + 400) + area[0] - 200
        y = r.uniform(area[1], area[3]) + math.sin(t * 3 + i) * 20
        s = size * r.uniform(0.6, 1.3)
        fl = math.sin(t * 12 + i * 2) * 0.7
        p = skia.Path()
        p.moveTo(x - s, y - s * fl); p.quadTo(x - s * 0.4, y - s * 0.1, x, y + s * 0.15)
        p.quadTo(x + s * 0.4, y - s * 0.1, x + s, y - s * fl); p.quadTo(x + s * 0.3, y + s * 0.15, x, y + s * 0.4)
        p.quadTo(x - s * 0.3, y + s * 0.15, x - s, y - s * fl); p.close()
        c.drawPath(p, P(hexc('#07060a')))
        c.drawCircle(x + s * 0.15, y + s * 0.15, 2.4, P(hexc('#ff2020')))

def grain(c, t, alpha=0.06):
    img = noise_image('grain', 256, 1, 77, (255, 255, 255), 3.0, 0.0, base=128)
    r = rng_for(int(t * 30))
    sh = img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kNearest),
                        skia.Matrix.Translate(r.uniform(0, 256), r.uniform(0, 256)))
    c.drawRect(skia.Rect(0, 0, W, H), P(shader=sh, alpha=alpha, blend='overlay'))

# ------------------------------------------------------------ environments
def mountains(c, y, col, seed=1, amp=160, step=90, px=0.0, top=None):
    r = rng_for(seed)
    pts = [(-400 + px, H + 200)]
    x = -400
    while x < W + 400:
        pts.append((x + px, y - r.uniform(0, amp)))
        x += r.uniform(step * 0.6, step * 1.4)
    pts.append((W + 400 + px, H + 200))
    c.drawPath(smooth(pts, True, 0.25) if top is None else poly(pts), P(col))

def hokage_rock(c, x, y, s, col_light, col_dark, faces=True):
    """Cliff with four carved faces. (x,y) = base center."""
    c.save(); c.translate(x, y); c.scale(s, s)
    cliff = smooth([(-900, 0), (-820, -330), (-600, -420), (-200, -470), (200, -480), (600, -430), (820, -340), (900, 0)], True, 0.3)
    c.drawPath(cliff, P(shader=lin(0, -480, 0, 0, [col_light, col_dark])))
    for k in range(14):
        xx = -820 + k * 125
        c.drawLine(xx, -330 - (k % 3) * 40, xx + 30, 0, P(with_alpha(col_dark, 0.6), stroke=8))
    if faces:
        for i, fx in enumerate((-480, -170, 150, 470)):
            c.save(); c.translate(fx, -280)
            face = smooth([(-95, -110), (95, -110), (100, 20), (60, 110), (0, 135), (-60, 110), (-100, 20)], True, 0.35)
            c.drawPath(face, P(mix(col_light, hexc('#ffffff'), 0.08)))
            c.drawPath(face, P(with_alpha(col_dark, 0.9), stroke=5))
            hair = [(-110, -60), (-90, -150), (-40, -175), (0, -150), (40, -180), (90, -150), (110, -60)] if i != 3 else \
                   [(-120, -40), (-100, -150), (-60, -200), (-10, -160), (30, -210), (80, -170), (120, -60)]
            c.drawPath(smooth(hair + [(60, -100), (0, -90), (-60, -100)], True, 0.35), P(mix(col_light, col_dark, 0.35)))
            for sd in (-1, 1):
                c.drawLine(sd * 50 - 22, -10, sd * 50 + 22, -14, P(col_dark, stroke=10))
            c.drawLine(-25, 70, 25, 70, P(col_dark, stroke=7))
            c.drawLine(0, 5, -8, 40, P(col_dark, stroke=6))
            c.restore()
    c.restore()

def building(c, x, y, w, h, wall, roof, window_col=None, lit=0.0, tank=False, seed=0):
    c.drawRect(skia.Rect(x, y - h, x + w, y), P(wall))
    c.drawRect(skia.Rect(x, y - h, x + w, y), P(hexc('#000000', 0.25), stroke=2))
    c.drawPath(poly([(x - 10, y - h), (x + w / 2, y - h - h * 0.25), (x + w + 10, y - h)]), P(roof))
    r = rng_for(seed)
    if window_col is not None:
        rows = max(1, int(h / 45))
        cols = max(1, int(w / 40))
        for i in range(rows):
            for j in range(cols):
                on = r.random() < lit
                c.drawRect(skia.Rect(x + 10 + j * (w - 20) / cols, y - h + 15 + i * 40, x + 10 + j * (w - 20) / cols + 14, y - h + 35 + i * 40),
                           P(window_col if on else hexc('#000000', 0.35)))
    if tank:
        c.drawRect(skia.Rect(x + w * 0.3, y - h - h * 0.45, x + w * 0.7, y - h - h * 0.2), P(mix(wall, roof, 0.4)))
        c.drawOval(skia.Rect(x + w * 0.28, y - h - h * 0.52, x + w * 0.72, y - h - h * 0.4), P(roof))

def konoha(c, t, px=0.0, mood='dusk', faces=True):
    pal = {
        'dusk': (['#1d1b3a', '#6a3a62', '#f08a4a', '#ffd08a'], '#8a6a5e', '#4a3838', '#3a2c34', '#b0503a', '#ffcf7a'),
        'night': (['#05070f', '#0d1530', '#1c2a50', '#2c3a60'], '#4a5470', '#232a3e', '#141a2a', '#3a2a3a', '#ffcf7a'),
        'day': (['#3a7ad0', '#7ab4ee', '#cfe6ff', '#f4f8ff'], '#c8a88a', '#8a6e58', '#6a7a5a', '#c0503a', '#ffffff'),
    }[mood]
    sk, rl, rd, bld, roof, win = pal
    sky(c, [hexc(x) for x in sk], [0, 0.35, 0.75, 1], 0, H * 0.8)
    if mood == 'night':
        stars(c, 3, 200, 0.8, t)
        moon(c, 1450 + px * 0.05, 220, 70)
    elif mood == 'dusk':
        c.drawCircle(1300 + px * 0.05, 640, 160, P(shader=rad(1300 + px * 0.05, 640, 420, [hexc('#fff0c0', 0.9), hexc('#ff9a4a', 0.3), hexc('#ff9a4a', 0)])))
    clouds(c, t, (255, 200, 190) if mood == 'dusk' else (120, 130, 170) if mood == 'night' else (255, 255, 255), 0.35, 12, -100, 600, 5, 1.0)
    mountains(c, 640, mix(hexc(sk[1]), hexc(rd), 0.5), 2, 120, 140, px * 0.15)
    hokage_rock(c, 960 + px * 0.3, 760, 1.0, hexc(rl), hexc(rd), faces)
    r = rng_for(12)
    # back row of buildings
    x = -300 + px * 0.5
    while x < W + 300:
        w = r.uniform(90, 180); h = r.uniform(110, 220)
        building(c, x, 900, w, h, mix(hexc(bld), hexc(sk[1]), 0.35), mix(hexc(roof), hexc(sk[1]), 0.35), hexc(win, 0.8), 0.3 if mood != 'day' else 0, r.random() < 0.4, int(x))
        x += w + r.uniform(5, 30)
    # tree line
    for i in range(30):
        tx = (i * 97 + px * 0.65) % (W + 400) - 200
        c.drawCircle(tx, 930 + (i % 3) * 10, 60 + (i * 13 % 30), P(mix(hexc('#1f3a24'), hexc(sk[1]), 0.3 if mood != 'day' else 0.0)))
    x = -300 + px * 0.8
    while x < W + 300:
        w = r.uniform(160, 260); h = r.uniform(120, 200)
        building(c, x, 1080, w, h, hexc(bld), hexc(roof), hexc(win), 0.45 if mood != 'day' else 0, r.random() < 0.5, int(x) + 7)
        x += w + r.uniform(10, 40)

def amegakure(c, t, px=0.0, flash_a=0.0):
    sky(c, [hexc('#2a3140'), hexc('#4a5566'), hexc('#6a7484')], [0, 0.6, 1])
    clouds(c, t, (60, 66, 80), 0.8, 30, -200, 700, 9, 1.2)
    r = rng_for(33)
    for layer, (col, sc, par) in enumerate([('#3d4552', 0.6, 0.2), ('#2a303b', 0.8, 0.45), ('#191d25', 1.0, 0.8)]):
        x = -300 + px * par
        while x < W + 300:
            w = r.uniform(80, 170) * sc; h = r.uniform(400, 900) * sc
            base = 1080
            c.drawRect(skia.Rect(x, base - h, x + w, base), P(hexc(col)))
            # pipes
            for k in range(3):
                py = base - h + r.uniform(50, h - 50)
                c.drawRect(skia.Rect(x - 20, py, x + w + 20, py + 10 * sc), P(mix(hexc(col), hexc('#000000'), 0.3)))
            c.drawPath(poly([(x - 8, base - h), (x + w / 2, base - h - 60 * sc), (x + w + 8, base - h)]), P(hexc(col)))
            # small spires
            c.drawRect(skia.Rect(x + w * 0.45, base - h - 140 * sc, x + w * 0.55, base - h - 40 * sc), P(hexc(col)))
            for k in range(int(h / 70)):
                if r.random() < 0.25:
                    wy = base - h + 40 + k * 70
                    c.drawRect(skia.Rect(x + w * 0.3, wy, x + w * 0.42, wy + 18), P(hexc('#e0d8a0', 0.7)))
            x += w + r.uniform(20, 120) * sc
        fog(c, t + layer, (120, 130, 150), 0.25, 900, 20, 11 + layer)
    flash(c, flash_a * 0.5, '#e8f0ff')

def battlefield(c, t, px=0.0, sky_mode='war', horizon=620):
    if sky_mode == 'war':
        sky(c, [hexc('#2a1018'), hexc('#7a2a1a'), hexc('#d8622a'), hexc('#f4b060')], [0, 0.45, 0.8, 1], 0, horizon)
    elif sky_mode == 'dawn':
        sky(c, [hexc('#2a3a6a'), hexc('#8a6a9a'), hexc('#ffb07a'), hexc('#fff0c8')], [0, 0.4, 0.8, 1], 0, horizon)
        c.drawCircle(960 + px * 0.05, horizon + 20, 140, P(shader=rad(960 + px * 0.05, horizon + 20, 600, [hexc('#fff8e0'), hexc('#ffc070', 0.5), hexc('#ffc070', 0)], [0, 0.25, 1])))
    elif sky_mode == 'dark':
        sky(c, [hexc('#08060c'), hexc('#1c1020'), hexc('#4a1a24'), hexc('#7a2a2a')], [0, 0.5, 0.85, 1], 0, horizon)
    clouds(c, t, (255, 150, 110) if sky_mode != 'dark' else (90, 50, 60), 0.35, 15, -100, horizon, 6, 1.1)
    mountains(c, horizon, hexc('#3a2a30') if sky_mode != 'dawn' else hexc('#5a4a6a'), 4, 110, 160, px * 0.15)
    mountains(c, horizon + 40, hexc('#2a1e22') if sky_mode != 'dawn' else hexc('#3e3448'), 8, 70, 120, px * 0.3)
    ground = skia.Rect(-W, horizon + 30, 2 * W, 2 * H)
    gc = ['#3a2a22', '#2a1e1a', '#1a1210'] if sky_mode != 'dawn' else ['#6a5a5a', '#4a3a3a', '#2a2020']
    c.drawRect(ground, P(shader=lin(0, horizon + 30, 0, H, [hexc(x) for x in gc])))
    r = rng_for(17)
    for i in range(12):
        cx = (r.uniform(-200, W + 200) + px * 0.7)
        cy = r.uniform(horizon + 80, H)
        k = (cy - horizon) / (H - horizon)
        w = r.uniform(120, 300) * (0.4 + k)
        c.drawOval(skia.Rect(cx - w, cy - w * 0.18, cx + w, cy + w * 0.18), P(hexc('#120a08', 0.6)))
        c.drawOval(skia.Rect(cx - w, cy - w * 0.18, cx + w, cy + w * 0.12), P(hexc('#6a4a3a', 0.35), stroke=4))
    for i in range(18):
        x = r.uniform(-100, W + 100) + px * 0.8
        y = r.uniform(horizon + 40, H)
        s = r.uniform(10, 40) * (0.4 + (y - horizon) / (H - horizon))
        c.drawPath(poly([(x - s, y), (x - s * 0.4, y - s * 0.8), (x + s * 0.6, y - s * 0.6), (x + s, y)]), P(hexc('#241814')))

def army(c, t, y, n=140, scale=1.0, col='#140c0c', seed=5, px=0.0, march=0.0, spread=(-200, W + 200), white=False):
    r = rng_for(seed)
    items = []
    for i in range(n):
        x = r.uniform(*spread) + px
        yy = y + r.uniform(-20, 40) * scale
        items.append((yy, x, i, r.random()))
    items.sort()
    for yy, x, i, rv in items:
        s = scale * (0.8 + 0.35 * ((i * 37) % 10) / 10) * (1 + (yy - y) / 300) * 0.24
        bob = abs(math.sin(t * 8 + i)) * 10 * s * march
        cc = hexc('#e6e6e0') if white else hexc(col)
        person(c, x, yy - bob, s, cc, hexc('#d8c840') if white else None)
        if not white and rv < 0.15:
            c.drawLine(x + 40 * s, yy - 200 * s, x + 44 * s, yy - 420 * s, P(cc, stroke=6 * s))
            c.drawPath(poly([(x + 44 * s, yy - 420 * s), (x + 140 * s, yy - 395 * s), (x + 44 * s, yy - 370 * s)]),
                       P(hexc('#a02a2a') if rv < 0.07 else hexc('#c0c0c0')))

def person(c, x, y, s, col, eyes=None, hood=False):
    """Silhouette of a standing person, feet at (x,y), ~300*s tall."""
    body = smooth([(-48 * s, 0), (-52 * s, -120 * s), (-62 * s, -200 * s), (-50 * s, -236 * s), (-20 * s, -248 * s),
                   (20 * s, -248 * s), (50 * s, -236 * s), (62 * s, -200 * s), (52 * s, -120 * s), (48 * s, 0)], True, 0.35)
    c.save(); c.translate(x, y)
    c.drawPath(body, P(col))
    c.drawRect(skia.Rect(-12 * s, -268 * s, 12 * s, -240 * s), P(col))
    head = smooth([(-24 * s, -300 * s), (0, -318 * s), (24 * s, -300 * s), (22 * s, -272 * s), (0, -258 * s), (-22 * s, -272 * s)], True, 0.4)
    c.drawPath(head, P(col))
    if hood:
        c.drawPath(smooth([(-34 * s, -270 * s), (0, -330 * s), (34 * s, -270 * s), (30 * s, -230 * s), (-30 * s, -230 * s)], True, 0.4), P(col))
    if eyes is not None:
        for sd in (-1, 1):
            c.drawPath(poly([(sd * 9 * s - 7 * s, -292 * s), (sd * 9 * s + 7 * s, -295 * s), (sd * 9 * s + 5 * s, -288 * s)]), P(eyes))
    c.restore()
