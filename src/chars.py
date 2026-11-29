"""Anime-style character drawing. Head coordinates: eyes at y~0, chin y=155, face half-width 100."""
import math
import skia
from gfx import *

OUT = hexc('#140c10')
OW = 4.5

SKIN = {
    'tan':  (hexc('#f6c9a0'), hexc('#dc9a70'), hexc('#ffe1c4')),
    'pale': (hexc('#f8dcc8'), hexc('#d9a993'), hexc('#fff0e4')),
    'zetsu': (hexc('#f1f1ee'), hexc('#c4c6cc'), hexc('#ffffff')),
}

CHAR = {
    'naruto': dict(skin='tan', hair='#f6c12c', hair_dark='#d0861a', hair_hi='#fff09a', eye='#2f7de0', eye_dark='#123c8a',
                   eye_shape='round', whiskers=True, hairstyle='naruto', band='leaf'),
    'sasuke': dict(skin='pale', hair='#232838', hair_dark='#0f121b', hair_hi='#4b5f8f', eye='#2a2530', eye_dark='#0a0810',
                   eye_shape='sharp', hairstyle='sasuke', band=None),
    'pain':   dict(skin='pale', hair='#e8702a', hair_dark='#b4461a', hair_hi='#ffb070', eye='#b9b2d6', eye_dark='#6c5f9a',
                   eye_shape='sharp', hairstyle='pain', band='rain', piercings=True, eye_type='rinnegan'),
    'kakashi': dict(skin='pale', hair='#c9ced8', hair_dark='#8c93a3', hair_hi='#f4f6fb', eye='#2b2b33', eye_dark='#111',
                    eye_shape='lazy', hairstyle='kakashi', band='kakashi', mask=True),
    'itachi': dict(skin='pale', hair='#1c1d26', hair_dark='#09090e', hair_hi='#414860', eye='#c0141c', eye_dark='#5a0408',
                   eye_shape='sharp', hairstyle='itachi', band='leaf_slash', tear_lines=True, eye_type='sharingan'),
    'konan':  dict(skin='pale', hair='#5c6ec4', hair_dark='#38428a', hair_hi='#9fb0f0', eye='#d8a640', eye_dark='#8a5a12',
                   eye_shape='fem', hairstyle='konan', band=None, labret=True, lips=True),
    'madara': dict(skin='pale', hair='#191a22', hair_dark='#07070b', hair_hi='#3e4558', eye='#b9b2d6', eye_dark='#6c5f9a',
                   eye_shape='sharp', hairstyle='madara', band=None, eye_type='rinnegan'),
    'naruto_u': dict(skin='tan', hair='#f6c12c', hair_dark='#d0861a', hair_hi='#fff09a', eye='#232030', eye_dark='#08060c',
                   eye_shape='round', whiskers=True, hairstyle='naruto', band='leaf'),
    'naruto_kid': dict(skin='tan', hair='#f6c12c', hair_dark='#d0861a', hair_hi='#fff09a', eye='#232030', eye_dark='#08060c',
                   eye_shape='round', whiskers=True, hairstyle='naruto', band=None),
    'sasuke_kid': dict(skin='pale', hair='#232838', hair_dark='#0f121b', hair_hi='#4b5f8f', eye='#2a2530', eye_dark='#0a0810',
                   eye_shape='round', hairstyle='sasuke', band=None),
    'itachi_y': dict(skin='pale', hair='#1c1d26', hair_dark='#09090e', hair_hi='#414860', eye='#2a2530', eye_dark='#0a0810',
                   eye_shape='sharp', hairstyle='itachi', band='leaf', tear_lines=True),
    'shisui': dict(skin='pale', hair='#1c1d26', hair_dark='#09090e', hair_hi='#414860', eye='#2a2530', eye_dark='#0a0810',
                   eye_shape='round', hairstyle='obito', band='leaf'),
    'naruto_c': dict(skin='tan', hair='#f6c12c', hair_dark='#d0861a', hair_hi='#fff09a', eye='#2f7de0', eye_dark='#123c8a',
                   eye_shape='round', whiskers=True, hairstyle='naruto', band=None),
    'sasuke_a': dict(skin='pale', hair='#232838', hair_dark='#0f121b', hair_hi='#4b5f8f', eye='#2a2530', eye_dark='#0a0810',
                   eye_shape='sharp', hairstyle='sasuke', band=None),
    'jiraiya': dict(skin='tan', hair='#eeeef2', hair_dark='#a8a8b8', hair_hi='#ffffff', eye='#3a2a20', eye_dark='#120a06',
                   eye_shape='lazy', hairstyle='jiraiya', band='oil', red_lines=True),
    'neji':   dict(skin='pale', hair='#3a2a24', hair_dark='#1a120e', hair_hi='#6a5040', eye='#e8e4f4', eye_dark='#b8b0d0',
                   eye_shape='sharp', hairstyle='itachi', band='leaf', eye_type='byakugan'),
    'nagato': dict(skin='pale', hair='#c0242a', hair_dark='#6a0a10', hair_hi='#ff6a60', eye='#b9b2d6', eye_dark='#6c5f9a',
                   eye_shape='sharp', hairstyle='nagato', band=None, eye_type='rinnegan'),
    'madara_old': dict(skin='pale', hair='#d8d8de', hair_dark='#8a8a96', hair_hi='#ffffff', eye='#b9b2d6', eye_dark='#6c5f9a',
                   eye_shape='sharp', hairstyle='madara', band=None, eye_type='rinnegan', wrinkles=True),
    'kaguya': dict(skin='zetsu', hair='#f4f2f8', hair_dark='#b8b4c8', hair_hi='#ffffff', eye='#e8e4f4', eye_dark='#b8b0d0',
                   eye_shape='fem', hairstyle='kaguya', band=None, eye_type='byakugan', horns=True, third_eye=True, lips=True),
    'naruto_t': dict(skin='tan', hair='#f6c12c', hair_dark='#d0861a', hair_hi='#fff09a', eye='#2f7de0', eye_dark='#123c8a',
                   eye_shape='round', whiskers=True, hairstyle='naruto', band='leaf'),
    'minato': dict(skin='tan', hair='#f8d040', hair_dark='#c8901a', hair_hi='#fff4b0', eye='#2f7de0', eye_dark='#123c8a',
                   eye_shape='round', hairstyle='sasuke', band='leaf'),
    'kushina': dict(skin='pale', hair='#c8202a', hair_dark='#6a0a10', hair_hi='#ff6a60', eye='#7a6a9a', eye_dark='#3a2a5a',
                   eye_shape='fem', hairstyle='kaguya', band=None, lips=True),
    'sakura': dict(skin='pale', hair='#f4a8c8', hair_dark='#c86a92', hair_hi='#ffe0ee', eye='#3aa868', eye_dark='#145a30',
                   eye_shape='fem', hairstyle='bob', band='leaf', lips=True),
    'hinata': dict(skin='pale', hair='#2a2a5a', hair_dark='#10102a', hair_hi='#5a5aa0', eye='#e8e4f4', eye_dark='#b8b0d0',
                   eye_shape='fem', hairstyle='kaguya', band=None, eye_type='byakugan', lips=True),
    'momoshiki': dict(skin='zetsu', hair='#f4f2f8', hair_dark='#b8b4c8', hair_hi='#ffffff', eye='#e8e4f4', eye_dark='#b8b0d0',
                   eye_shape='sharp', hairstyle='nagato', band=None, eye_type='byakugan', horns=True, third_eye=True),
    'obito':  dict(skin='pale', hair='#1b1c24', hair_dark='#08080c', hair_hi='#3e4558', eye='#c0141c', eye_dark='#5a0408',
                   eye_shape='sharp', hairstyle='obito', band=None, scars=True, eye_type='sharingan'),
}

# ---------------------------------------------------------------- hair
def spike(root_l, root_r, tip, bend=0.0):
    """curved spike from two root points to tip; bend bows the spike sideways."""
    (x1, y1), (x2, y2), (tx, ty) = root_l, root_r, tip
    mx1, my1 = (x1 + tx) / 2, (y1 + ty) / 2
    mx2, my2 = (x2 + tx) / 2, (y2 + ty) / 2
    # perpendicular bend
    dx, dy = tx - (x1 + x2) / 2, ty - (y1 + y2) / 2
    L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L
    b = bend * L
    p = skia.Path()
    p.moveTo(x1, y1)
    p.quadTo(mx1 + nx * b, my1 + ny * b, tx, ty)
    p.quadTo(mx2 + nx * b * 0.6, my2 + ny * b * 0.6, x2, y2)
    p.close()
    return p

def radial_spikes(cx, cy, r_root, items):
    """items: (angle_deg, length, half_width_deg, bend)"""
    out = []
    for a, L, hw, bend in items:
        a1, a2 = math.radians(a - hw), math.radians(a + hw)
        am = math.radians(a)
        rl = (cx + math.cos(a1) * r_root, cy + math.sin(a1) * r_root)
        rr = (cx + math.cos(a2) * r_root, cy + math.sin(a2) * r_root)
        tip = (cx + math.cos(am) * (r_root + L), cy + math.sin(am) * (r_root + L))
        out.append(spike(rl, rr, tip, bend))
    return out

def hair_shapes(style, t=0.0, wind=0.0):
    """returns (back_paths, front_paths) in head coords"""
    sway = math.sin(t * 2.0) * 0.03 + wind * 0.06
    back, front = [], []
    if style == 'naruto':
        cap = skia.Path(); cap.addOval(skia.Rect(-112, -205, 112, -10))
        back.append(cap)
        back += radial_spikes(0, -95, 95, [
            (165, 75, 13, 0.1 + sway), (185, 95, 12, 0.12 + sway), (205, 115, 11, 0.1 + sway), (225, 120, 11, 0.08 + sway),
            (245, 125, 10, 0.06 + sway), (265, 130, 10, 0.02 + sway), (285, 125, 10, -0.04 + sway), (305, 120, 11, -0.08 + sway),
            (325, 115, 11, -0.1 + sway), (345, 95, 12, -0.12 + sway), (5, 75, 13, -0.1 + sway), (152, 55, 12, 0.1), (28, 55, 12, -0.1)])
        # front bangs above band and side strands
        front += [spike((-88, -112), (-50, -122), (-112, -40 + 0), 0.12 + sway),
                  spike((-60, -125), (-20, -130), (-58, -58), 0.05 + sway),
                  spike((-25, -132), (15, -132), (-8, -64), 0.0 + sway),
                  spike((10, -130), (50, -125), (40, -60), -0.05 + sway),
                  spike((45, -122), (88, -112), (110, -42), -0.12 + sway),
                  spike((-104, -70), (-80, -88), (-112, 40), 0.06),
                  spike((80, -88), (104, -70), (112, 40), -0.06)]
    elif style == 'pain':
        cap = skia.Path(); cap.addOval(skia.Rect(-110, -200, 110, -20))
        back.append(cap)
        back += radial_spikes(0, -95, 92, [(a, 85 + 25 * math.sin(a * 0.7), 10, 0.05 * math.sin(a) + sway) for a in range(170, 380, 18)])
        front += [spike((-80, -118), (-40, -128), (-70, -66), 0.08), spike((-40, -130), (0, -132), (-22, -70), 0.04),
                  spike((0, -132), (40, -130), (22, -72), -0.04), spike((40, -128), (80, -118), (70, -66), -0.08),
                  spike((-104, -70), (-84, -96), (-110, 0), 0.05), spike((84, -96), (104, -70), (110, 0), -0.05)]
    elif style == 'sasuke':
        cap = skia.Path(); cap.addOval(skia.Rect(-112, -205, 112, -5))
        back.append(cap)
        back += radial_spikes(10, -110, 90, [(a, 120 + 30 * math.cos(a), 11, -0.15 + sway) for a in range(195, 330, 16)])
        back += radial_spikes(30, -100, 80, [(a, 110, 12, -0.2 + sway) for a in (320, 340, 0, 20)])
        # long side bangs framing the face
        front += [spike((-108, -90), (-66, -120), (-104, 140), 0.05 + sway * 0.5),
                  spike((66, -120), (108, -90), (104, 140), -0.05 + sway * 0.5),
                  spike((-70, -125), (-30, -135), (-36, 18), 0.04),
                  spike((-30, -135), (10, -135), (-6, -10), 0.0),
                  spike((10, -135), (50, -128), (30, 10), -0.04),
                  spike((45, -128), (78, -118), (64, -20), -0.06)]
    elif style == 'kakashi':
        cap = skia.Path(); cap.addOval(skia.Rect(-110, -200, 110, -20))
        back.append(cap)
        back += radial_spikes(0, -100, 90, [(a, 140 + 20 * math.sin(a), 12, -0.25 + sway) for a in range(190, 320, 17)])
        back += radial_spikes(0, -100, 90, [(185, 80, 12, -0.2), (325, 110, 13, -0.3)])
        front += [spike((-90, -110), (-50, -125), (-100, -40), 0.0), spike((-50, -128), (-10, -132), (-60, -46), 0.05),
                  spike((-10, -132), (35, -128), (-20, -52), 0.08), spike((40, -125), (85, -110), (40, -50), 0.1)]
    elif style == 'itachi':
        cap = skia.Path(); cap.addOval(skia.Rect(-110, -200, 110, -15))
        back.append(cap)
        # low ponytail
        back.append(spike((-40, 80), (40, 80), (10, 420), 0.05))
        front += [spike((-108, -90), (-20, -140), (-112, 155), 0.08 + sway * 0.4),
                  spike((20, -140), (108, -90), (112, 155), -0.08 + sway * 0.4),
                  spike((-70, -120), (-10, -138), (-70, 40), 0.05),
                  spike((10, -138), (70, -120), (70, 40), -0.05)]
    elif style == 'konan':
        cap = skia.Path(); cap.addOval(skia.Rect(-110, -200, 110, -10))
        back.append(cap)
        bun = skia.Path(); bun.addCircle(30, -205, 48); back.append(bun)
        front += [spike((-108, -80), (-40, -135), (-104, 110), 0.06), spike((40, -135), (108, -80), (104, 110), -0.06),
                  spike((-50, -132), (10, -138), (-40, -30), 0.04), spike((0, -138), (60, -130), (50, -40), -0.05)]
    elif style == 'madara':
        cap = skia.Path(); cap.addOval(skia.Rect(-115, -205, 115, -5))
        back.append(cap)
        back += radial_spikes(0, -40, 105, [(a, 200 + 120 * abs(math.sin(a * 1.3)), 17, 0.12 * math.sin(a * 3) + sway) for a in range(20, 170, 16)])
        back += radial_spikes(0, -80, 100, [(a, 120 + 60 * abs(math.sin(a * 0.9)), 15, 0.1 * math.sin(a * 2) + sway) for a in range(170, 380, 18)])
        front += [spike((-110, -80), (-30, -140), (-30, 70), 0.12 + sway),  # long bangs over right eye
                  spike((-30, -140), (40, -136), (20, -40), 0.0),
                  spike((40, -136), (110, -80), (112, 90), -0.08 + sway)]
    elif style == 'jiraiya':
        cap = skia.Path(); cap.addOval(skia.Rect(-112, -200, 112, -15))
        back.append(cap)
        back += radial_spikes(0, -60, 100, [(a, 220 + 80 * abs(math.sin(a * 0.9)), 22, 0.16 + sway) for a in range(15, 170, 22)])
        back += radial_spikes(0, -95, 95, [(a, 90 + 30 * math.sin(a), 12, sway) for a in range(185, 360, 20)])
        front += [spike((-104, -70), (-60, -120), (-118, 60), 0.05), spike((60, -120), (104, -70), (118, 60), -0.05)]
    elif style == 'nagato':
        cap = skia.Path(); cap.addOval(skia.Rect(-112, -200, 112, -10))
        back.append(cap)
        back.append(spike((-110, -40), (110, -40), (0, 360), 0.0))
        front += [spike((-110, -90), (20, -140), (-60, 120), 0.1 + sway * 0.4),
                  spike((-20, -140), (110, -90), (112, 150), -0.06 + sway * 0.4)]
    elif style == 'bob':
        cap = skia.Path(); cap.addOval(skia.Rect(-112, -200, 112, -10))
        back.append(cap)
        back.append(smooth([(-125, -100), (-140, 60), (-110, 170), (110, 170), (140, 60), (125, -100)], True, 0.3))
        front += [spike((-108, -90), (-20, -140), (-112, 150), 0.08 + sway * 0.4),
                  spike((20, -140), (108, -90), (112, 150), -0.08 + sway * 0.4),
                  spike((-60, -130), (0, -140), (-40, -30), 0.05), spike((0, -140), (60, -130), (40, -30), -0.05)]
    elif style == 'kaguya':
        cap = skia.Path(); cap.addOval(skia.Rect(-115, -205, 115, -5))
        back.append(cap)
        back.append(smooth([(-130, -120), (-180, 200), (-200, 600), (0, 650), (200, 600), (180, 200), (130, -120)], True, 0.3))
        front += [spike((-110, -90), (-10, -142), (-116, 170), 0.05 + sway * 0.3), spike((10, -142), (110, -90), (116, 170), -0.05 + sway * 0.3)]
    elif style == 'obito':
        cap = skia.Path(); cap.addOval(skia.Rect(-110, -200, 110, -20))
        back.append(cap)
        back += radial_spikes(0, -95, 92, [(a, 70 + 15 * math.sin(a * 2), 11, sway) for a in range(170, 380, 20)])
        front += [spike((-80, -118), (-30, -128), (-60, -70), 0.05), spike((-30, -130), (30, -130), (0, -78), 0),
                  spike((30, -128), (80, -118), (60, -70), -0.05)]
    hl = {'bob': -100, 'jiraiya': -100, 'nagato': -105, 'kaguya': -110, 'naruto': -100, 'pain': -100, 'kakashi': -95, 'sasuke': -110, 'itachi': -105, 'konan': -105, 'madara': -110, 'obito': -105}[style]
    cap = smooth([(-112, -40), (-104, -150), (0, -182), (104, -150), (112, -40), (70, hl + 6), (0, hl - 10), (-70, hl + 6)], True, 0.35)
    front.insert(0, cap)
    return back, front

def draw_hair(c, paths, col, dark, hi, ow=OW, shade_dir=1):
    for p in paths:
        c.drawPath(p, P(OUT, stroke=ow * 2))
    for p in paths:
        c.drawPath(p, P(col))
    # cel shadow: clip to hair and draw offset darker copies
    c.save()
    union = skia.Path()
    for p in paths:
        union = skia.Op(union, p, skia.PathOp.kUnion_PathOp) or union
    c.clipPath(union, doAntiAlias=True)
    c.save(); c.translate(-14 * shade_dir, 16)
    for p in paths:
        pass
    c.restore()
    c.drawPaint(P(shader=lin(0, -260, 0, 160, [with_alpha(dark, 0.0), with_alpha(dark, 0.0), with_alpha(dark, 0.85)], [0, 0.45, 1])))
    c.drawPaint(P(shader=lin(-140 * shade_dir, 0, 140 * shade_dir, 0, [with_alpha(dark, 0.0), with_alpha(dark, 0.0), with_alpha(dark, 0.65)], [0, 0.55, 1])))
    # angel ring highlight
    ring = skia.Path()
    ring.addArc(skia.Rect(-95, -205, 95, -95), 205, 80)
    c.drawPath(ring, P(with_alpha(hi, 0.6), stroke=12, blur=4))
    ring2 = skia.Path(); ring2.addArc(skia.Rect(-80, -195, 80, -110), 300, 25)
    c.drawPath(ring2, P(with_alpha(hi, 0.5), stroke=8, blur=3))
    c.restore()

# ---------------------------------------------------------------- face parts
def face_path(turn=0.0):
    k = turn * 12
    pts = [(-99 + k, -70), (-101 + k, 0), (-95 + k, 52), (-76 + k * 0.6, 98), (-42, 136), (0 + k * 0.8, 157),
           (42, 136), (76 + k * 0.6, 98), (95 + k, 52), (101 + k, 0), (99 + k, -70), (70, -150), (0, -168), (-70, -150)]
    return smooth(pts, True, 0.45)

def draw_eye(c, ex, ey, s, cfg, look=(0, 0), blink=0.0, etype='normal', angry=0.0, t=0.0, glow=0.0, scale=1.0):
    shape = cfg.get('eye_shape', 'round')
    w = {'round': 34, 'sharp': 34, 'lazy': 33, 'fem': 33}[shape] * scale
    h = {'round': 30, 'sharp': 20, 'lazy': 16, 'fem': 26}[shape] * scale
    openf = max(0.0, 1 - blink)
    if etype == 'closed_smile':
        p = skia.Path(); p.moveTo(ex - w, ey + 6); p.quadTo(ex, ey - 22, ex + w, ey + 6)
        c.drawPath(p, P(OUT, stroke=7))
        return
    if openf < 0.12:
        p = skia.Path(); p.moveTo(ex - w, ey + 2); p.quadTo(ex, ey + 9, ex + w, ey + 2)
        c.drawPath(p, P(OUT, stroke=6))
        return
    outer = ex + s * w; inner = ex - s * w * 0.9
    top_y = ey - h * openf
    tilt = (angry * 8 + (4 if shape in ('sharp', 'lazy') else 0))
    eye = skia.Path()
    eye.moveTo(inner, ey + 3)
    eye.cubicTo(inner + s * w * 0.3, top_y - tilt * 0.3, outer - s * w * 0.4, top_y + tilt * 0.2, outer, ey - 2 - tilt * 0.4)
    eye.cubicTo(outer - s * w * 0.2, ey + h * 0.5 * openf, inner + s * w * 0.4, ey + h * 0.55 * openf, inner, ey + 3)
    eye.close()
    c.drawPath(eye, P(hexc('#fbf8f4')))
    c.save(); c.clipPath(eye, doAntiAlias=True)
    ix, iy = ex + look[0] + s * 1.5, ey + 2 + look[1]
    irx, iry = 15 * scale, 19 * scale
    if etype == 'rinnegan':
        irx, iry = 22 * scale, 25 * scale
    col, dark = hexc(cfg['eye']), hexc(cfg['eye_dark'])
    if etype in ('sharingan', 'mangekyo', 'sharingan2', 'sharingan1', 'mangekyo_n'):
        col, dark = hexc('#d0121a'), hexc('#5a0408')
    if etype == 'fox':
        col, dark = hexc('#e0301a'), hexc('#6a0a04')
    if etype == 'sage_fox':
        col, dark = hexc('#ff9a1a'), hexc('#9a3a00')
    if etype == 'rinnegan':
        col, dark = hexc('#c9c2e6'), hexc('#6c5f9a')
    r = skia.Rect(ix - irx, iy - iry, ix + irx, iry + iy)
    c.drawOval(r, P(shader=rad(ix, iy + 6, iry * 1.3, [col, mix(col, dark, 0.4), dark], [0, 0.6, 1])))
    c.drawOval(r, P(OUT, stroke=2.2))
    if etype == 'normal':
        c.drawOval(skia.Rect(ix - 6 * scale, iy - 7 * scale, ix + 6 * scale, iy + 7 * scale), P(hexc('#0a0a12')))
    elif etype in ('sharingan', 'sharingan2', 'sharingan1'):
        c.drawCircle(ix, iy, 4.5 * scale, P(hexc('#110000')))
        rr = 9.5 * scale
        c.drawCircle(ix, iy, rr, P(hexc('#2a0000', 0.8), stroke=1.4))
        ntm = {'sharingan': 3, 'sharingan2': 2, 'sharingan1': 1}[etype]
        for k in range(ntm):
            a = t * 3.0 + k * 6.283 / ntm
            tx, ty = ix + math.cos(a) * rr, iy + math.sin(a) * rr
            c.drawCircle(tx, ty, 3.6 * scale, P(hexc('#110000')))
            tail = skia.Path(); tail.moveTo(tx + math.cos(a + 1.57) * 3.4 * scale, ty + math.sin(a + 1.57) * 3.4 * scale)
            tail.quadTo(tx + math.cos(a - 0.6) * 8 * scale, ty + math.sin(a - 0.6) * 8 * scale,
                        tx + math.cos(a - 1.2) * 7.5 * scale, ty + math.sin(a - 1.2) * 7.5 * scale)
            tail.lineTo(tx, ty); tail.close()
            c.drawPath(tail, P(hexc('#110000')))
    elif etype == 'mangekyo':
        c.save(); c.translate(ix, iy); c.rotate(t * 90)
        for k in range(3):
            c.save(); c.rotate(k * 120)
            bl = skia.Path(); bl.moveTo(0, 0)
            bl.cubicTo(8 * scale, -4 * scale, 14 * scale, -12 * scale, 4 * scale, -17 * scale)
            bl.cubicTo(6 * scale, -10 * scale, 2 * scale, -5 * scale, -3 * scale, -2 * scale); bl.close()
            c.drawPath(bl, P(hexc('#0d0000')))
            c.restore()
        c.drawCircle(0, 0, 4 * scale, P(hexc('#0d0000')))
        c.drawCircle(0, 0, 13 * scale, P(hexc('#0d0000', 0.9), stroke=2))
        c.restore()
    elif etype == 'byakugan':
        c.drawOval(r, P(hexc('#f4f2fb')))
        c.drawOval(r, P(hexc('#b8b0d0'), stroke=1.6))
    elif etype == 'mangekyo_n':
        c.save(); c.translate(ix, iy); c.rotate(-t * 120)
        sp = skia.Path()
        for k in range(80):
            a = k / 79 * 4.4 * math.pi
            r_ = 1.5 * scale + k / 79 * 13 * scale
            x_, y_ = math.cos(a) * r_, math.sin(a) * r_
            sp.moveTo(x_, y_) if k == 0 else sp.lineTo(x_, y_)
        c.drawPath(sp, P(hexc('#0d0000'), stroke=3.2 * scale))
        for k in range(3):
            c.save(); c.rotate(k * 120)
            bl = poly([(0, -9 * scale), (5 * scale, -17 * scale), (-3 * scale, -14 * scale)])
            c.drawPath(bl, P(hexc('#0d0000')))
            c.restore()
        c.drawCircle(0, 0, 14 * scale, P(hexc('#0d0000', 0.9), stroke=1.6 * scale))
        c.restore()
    elif etype == 'rinnegan':
        for k in range(1, 5):
            c.drawOval(skia.Rect(ix - irx * k / 4.6, iy - iry * k / 4.6, ix + irx * k / 4.6, iy + iry * k / 4.6),
                       P(hexc('#3c3266', 0.9), stroke=1.8 * scale))
        c.drawCircle(ix, iy, 2.6 * scale, P(hexc('#251c44')))
    elif etype == 'fox':
        c.drawOval(skia.Rect(ix - 2.8 * scale, iy - 14 * scale, ix + 2.8 * scale, iy + 14 * scale), P(hexc('#120000')))
    elif etype == 'sage_fox':
        c.drawRect(skia.Rect(ix - 10 * scale, iy - 2.4 * scale, ix + 10 * scale, iy + 2.4 * scale), P(hexc('#2a0a00')))
        c.drawRect(skia.Rect(ix - 2.4 * scale, iy - 6 * scale, ix + 2.4 * scale, iy + 6 * scale), P(hexc('#2a0a00')))
    # highlights
    c.drawOval(skia.Rect(ix - 9 * scale, iy - 14 * scale, ix - 1 * scale, iy - 6 * scale), P(hexc('#ffffff', 0.95)))
    c.drawCircle(ix + 6 * scale, iy + 8 * scale, 2.5 * scale, P(hexc('#ffffff', 0.8)))
    # lid shadow
    c.drawPath(eye, P(hexc('#6a5070', 0.0)))
    sh = skia.Path(); sh.addRect(skia.Rect(ex - 60, top_y - 20, ex + 60, top_y + 7 * openf))
    c.drawPath(sh, P(hexc('#5a4050', 0.35), blur=3))
    c.restore()
    if glow > 0:
        c.drawCircle(ix, iy, 26 * scale, P(with_alpha(col, glow * 0.6), blur=14, blend='add'))
    # upper lid line
    lid = skia.Path()
    lid.moveTo(inner - s * 2, ey + 4)
    lid.cubicTo(inner + s * w * 0.3, top_y - tilt * 0.3, outer - s * w * 0.4, top_y + tilt * 0.2, outer + s * 4, ey - 3 - tilt * 0.4)
    c.drawPath(lid, P(OUT, stroke=6.5 * scale))
    if shape == 'fem':
        lash = skia.Path(); lash.moveTo(outer, ey - 3); lash.lineTo(outer + s * 12, ey - 12)
        c.drawPath(lash, P(OUT, stroke=4))
    low = skia.Path(); low.moveTo(outer - s * 3, ey + 2); low.quadTo(ex, ey + h * 0.62 * openf + 3, inner + s * 6, ey + 5)
    c.drawPath(low, P(with_alpha(OUT, 0.6), stroke=2))

def draw_brow(c, ex, ey, s, angry=0.0, sad=0.0, col=OUT, lift=0.0):
    w = 36
    inner = ex - s * w * 0.95; outer = ex + s * w
    yi = ey - 34 + angry * 14 - sad * 8 - lift
    yo = ey - 40 - angry * 4 + sad * 10 - lift
    p = skia.Path(); p.moveTo(inner, yi); p.quadTo(ex, min(yi, yo) - 7, outer, yo)
    c.drawPath(p, P(col, stroke=7.5))

def draw_mouth(c, expr, t=0.0, turn=0.0, cfg=None):
    mx = turn * 14
    if expr == 'neutral':
        p = skia.Path(); p.moveTo(mx - 16, 106); p.quadTo(mx, 108, mx + 16, 105)
        c.drawPath(p, P(OUT, stroke=3.5))
    elif expr == 'serious':
        p = skia.Path(); p.moveTo(mx - 18, 108); p.quadTo(mx, 104, mx + 18, 108)
        c.drawPath(p, P(OUT, stroke=3.8))
    elif expr == 'sad':
        p = skia.Path(); p.moveTo(mx - 15, 110); p.quadTo(mx, 102, mx + 15, 110)
        c.drawPath(p, P(OUT, stroke=3.5))
    elif expr == 'smirk':
        p = skia.Path(); p.moveTo(mx - 20, 106); p.quadTo(mx + 4, 110, mx + 24, 98)
        c.drawPath(p, P(OUT, stroke=4))
    elif expr in ('grin', 'shout'):
        m = skia.Path()
        if expr == 'grin':
            m.moveTo(mx - 34, 98); m.quadTo(mx, 108, mx + 34, 98); m.quadTo(mx, 142, mx - 34, 98)
        else:
            op = 1 + 0.15 * math.sin(t * 20)
            m.addOval(skia.Rect(mx - 22, 96, mx + 22, 96 + 40 * op))
        m.close()
        c.drawPath(m, P(hexc('#4a0f14')))
        c.save(); c.clipPath(m, doAntiAlias=True)
        c.drawRect(skia.Rect(mx - 40, 90, mx + 40, 108), P(hexc('#ffffff')))
        c.drawOval(skia.Rect(mx - 16, 122, mx + 16, 150), P(hexc('#d0505a')))
        if expr == 'grin':
            for fx in (-20, 20):  # fangs
                f = poly([(mx + fx - 5, 104), (mx + fx + 5, 104), (mx + fx, 116)])
                c.drawPath(f, P(hexc('#ffffff')))
        c.restore()
        c.drawPath(m, P(OUT, stroke=3.5))

def draw_band(c, kind, t=0.0, scratch=1.0):
    if kind is None:
        return
    if kind == 'kakashi':
        band = poly([(-116, -116), (118, -40), (118, 22), (-116, -72)])
        c.drawPath(band, P(hexc('#1d2438')))
        c.drawPath(band, P(OUT, stroke=3))
        c.drawLine(-110, -92, 110, -16, P(hexc('#2c3654'), stroke=6))
        c.save(); c.translate(-14, 2); c.rotate(18)
        _plate(c, 'leaf', 1.0, 0)
        c.restore()
        return
    if kind == 'oil':
        for sd in (-1, 1):
            c.drawPath(poly([(sd * 30, -112), (sd * 60, -175), (sd * 70, -110)]), P(hexc('#c8ccd6')))
            c.drawPath(poly([(sd * 30, -112), (sd * 60, -175), (sd * 70, -110)]), P(OUT, stroke=3))
        band = skia.Path(); band.addRect(skia.Rect(-112, -112, 112, -72))
        c.drawPath(band, P(hexc('#8a1a1a'))); c.drawPath(band, P(OUT, stroke=3))
        r_ = skia.RRect.MakeRectXY(skia.Rect(-56, -110, 56, -74), 6, 6)
        c.drawRRect(r_, P(shader=lin(0, -110, 0, -74, [hexc('#f0f3f8'), hexc('#a8b0bd')])))
        c.drawRRect(r_, P(OUT, stroke=3))
        c.drawCircle(0, -92, 9, P(hexc('#3a4050'), stroke=3))
        return
    band = skia.Path(); band.addRect(skia.Rect(-112, -112, 112, -72))
    c.drawPath(band, P(hexc('#1b2238')))
    c.drawPath(band, P(OUT, stroke=3))
    _plate(c, kind, scratch, t)

def leaf_symbol(c, s, col, width):
    p = skia.Path()
    # spiral
    pts = []
    for k in range(60):
        a = k / 59 * 5.2 + 0.5
        r = 2 + k / 59 * 15
        pts.append((math.cos(a) * r * s, math.sin(a) * r * s * 0.9))
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.lineTo(20 * s, -18 * s); p.lineTo(4 * s, -14 * s)
    c.drawPath(p, P(col, stroke=width))

def _plate(c, kind, scratch, t):
    r = skia.RRect.MakeRectXY(skia.Rect(-56, -110, 56, -74), 6, 6)
    c.drawRRect(r, P(shader=lin(0, -110, 0, -74, [hexc('#f0f3f8'), hexc('#a8b0bd'), hexc('#7d8594')], [0, 0.55, 1])))
    c.drawRRect(r, P(OUT, stroke=3))
    for x in (-48, 48):
        for y in (-103, -81):
            c.drawCircle(x, y, 2.4, P(hexc('#6b7280')))
    c.save(); c.translate(0, -92)
    sym_kind = kind.replace('_slash', '')
    if sym_kind == 'leaf':
        leaf_symbol(c, 0.95, hexc('#3a4050'), 3.2)
    elif sym_kind == 'rain':
        for x in (-12, -4, 4, 12):
            c.drawLine(x, -12, x, 12, P(hexc('#3a4050'), stroke=3))
    c.restore()
    if kind.endswith('_slash') or kind == 'rain' or scratch < 1.0:
        amt = 1.0 if (kind.endswith('_slash') or kind == 'rain') else 1 - scratch
        if amt > 0:
            x0, x1 = -46, -46 + 92 * amt
            c.drawLine(x0, -96, x1, -88, P(hexc('#1c1f28'), stroke=4.2))
            c.drawLine(x0, -94, x1, -86, P(hexc('#ffffff', 0.7), stroke=1.2))

def cloud_shape(cx, cy, s):
    p = skia.Path()
    for dx, dy, r in [(-0.9, 0.15, 0.42), (-0.4, -0.25, 0.55), (0.25, -0.3, 0.6), (0.85, 0.05, 0.45), (0.2, 0.25, 0.5), (-0.4, 0.25, 0.45)]:
        q = skia.Path(); q.addCircle(cx + dx * s, cy + dy * s, r * s)
        p = skia.Op(p, q, skia.PathOp.kUnion_PathOp)
    return p

def draw_red_cloud(c, cx, cy, s):
    p = cloud_shape(cx, cy, s)
    c.drawPath(p, P(hexc('#ffffff'), stroke=s * 0.16))
    c.drawPath(p, P(hexc('#c8141e')))
    c.drawPath(p, P(hexc('#ff5a50', 0.6), stroke=s * 0.05))

# ---------------------------------------------------------------- body / outfits (bust)
kw_skin_tan = [False]

def uchiha_fan(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    top = skia.Path(); top.addCircle(0, -20, 46)
    c.drawPath(top, P(hexc('#ffffff'), stroke=6))
    c.save(); c.clipRect(skia.Rect(-60, -80, 60, -12))
    c.drawCircle(0, -20, 46, P(hexc('#d0141c')))
    c.restore()
    c.drawRect(skia.Rect(-46, -14, 46, 4), P(hexc('#f4f4f4')))
    c.drawCircle(0, -20, 46, P(hexc('#ffffff'), stroke=6))
    c.drawRoundRect(skia.Rect(-12, 4, 12, 80), 6, 6, P(hexc('#f4f4f4')))
    c.restore()

def draw_bust_body(c, outfit, t=0.0, wind=0.0, collar_up=False):
    sw = math.sin(t * 1.7) * 3
    neck = smooth([(-38, 100), (38, 100), (42, 230), (-42, 230)], True, 0.2)
    c.drawPath(neck, P(OUT, stroke=OW * 2))
    if outfit in ('akatsuki', 'akatsuki_open'):
        body = smooth([(-70, 190), (-270, 260 + sw), (-360, 420), (-380, 760), (380, 760), (360, 420), (270, 260 - sw), (70, 190)], True, 0.3)
        c.drawPath(body, P(OUT, stroke=OW * 2))
        c.drawPath(body, P(shader=lin(0, 180, 0, 760, [hexc('#24232c'), hexc('#121118')])))
        # folds
        for x in (-200, -90, 120, 230):
            c.drawLine(x, 380, x * 1.1, 760, P(hexc('#000000', 0.45), stroke=10, blur=4))
        c.save(); c.clipPath(body, doAntiAlias=True)
        draw_red_cloud(c, -230, 480, 70)
        draw_red_cloud(c, 250, 560, 62)
        c.restore()
        # neck & skin
        c.drawPath(neck, P(SKIN['tan'][0] if outfit == 'akatsuki_open' else SKIN['pale'][0]))
        # high collar
        if collar_up:
            col = smooth([(-120, 140), (-150, 330), (0, 360), (150, 330), (120, 140), (0, 175)], True, 0.3)
            c.drawPath(col, P(OUT, stroke=OW * 2))
            c.drawPath(col, P(shader=lin(0, 140, 0, 360, [hexc('#2a2932'), hexc('#121118')])))
            draw_red_cloud(c, -90, 250, 34)
        else:
            lcol = poly([(-150, 150), (-60, 220), (-30, 380), (-130, 300)])
            rcol = poly([(150, 150), (60, 220), (30, 380), (130, 300)])
            for cc in (lcol, rcol):
                c.drawPath(cc, P(OUT, stroke=OW * 2))
                c.drawPath(cc, P(hexc('#26252e')))
                c.drawPath(cc, P(hexc('#c0141e', 0.9), stroke=5))
            # inner shirt V
            v = poly([(-60, 220), (0, 330), (60, 220), (40, 205), (-40, 205)])
            c.drawPath(v, P(hexc('#2c2a38')))
            c.drawPath(v, P(OUT, stroke=3))
    elif outfit in ('kimono_red', 'neji', 'robe', 'red_top', 'lavender'):
        colA, colB = {'kimono_red': ('#c8302a', '#6a3a2a'), 'neji': ('#eeeae0', '#5a4a40'), 'robe': ('#f2f0f6', '#c8c4d4'),
                      'red_top': ('#c02a30', '#f2e4d4'), 'lavender': ('#d8d0ec', '#3a3a5a')}[outfit]
        body = smooth([(-70, 190), (-260, 265 + sw), (-350, 420), (-370, 760), (370, 760), (350, 420), (260, 265 - sw), (70, 190)], True, 0.3)
        c.drawPath(body, P(OUT, stroke=OW * 2))
        c.drawPath(body, P(shader=lin(0, 180, 0, 760, [hexc(colA), mix(hexc(colA), hexc('#000000'), 0.35)])))
        c.drawPath(neck, P(SKIN['tan' if kw_skin_tan[0] else 'pale'][0]))
        v = poly([(-90, 200), (0, 420), (90, 200)])
        c.drawPath(v, P(hexc(colB))); c.drawPath(v, P(OUT, stroke=4))
        if outfit == 'kimono_red':
            vest = smooth([(-260, 280), (-90, 220), (-60, 760), (-330, 760)], True, 0.2)
            c.drawPath(vest, P(hexc('#5a6a3a'))); c.drawPath(vest, P(OUT, stroke=4))
    elif outfit in ('uchiha', 'anbu'):
        body = smooth([(-70, 190), (-255, 265 + sw), (-345, 420), (-365, 760), (365, 760), (345, 420), (255, 265 - sw), (70, 190)], True, 0.3)
        c.drawPath(body, P(OUT, stroke=OW * 2))
        c.drawPath(body, P(shader=lin(0, 180, 0, 760, [hexc('#232a40'), hexc('#121624')])))
        if outfit == 'anbu':
            vest = smooth([(-200, 280), (-80, 240), (80, 240), (200, 280), (230, 760), (-230, 760)], True, 0.2)
            c.drawPath(vest, P(OUT, stroke=OW * 2)); c.drawPath(vest, P(shader=lin(0, 240, 0, 760, [hexc('#d8dce2'), hexc('#9aa0aa')])))
            for y in (380, 470, 560):
                c.drawLine(-200, y, 200, y, P(hexc('#6a707a'), stroke=4))
        c.drawPath(neck, P(SKIN['tan' if outfit == 'uchiha' and kw_skin_tan[0] else 'pale'][0]))
        col = smooth([(-120, 120), (-130, 260), (0, 290), (130, 260), (120, 120), (0, 160)], True, 0.3)
        c.drawPath(col, P(OUT, stroke=OW * 2)); c.drawPath(col, P(shader=lin(0, 120, 0, 290, [hexc('#2c344e'), hexc('#161b2c')])))
        if outfit == 'uchiha':
            uchiha_fan(c, 230, 470, 0.9)
    elif outfit == 'naruto_jacket':
        body = smooth([(-70, 190), (-260, 265 + sw), (-350, 420), (-370, 760), (370, 760), (350, 420), (260, 265 - sw), (70, 190)], True, 0.3)
        c.drawPath(body, P(OUT, stroke=OW * 2))
        c.drawPath(body, P(hexc('#f47b20')))
        c.save(); c.clipPath(body, doAntiAlias=True)
        c.drawPath(smooth([(-400, 150), (400, 150), (400, 420), (0, 370), (-400, 420)], True, 0.3), P(hexc('#1d1d24')))
        c.drawRect(skia.Rect(-400, 420, 400, 760), P(hexc('#b8500c', 0.35), blur=30))
        c.drawLine(0, 300, 0, 760, P(hexc('#ffffff', 0.8), stroke=6))
        c.restore()
        c.drawPath(neck, P(SKIN['tan'][0]))
        col = smooth([(-110, 170), (-90, 260), (0, 280), (90, 260), (110, 170), (0, 200)], True, 0.3)
        c.drawPath(col, P(OUT, stroke=OW * 2)); c.drawPath(col, P(hexc('#f0ede6')))
    elif outfit == 'sasuke':
        body = smooth([(-70, 190), (-250, 265 + sw), (-340, 420), (-360, 760), (360, 760), (340, 420), (250, 265 - sw), (70, 190)], True, 0.3)
        c.drawPath(body, P(OUT, stroke=OW * 2))
        c.drawPath(body, P(shader=lin(-300, 0, 300, 0, [hexc('#c9cbd6'), hexc('#f4f4f8'), hexc('#b0b3c2')])))
        c.drawPath(neck, P(SKIN['pale'][0]))
        chest = poly([(-70, 200), (0, 520), (70, 200)])
        c.drawPath(chest, P(SKIN['pale'][0])); c.drawPath(chest, P(OUT, stroke=3))
        c.drawLine(-20, 330, 20, 330, P(SKIN['pale'][1], stroke=3))
        col = smooth([(-140, 150), (-70, 200), (-60, 330), (-150, 250)], True, 0.3)
        col2 = smooth([(140, 150), (70, 200), (60, 330), (150, 250)], True, 0.3)
        for cc in (col, col2):
            c.drawPath(cc, P(OUT, stroke=OW * 2)); c.drawPath(cc, P(hexc('#e8e8ee')))
            c.drawPath(cc, P(hexc('#565a72', 0.6), stroke=6))
    elif outfit == 'kakashi':
        body = smooth([(-70, 190), (-265, 262 + sw), (-355, 420), (-375, 760), (375, 760), (355, 420), (265, 262 - sw), (70, 190)], True, 0.3)
        c.drawPath(body, P(OUT, stroke=OW * 2))
        c.drawPath(body, P(hexc('#2a3146')))
        vest = smooth([(-230, 300), (-150, 250), (-90, 240), (-70, 760), (-330, 760), (-320, 420)], True, 0.3)
        vest2 = smooth([(230, 300), (150, 250), (90, 240), (70, 760), (330, 760), (320, 420)], True, 0.3)
        for v in (vest, vest2):
            c.drawPath(v, P(OUT, stroke=OW * 2)); c.drawPath(v, P(shader=lin(0, 240, 0, 760, [hexc('#5b6b3a'), hexc('#3e4a26')])))
        for x in (-200, -140, 140, 200):
            c.drawRoundRect(skia.Rect(x - 26, 470, x + 26, 600), 8, 8, P(hexc('#4a5830'))); c.drawRoundRect(skia.Rect(x - 26, 470, x + 26, 600), 8, 8, P(OUT, stroke=3))
        c.drawPath(neck, P(hexc('#2a3146')))
        col = smooth([(-150, 150), (-130, 300), (0, 300), (130, 300), (150, 150), (0, 175)], True, 0.3)
        c.drawPath(col, P(OUT, stroke=OW * 2)); c.drawPath(col, P(hexc('#56663a')))
    elif outfit == 'madara':
        body = smooth([(-70, 190), (-290, 250 + sw), (-380, 420), (-390, 760), (390, 760), (380, 420), (290, 250 - sw), (70, 190)], True, 0.3)
        c.drawPath(body, P(OUT, stroke=OW * 2))
        c.drawPath(body, P(hexc('#2a2430')))
        for side in (-1, 1):
            for k in range(4):
                plate = smooth([(side * (130 + k * 18), 230 + k * 55), (side * (330 + k * 10), 270 + k * 55),
                                (side * (350 + k * 10), 330 + k * 55), (side * (140 + k * 18), 300 + k * 55)], True, 0.2)
                c.drawPath(plate, P(OUT, stroke=OW * 2)); c.drawPath(plate, P(shader=lin(0, 230 + k * 55, 0, 330 + k * 55, [hexc('#c8242a'), hexc('#7a0e14')])))
        c.drawPath(neck, P(SKIN['pale'][0]))
        chest = smooth([(-120, 230), (120, 230), (110, 760), (-110, 760)], True, 0.2)
        c.drawPath(chest, P(OUT, stroke=OW * 2)); c.drawPath(chest, P(shader=lin(0, 230, 0, 760, [hexc('#b81e24'), hexc('#5a0a0e')])))
        for y in range(280, 760, 70):
            c.drawLine(-110, y, 110, y, P(hexc('#3a0508', 0.8), stroke=4))
    # neck shadow under chin
    c.save(); c.clipPath(neck, doAntiAlias=True)
    c.drawOval(skia.Rect(-80, 60, 80, 170), P(hexc('#8a5040', 0.5), blur=6))
    c.restore()

# ---------------------------------------------------------------- head
def draw_head(c, name, t=0.0, expr='neutral', look=(0, 0), blink=None, etype=None, angry=0.0, sad=0.0,
              turn=0.0, wind=0.0, glow=0.0, band_scratch=1.0, fox_marks=False, back_view=False, mask_mode=None,
              crack=0.0, tears=0.0, tear_col='#bfe6ff'):
    cfg = CHAR[name]
    sk, skd, skh = SKIN[cfg['skin']]
    if etype is None:
        etype = cfg.get('eye_type', 'normal')
    if blink is None:
        ph = (t + hash(name) % 7 * 0.37) % 4.1
        blink = 1.0 if ph < 0.12 else 0.0
    back, front = hair_shapes(cfg['hairstyle'], t, wind)
    hcol, hdark, hhi = hexc(cfg['hair']), hexc(cfg['hair_dark']), hexc(cfg['hair_hi'])
    draw_hair(c, back, hcol, hdark, hhi)
    if back_view:
        cover = skia.Path(); cover.addOval(skia.Rect(-112, -170, 112, 150))
        draw_hair(c, [cover] + front, hcol, hdark, hhi)
        return
    # ears
    for s in (-1, 1):
        ear = smooth([(s * 96, -20), (s * 120, -30), (s * 124, 10), (s * 108, 52), (s * 92, 50)], True, 0.4)
        c.drawPath(ear, P(OUT, stroke=OW * 2)); c.drawPath(ear, P(sk))
        c.drawLine(s * 104, -8, s * 110, 30, P(skd, stroke=3))
        if cfg.get('piercings'):
            for k in range(5):
                c.drawCircle(s * (114 - k * 2), -18 + k * 13, 3.2, P(hexc('#c8ccd6')))
    f = face_path(turn)
    c.drawPath(f, P(OUT, stroke=OW * 2))
    c.drawPath(f, P(sk))
    c.save(); c.clipPath(f, doAntiAlias=True)
    # cel shade side + under hair
    c.drawPath(smooth([(60 + turn * 30, -200), (130, -200), (130, 200), (20, 200), (70 + turn * 20, 60)], True, 0.4), P(with_alpha(skd, 0.55)))
    c.drawRect(skia.Rect(-120, -200, 120, -58), P(with_alpha(skd, 0.6), blur=12))
    c.drawOval(skia.Rect(-80, 50, -40, 80), P(hexc('#ff8a8a', 0.18), blur=8))
    c.drawOval(skia.Rect(40, 50, 80, 80), P(hexc('#ff8a8a', 0.18), blur=8))
    if cfg.get('scars'):
        for k in range(6):
            yy = -60 + k * 30
            c.drawPath(smooth([(-100, yy), (-70, yy + 8), (-40, yy - 4), (-20, yy + 10)], False), P(hexc('#b88070'), stroke=5))
        c.drawRect(skia.Rect(-110, -100, -20, 160), P(hexc('#d7b2a2', 0.35)))
    if mask_mode == 'tobi_mask' and crack < 1.0:
        pass
    c.restore()

    tx = turn * 18
    if cfg.get('mask'):
        pass
    # eyes
    for s in (-1, 1):
        ex = s * 48 + tx
        e_t = etype
        if name == 'kakashi' and s == 1 and etype != 'sharingan_reveal':
            e_t = None  # covered by band
        if name == 'kakashi' and etype == 'sharingan_reveal':
            e_t = 'sharingan' if s == 1 else 'normal'
        if name == 'obito':
            e_t = 'sharingan' if s == -1 else 'rinnegan'
        if etype == 'dual':
            e_t = 'mangekyo' if s == -1 else 'rinnegan'
        if e_t is None:
            continue
        if e_t == 'closed_smile' and name == 'kakashi' and s == 1:
            continue
        draw_eye(c, ex, 0, s, cfg, look, blink, e_t, angry, t, glow)
        draw_brow(c, ex, 0, s, angry, sad, col=OUT if name not in ('naruto', 'pain', 'kakashi') else mix(hdark, OUT, 0.5))
    if name == 'kakashi' and etype == 'sharingan_reveal':
        c.drawLine(48 + tx, -46, 52 + tx, 52, P(hexc('#9a5a50'), stroke=4))
    if cfg.get('red_lines'):
        for s in (-1, 1):
            c.drawLine(s * 46 + tx, 20, s * 52 + tx, 70, P(hexc('#c0242a'), stroke=5))
    if cfg.get('wrinkles'):
        for s in (-1, 1):
            c.drawPath(smooth([(s * 30 + tx, 30), (s * 40 + tx, 70), (s * 30 + tx, 100)], False), P(skd, stroke=3))
            c.drawLine(s * 70 + tx, -40, s * 90 + tx, -36, P(skd, stroke=3))
    if etype == 'byakugan' and cfg.get('eye_type') != 'byakugan':
        pass
    if etype == 'byakugan':
        for s in (-1, 1):
            for k in range(3):
                c.drawLine(s * (78 + k * 4) + tx, -14 + k * 10, s * (96 + k * 6) + tx, -22 + k * 14, P(skd, stroke=2.4))
    if cfg.get('tear_lines'):
        for s in (-1, 1):
            c.drawLine(s * 40 + tx, 18, s * 50 + tx, 42, P(skd, stroke=3))
    if tears > 0:
        for s in (-1, 1):
            ty = 20 + tears * 70
            c.drawPath(smooth([(s * 44 + tx, 18), (s * 48 + tx, ty - 10), (s * 46 + tx, ty)], False), P(hexc(tear_col, 0.85), stroke=5 if tear_col == '#bfe6ff' else 7))
    # nose
    c.drawPath(smooth([(4 + tx * 1.4, 52), (-4 + tx * 1.4, 64), (6 + tx * 1.4, 66)], False), P(with_alpha(skd, 1), stroke=3))
    if cfg.get('piercings'):
        for k in range(3):
            for s in (-1, 1):
                c.drawCircle(s * 12 + tx, 14 + k * 16, 3.6, P(hexc('#d6dae4')))
                c.drawCircle(s * 12 + tx, 14 + k * 16, 3.6, P(OUT, stroke=1))
        for s in (-1, 1):
            c.drawCircle(s * 10 + tx, 118, 3.4, P(hexc('#d6dae4')))
    if cfg.get('whiskers'):
        for s in (-1, 1):
            for k in range(3):
                y = 52 + k * 15
                wsc = 1.6 if fox_marks else 1.0
                c.drawLine(s * 58 + tx, y, s * (88) + tx, y + (k - 1) * 5, P(OUT, stroke=3.5 * wsc))
    if cfg.get('mask'):
        m = smooth([(-104, 30), (-30, 34), (0, 18), (30, 34), (104, 30), (100, 80), (60, 140), (0, 165), (-60, 140), (-100, 80)], True, 0.3)
        c.save(); c.clipPath(f, doAntiAlias=True)
        c.drawPath(m, P(hexc('#252c40')))
        c.drawPath(m, P(hexc('#11151f', 0.6), stroke=6))
        c.drawPath(smooth([(0, 22), (-4, 70), (6, 74)], False), P(hexc('#11151f'), stroke=3))
        c.restore()
    else:
        draw_mouth(c, expr, t, turn, cfg)
        if cfg.get('labret'):
            c.drawCircle(0 + tx, 124, 3.5, P(hexc('#d6dae4')))
        if cfg.get('lips'):
            c.drawLine(-10 + tx, 106, 10 + tx, 106, P(hexc('#9a5a7a'), stroke=4))
    band_on_top = cfg['hairstyle'] in ('naruto', 'pain')
    draw_hair(c, front if band_on_top else front[:1], hcol, hdark, hhi)
    bk = cfg.get('band')
    if bk == 'kakashi' and etype == 'sharingan_reveal':
        bk = 'leaf'
    draw_band(c, bk, t, band_scratch)
    if not band_on_top:
        draw_hair(c, front[1:], hcol, hdark, hhi)
    if cfg['hairstyle'] == 'konan':
        # paper flower
        c.save(); c.translate(-80, -120)
        for k in range(6):
            c.save(); c.rotate(k * 60 + t * 5)
            pet = smooth([(0, 0), (14, -10), (28, 0), (14, 10)], True, 0.5)
            c.drawPath(pet, P(hexc('#f8f2f4'))); c.drawPath(pet, P(hexc('#b8a0b0'), stroke=2))
            c.restore()
        c.drawCircle(0, 0, 6, P(hexc('#e8c0d0')))
        c.restore()
    if cfg.get('horns'):
        for s in (-1, 1):
            hp_ = poly([(s * 60, -150), (s * 90, -270), (s * 100, -150)])
            c.drawPath(hp_, P(OUT, stroke=6)); c.drawPath(hp_, P(hexc('#f4f2f8')))
    if cfg.get('third_eye'):
        te = smooth([(-16 + tx, -60), (0 + tx, -76), (16 + tx, -60), (0 + tx, -46)], True, 0.4)
        c.drawPath(te, P(hexc('#ff1010', 0.6 + 0.4 * glow), blur=8, blend='add'))
        c.drawPath(te, P(hexc('#d0121a')))
        for k in range(1, 3):
            c.drawCircle(tx, -61, k * 4, P(hexc('#2a0000'), stroke=1.2))
    if mask_mode == 'tobi_mask':
        draw_tobi_mask(c, t, crack)

def draw_tobi_mask(c, t, crack=0.0):
    """Orange spiral mask with right-eye hole (screen left). crack 0..1 breaks it apart."""
    m = smooth([(-108, -150), (0, -175), (108, -150), (112, 40), (80, 140), (0, 168), (-80, 140), (-112, 40)], True, 0.45)
    pieces = [(m, 0, 0)]
    if crack > 0.3:
        L = poly([(-200, -300), (12, -300), (-10, -40), (18, 40), (-6, 300), (-200, 300)])
        R = poly([(200, -300), (12, -300), (-10, -40), (18, 40), (-6, 300), (200, 300)])
        off = ease_out((crack - 0.3) / 0.7) * 260
        pieces = [(skia.Op(m, L, skia.PathOp.kIntersect_PathOp), -off, off * 0.4, -off * 0.08),
                  (skia.Op(m, R, skia.PathOp.kIntersect_PathOp), off, off * 0.6, off * 0.1)]
    else:
        pieces = [(m, 0, 0, 0)]
    for path, dx, dy, rot in pieces:
        c.save(); c.translate(dx, dy); c.rotate(rot * 60)
        c.drawPath(path, P(OUT, stroke=OW * 2))
        c.drawPath(path, P(shader=lin(-110, -170, 110, 170, [hexc('#ff9a2a'), hexc('#e8641a'), hexc('#b8420c')])))
        c.save(); c.clipPath(path, doAntiAlias=True)
        sp = skia.Path()
        cx, cy = -46, 0
        for k in range(220):
            a = k / 219 * 6.6 * math.pi
            r = 8 + k / 219 * 210
            x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
            sp.moveTo(x, y) if k == 0 else sp.lineTo(x, y)
        c.drawPath(sp, P(hexc('#8a2a06', 0.85), stroke=6))
        c.drawOval(skia.Rect(-80, -40, -12, 30), P(hexc('#0a0305')))
        c.drawCircle(-46, -4, 14 + 2 * math.sin(t * 4), P(hexc('#ff1a1a', 0.9), blur=6, blend='add'))
        c.drawCircle(-46, -4, 8, P(hexc('#d0121a')))
        c.restore()
        if crack > 0.05 and crack <= 0.3:
            cl = poly([(12, -170), (-6, -80), (14, -40), (-8, 30), (10, 80), (-4, 170)], close=False)
            c.drawPath(cl, P(hexc('#1a0500'), stroke=4))
        c.restore()

# ---------------------------------------------------------------- bust composition
def draw_bust(c, name, x, y, s, outfit=None, **kw):
    outfit = outfit or {'sakura': 'red_top', 'hinata': 'lavender', 'momoshiki': 'robe', 'naruto_t': 'naruto_jacket', 'minato': 'kakashi', 'kushina': 'neji', 'naruto_c': 'naruto_jacket', 'sasuke_a': 'sasuke', 'jiraiya': 'kimono_red', 'neji': 'neji', 'nagato': 'akatsuki',
                        'madara_old': 'robe', 'kaguya': 'robe', 'naruto_u': 'uchiha', 'naruto_kid': 'uchiha', 'sasuke_kid': 'uchiha', 'itachi_y': 'anbu', 'shisui': 'uchiha',
                        'naruto': 'naruto_jacket', 'sasuke': 'sasuke', 'pain': 'akatsuki', 'kakashi': 'kakashi',
                        'itachi': 'akatsuki', 'konan': 'akatsuki', 'madara': 'madara', 'obito': 'akatsuki'}[name]
    c.save(); c.translate(x, y); c.scale(s, s)
    t = kw.get('t', 0.0)
    breathe = math.sin(t * 2.2) * 3
    c.save(); c.translate(0, breathe * 0.5)
    collar_up = kw.pop('collar_up', name in ('itachi',))
    kw_skin_tan[0] = CHAR[name]['skin'] == 'tan'
    c.scale(0.78, 1.0)
    draw_bust_body(c, outfit, t, kw.get('wind', 0.0), collar_up=False)
    c.restore()
    c.save(); c.translate(0, breathe); c.rotate(kw.pop('tilt', 0.0))
    draw_head(c, name, **kw)
    c.restore()
    if collar_up and outfit == 'akatsuki':
        col = smooth([(-150, 120), (-170, 320), (0, 350), (170, 320), (150, 120), (60, 160), (0, 175), (-60, 160)], True, 0.3)
        c.drawPath(col, P(OUT, stroke=OW * 2))
        c.drawPath(col, P(shader=lin(0, 120, 0, 350, [hexc('#2a2932'), hexc('#121118')])))
        c.drawPath(smooth([(-150, 120), (-60, 160), (0, 175), (60, 160), (150, 120)], False), P(hexc('#c0141e'), stroke=6))
        c.save(); c.clipPath(col, doAntiAlias=True); draw_red_cloud(c, -95, 250, 36); c.restore()
    c.restore()

# ---------------------------------------------------------------- full body figure (wide shots)
def draw_figure(c, name, x, y, s, pose='stand', t=0.0, facing=1, wind=0.0, outfit=None, head_kw=None, back=False, arm=0.0, head_scale=0.66, sword=False):
    """Standing figure, feet at (x,y). Total height ~ 980 units * s (head 330 units)."""
    head_kw = head_kw or {}
    outfit = outfit or {'sakura': 'red_top', 'hinata': 'lavender', 'momoshiki': 'robe', 'naruto_t': 'naruto_jacket', 'minato': 'kakashi', 'kushina': 'neji', 'naruto_c': 'naruto_jacket', 'sasuke_a': 'sasuke', 'jiraiya': 'kimono_red', 'neji': 'neji', 'nagato': 'akatsuki',
                        'madara_old': 'robe', 'kaguya': 'robe', 'naruto_u': 'uchiha_adult', 'naruto_kid': 'uchiha', 'sasuke_kid': 'uchiha', 'itachi_y': 'anbu', 'shisui': 'uchiha_adult',
                        'naruto': 'akatsuki', 'pain': 'akatsuki', 'itachi': 'akatsuki', 'konan': 'akatsuki',
                        'obito': 'akatsuki', 'sasuke': 'sasuke', 'kakashi': 'kakashi', 'madara': 'madara', 'naruto_j': 'naruto_jacket'}.get(name, 'akatsuki')
    c.save(); c.translate(x, y); c.scale(s * facing, s)
    flap = math.sin(t * 6 + x) * 20 * (0.3 + wind)
    if pose == 'kneel':
        c.translate(0, 0)
    body_top = -760
    HS = head_scale
    if outfit == 'akatsuki':
        hem = -20 if pose != 'kneel' else -10
        cloak = smooth([(-70, body_top + 10), (-170, body_top + 80), (-200, -300), (-250 - flap, hem), (-60, hem + 15),
                        (60, hem + 15), (250 + flap * 0.6, hem), (200, -300), (170, body_top + 80), (70, body_top + 10)], True, 0.3)
        if pose == 'kneel':
            cloak = smooth([(-70, body_top + 260), (-190, body_top + 330), (-260, -120), (-300, -10), (300, -10), (240, -120), (190, body_top + 330), (70, body_top + 260)], True, 0.3)
        # legs (sandals) under cloak
        if pose != 'kneel':
            for lx in (-60, 60):
                c.drawRect(skia.Rect(lx - 28, -60, lx + 28, 0), P(hexc('#22222c')))
                c.drawRoundRect(skia.Rect(lx - 34, -18, lx + 36, 4), 6, 6, P(hexc('#1a1a22')))
        c.drawPath(cloak, P(OUT, stroke=OW * 2.4))
        c.drawPath(cloak, P(shader=lin(-200, 0, 200, 0, [hexc('#2a2932'), hexc('#18171e'), hexc('#0c0b10')])))
        c.save(); c.clipPath(cloak, doAntiAlias=True)
        draw_red_cloud(c, -110, body_top + 330 if pose != 'kneel' else -200, 60)
        draw_red_cloud(c, 100, -200 if pose != 'kneel' else -80, 66)
        draw_red_cloud(c, -60, -60, 48)
        c.drawLine(0, body_top + 120, 0, 0, P(hexc('#000000', 0.5), stroke=6))
        c.restore()
        # collar
        col = smooth([(-95, body_top - 30), (-130, body_top + 100), (0, body_top + 140), (130, body_top + 100), (95, body_top - 30), (0, body_top + 10)], True, 0.3)
        hy = body_top - 105
        if pose == 'kneel':
            c.translate(0, 250)
        # arm
        if arm > 0:
            sl = smooth([(110, body_top + 100), (110 + 260 * arm, body_top + 160 - 60 * arm), (120 + 290 * arm, body_top + 250 - 60 * arm), (130, body_top + 260)], True, 0.3)
            c.drawPath(sl, P(OUT, stroke=OW * 2)); c.drawPath(sl, P(hexc('#1d1c24')))
            hx, hyy = 130 + 300 * arm, body_top + 200 - 60 * arm
            c.drawCircle(hx, hyy, 38, P(OUT, stroke=OW * 2)); c.drawCircle(hx, hyy, 38, P(SKIN['tan'][0] if name == 'naruto' else SKIN['pale'][0]))
        c.save(); c.translate(0, hy); c.scale(HS, HS)
        draw_head(c, name, t=t, wind=wind, back_view=back, **head_kw)
        c.restore()
        c.drawPath(col, P(OUT, stroke=OW * 2.2))
        c.drawPath(col, P(shader=lin(0, body_top - 40, 0, body_top + 150, [hexc('#2a2932'), hexc('#121118')])))
        c.drawPath(smooth([(-95, body_top - 30), (0, body_top + 10), (95, body_top - 30)], False), P(hexc('#c0141e'), stroke=8))
        c.save(); c.clipPath(col, doAntiAlias=True); draw_red_cloud(c, -70, body_top + 60, 30); c.restore()
    else:
        # clothed humanoid (sasuke / kakashi / madara / naruto jacket)
        pal = {
            'sasuke': (hexc('#eceef4'), hexc('#2a2d44'), hexc('#6a4a9a'), SKIN['pale'][0]),
            'kakashi': (hexc('#4e5c32'), hexc('#262c40'), hexc('#262c40'), SKIN['pale'][0]),
            'madara': (hexc('#b01c22'), hexc('#2a2430'), hexc('#7a0e14'), SKIN['pale'][0]),
            'naruto_jacket': (hexc('#f47b20'), hexc('#1d1d24'), hexc('#f47b20'), SKIN['tan'][0]),
            'uchiha': (hexc('#202842'), hexc('#d8d4c8'), hexc('#202842'), SKIN['tan' if CHAR[name]['skin'] == 'tan' else 'pale'][0]),
            'uchiha_adult': (hexc('#202842'), hexc('#151a2a'), hexc('#6a4a9a'), SKIN['tan' if CHAR[name]['skin'] == 'tan' else 'pale'][0]),
            'anbu': (hexc('#c8ccd4'), hexc('#15161c'), hexc('#15161c'), SKIN['pale'][0]),
            'kimono_red': (hexc('#c8302a'), hexc('#5a6a3a'), hexc('#5a6a3a'), SKIN['tan'][0]),
            'neji': (hexc('#eeeae0'), hexc('#3a3236'), hexc('#3a3236'), SKIN['pale'][0]),
            'red_top': (hexc('#c02a30'), hexc('#2a2a30'), hexc('#2a2a30'), SKIN['pale'][0]),
            'lavender': (hexc('#d8d0ec'), hexc('#2a2a4a'), hexc('#2a2a4a'), SKIN['pale'][0]),
            'robe': (hexc('#f2f0f6'), hexc('#d8d4e4'), hexc('#c8c4d4'), SKIN['zetsu'][0] if name == 'kaguya' else SKIN['pale'][0]),
        }[outfit]
        top, pants, belt, skin = pal
        swing = math.sin(t * 5) * 6
        # legs
        for lx, sg in ((-55, 1), (55, -1)):
            leg = smooth([(lx - 40, -380), (lx + 40, -380), (lx + 36 + sg * swing, -40), (lx - 34 + sg * swing, -40)], True, 0.2)
            c.drawPath(leg, P(OUT, stroke=OW * 2)); c.drawPath(leg, P(pants))
            c.drawRoundRect(skia.Rect(lx - 40 + sg * swing, -50, lx + 48 + sg * swing, 4), 10, 10, P(OUT, stroke=OW * 2))
            c.drawRoundRect(skia.Rect(lx - 40 + sg * swing, -50, lx + 48 + sg * swing, 4), 10, 10, P(hexc('#2a2a34')))
        torso = smooth([(-80, body_top + 20), (-170, body_top + 80), (-150, -360), (150, -360), (170, body_top + 80), (80, body_top + 20)], True, 0.25)
        if outfit == 'madara':
            c.drawPath(torso, P(OUT, stroke=OW * 2)); c.drawPath(torso, P(hexc('#2a2632')))
            for k in range(7):  # skirt plates
                kx = -150 + k * 50
                plate = smooth([(kx - 30, -400), (kx + 30, -400), (kx + 38 + (kx) * 0.15, -120), (kx - 38 + kx * 0.15, -120)], True, 0.15)
                c.drawPath(plate, P(OUT, stroke=OW * 1.5)); c.drawPath(plate, P(shader=lin(0, -400, 0, -120, [hexc('#c8242a'), hexc('#6a0a10')])))
            torso = smooth([(-150, body_top + 70), (150, body_top + 70), (140, -390), (-140, -390)], True, 0.2)
            top = hexc('#b81e24')
        c.drawPath(torso, P(OUT, stroke=OW * 2)); c.drawPath(torso, P(top))
        c.save(); c.clipPath(torso, doAntiAlias=True)
        c.drawRect(skia.Rect(60, -800, 300, 0), P(hexc('#000000', 0.25)))
        if outfit == 'madara':
            for k in range(5):
                c.drawLine(-160, body_top + 150 + k * 60, 160, body_top + 150 + k * 60, P(hexc('#5a0508', 0.9), stroke=5))
        c.restore()
        if outfit == 'sasuke':
            c.drawPath(smooth([(-60, body_top + 20), (0, -420), (60, body_top + 20)], True, 0.2), P(SKIN['pale'][0]))
            c.drawPath(smooth([(-160, -400), (0, -380), (160, -400), (160, -350), (0, -330), (-160, -350)], True, 0.2), P(belt))
        # arms
        for sd in (-1, 1):
            ext = arm if sd == 1 else 0
            ax0, ay0 = sd * 160, body_top + 80
            ax1, ay1 = sd * (190 + 250 * ext), body_top + 330 - 260 * ext
            dx, dy = ax1 - ax0, ay1 - ay0; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
            armp = poly([(ax0 + nx * 48, ay0 + ny * 48), (ax1 + nx * 28, ay1 + ny * 28), (ax1 - nx * 28, ay1 - ny * 28), (ax0 - nx * 48, ay0 - ny * 48)])
            c.drawPath(armp, P(OUT, stroke=OW * 2)); c.drawPath(armp, P(top if outfit != 'kakashi' else pants))
            hand = smooth([(ax1 + nx * 26, ay1 + ny * 26), (ax1 + dx / L * 50 + nx * 20, ay1 + dy / L * 50 + ny * 20), (ax1 + dx / L * 64, ay1 + dy / L * 64),
                           (ax1 + dx / L * 50 - nx * 20, ay1 + dy / L * 50 - ny * 20), (ax1 - nx * 26, ay1 - ny * 26)], True, 0.4)
            c.drawPath(hand, P(OUT, stroke=OW * 2)); c.drawPath(hand, P(skin))
        if outfit == 'madara':
            for sd in (-1, 1):
                pad = smooth([(sd * 90, body_top + 30), (sd * 230, body_top + 50), (sd * 250, body_top + 170), (sd * 130, body_top + 150)], True, 0.3)
                c.drawPath(pad, P(OUT, stroke=OW * 2)); c.drawPath(pad, P(shader=lin(0, body_top + 30, 0, body_top + 170, [hexc('#d02a30'), hexc('#7a0e14')])))
        if outfit in ('uchiha', 'uchiha_adult') and back:
            uchiha_fan(c, 0, body_top + 220, 1.3)
        if sword:
            hx_, hy_ = 190 + 250 * arm, body_top + 330 - 260 * arm
            c.save(); c.translate(hx_, hy_); c.rotate(-60 + 50 * arm)
            c.drawRect(skia.Rect(-6, -420, 6, 0), P(shader=lin(-6, 0, 6, 0, [hexc('#8a909c'), hexc('#ffffff'), hexc('#8a909c')])))
            c.drawRect(skia.Rect(-10, 0, 10, 90), P(hexc('#1a1a22')))
            c.restore()
        if outfit == 'kakashi':
            c.drawPath(smooth([(-110, body_top + 10), (0, body_top + 60), (110, body_top + 10), (110, body_top - 30), (-110, body_top - 30)], True, 0.3), P(hexc('#56663a')))
        c.save(); c.translate(0, body_top - 95); c.scale(HS, HS)
        draw_head(c, name, t=t, wind=wind, back_view=back, **head_kw)
        c.restore()
    c.restore()

def figure_hand(c, name):
    pass

# ---------------------------------------------------------------- Kurama
def draw_kurama(c, x, y, s, t=0.0, eye_glow=1.0, grin=1.0, only_eyes=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if only_eyes:
        for sd in (-1, 1):
            c.save(); c.translate(sd * 170, 0); c.rotate(sd * -14)
            e = smooth([(-sd * 90, 20), (0, -40), (sd * 100, -30), (sd * 60, 30)], True, 0.5)
            c.drawPath(e, P(hexc('#ff3010', 0.6 * eye_glow), blur=40, blend='add'))
            c.drawPath(e, P(shader=rad(0, 0, 100, [hexc('#ffdd40'), hexc('#ff5010'), hexc('#a01000')])))
            c.drawOval(skia.Rect(-10, -36, 10, 26), P(hexc('#120000')))
            c.drawPath(e, P(OUT, stroke=6))
            c.restore()
        if grin > 0:
            m = smooth([(-300, 160), (0, 260), (300, 160), (0, 330)], True, 0.5)
            c.drawPath(m, P(hexc('#3a0004', grin)))
            for k in range(-7, 8):
                xx = k * 38
                yy = 160 + 100 * (1 - (k / 8) ** 2)
                c.drawPath(poly([(xx - 14, yy - 30), (xx + 14, yy - 30), (xx, yy + 10)]), P(hexc('#fff6e8', grin)))
        c.restore()
        return
    fur = hexc('#f0661a'); furd = hexc('#a8320a'); furh = hexc('#ffb050')
    # ears
    for sd in (-1, 1):
        ear = poly([(sd * 160, -200), (sd * 330, -560), (sd * 380, -120)])
        c.drawPath(ear, P(OUT, stroke=10)); c.drawPath(ear, P(fur))
        inner = poly([(sd * 200, -220), (sd * 320, -470), (sd * 340, -170)])
        c.drawPath(inner, P(hexc('#2a0805')))
    head = smooth([(-400, -120), (-260, -280), (0, -320), (260, -280), (400, -120), (450, 60), (330, 150), (180, 300), (90, 440), (0, 470), (-90, 440), (-180, 300), (-330, 150), (-450, 60)], True, 0.4)
    c.drawPath(head, P(OUT, stroke=12)); c.drawPath(head, P(shader=rad(0, -100, 520, [furh, fur, furd], [0, 0.55, 1])))
    c.save(); c.clipPath(head, doAntiAlias=True)
    # fur tufts
    for k in range(18):
        a = k / 18 * 6.28
        c.drawLine(math.cos(a) * 300, math.sin(a) * 260, math.cos(a) * 480, math.sin(a) * 420, P(furd, stroke=10))
    # black markings
    for sd in (-1, 1):
        mk = smooth([(sd * 60, -120), (sd * 280, -200), (sd * 380, -60), (sd * 200, -70)], True, 0.4)
        c.drawPath(mk, P(hexc('#1a0402')))
    c.restore()
    for sd in (-1, 1):
        c.save(); c.translate(sd * 170, -60); c.rotate(sd * -16)
        e = smooth([(-sd * 90, 20), (0, -40), (sd * 100, -30), (sd * 60, 30)], True, 0.5)
        c.drawPath(e, P(hexc('#ff3010', 0.6 * eye_glow), blur=30, blend='add'))
        c.drawPath(e, P(shader=rad(0, 0, 100, [hexc('#ffe060'), hexc('#ff5010'), hexc('#a01000')])))
        c.drawOval(skia.Rect(-9, -34, 9, 24), P(hexc('#120000')))
        c.drawCircle(-20, -16, 7, P(hexc('#ffffff', 0.9)))
        c.drawPath(e, P(OUT, stroke=6))
        c.restore()
    # snout & nose
    sn = smooth([(-150, 60), (0, 20), (150, 60), (110, 300), (0, 430), (-110, 300)], True, 0.5)
    c.drawPath(sn, P(hexc('#ffc070', 0.55)))
    c.drawOval(skia.Rect(-46, 330, 46, 395), P(hexc('#1a0402')))
    c.drawOval(skia.Rect(-26, 338, 0, 352), P(hexc('#ffffff', 0.4)))
    for sd in (-1, 1):
        c.drawPath(smooth([(sd * 40, 40), (sd * 90, 200), (sd * 60, 330)], False), P(hexc('#a8320a'), stroke=8))
    # grin
    m = smooth([(-280, 210), (-60, 300 + 30 * grin), (0, 400), (60, 300 + 30 * grin), (280, 210), (0, 470 + 30 * grin)], True, 0.5)
    c.drawPath(m, P(hexc('#3a0004')))
    c.save(); c.clipPath(m, doAntiAlias=True)
    for k in range(-6, 7):
        xx = k * 40
        yy = 250 + abs(k) * -8 + 60
        c.drawPath(poly([(xx - 16, yy - 60), (xx + 16, yy - 60), (xx, yy + 30 + 20 * grin)]), P(hexc('#fff6e8')))
    c.restore()
    c.drawPath(m, P(OUT, stroke=6))
    c.restore()
