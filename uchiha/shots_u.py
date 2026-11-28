"""Shots for 'What If Naruto Was Born an Uchiha?'. fn(c, t, d)."""
import math
import skia
from gfx import *
from fx import *
from chars import *
from shots import Cam, lit, side_light, under_light, dark_top, lightning_flash_at
from fx_u import *

TITLE = ('WHAT IF NARUTO', 'WAS BORN AN UCHIHA?')
NU = 'naruto_u'

def kurama_cloak_glow(c, x, y, s, t, a=1.0):
    flame_aura(c, (x, y), t, '#ff7a10', '#ffe070', s, 22, 900 * s, 700 * s, seed=5, a=a)

# ================================================================ HOOK
def hook(c, t, d):
    fl = lightning_flash_at(t, [0.05, 1.7])
    with Cam(c, 1.0 + 0.07 * t / d, 0, 0, 0, 2 + 4 * fl, t):
        sky(c, [hexc('#0a0206'), hexc('#3a0812'), hexc('#7a1a1a')])
        clouds(c, t, (110, 40, 50), 0.6, 40, -100, 700, 5, 1.2)
        susanoo(c, 960, 1300, 1.05, t, fox=True, build=ease(seg(t, 0.2, 2.2)), sword=ease(seg(t, 1.4, 2.6)), a=0.85)
        def draw():
            draw_bust(c, NU, 960, 520, 1.45, t=t, expr='serious', etype='mangekyo_n' if t > 0.55 else 'normal', glow=ease(seg(t, 0.5, 0.9)),
                      angry=0.6, blink=0 if t > 0.5 else 1, wind=0.6)
        lit(c, draw, [side_light('#ff5a10', 0.3, False), under_light('#ff7a10', 0.35)], shadow=dark_top(0.5, 0, H * 0.4))
        particles(c, t, 60, '#ffa040', 4, (0, 0, W, H), 100, (2, 4))
    flash(c, fl * 0.5 + 0.7 * (1 - seg(t, 0.5, 0.8)) * (t > 0.5), '#ffdcc0')
    vignette(c, 0.8)

def hook2(c, t, d):
    with Cam(c, 1.15 - 0.12 * ease(t / d), 0, 0, 0, 3, t):
        sky(c, [hexc('#08040a'), hexc('#2a0a14'), hexc('#5a1218')])
        clouds(c, t, (90, 40, 50), 0.6, 40)
        k = ease(seg(t, 0.0, 3.0))
        susanoo(c, 960, 1200, 1.1, t, fox=True, build=1.0, sword=1.0, a=0.9)
        def draw():
            draw_figure(c, NU, 960, 1060, 0.5, t=t, wind=1.0, head_kw=dict(etype='mangekyo_n', glow=1, blink=0, angry=0.6, expr='serious'))
        lit(c, draw, [under_light('#ff7a10', 0.4), side_light('#ff9a40', 0.3, True)])
        kurama_cloak_glow(c, 960, 1080, 0.8, t, 0.6)
        speed_lines(c, 960, 500, t, '#ffd0a0', 50, 0.2)
    vignette(c, 0.8)

# ================================================================ BIRTH
def night(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, -40 * t / d, 0, 0, 2 + 3 * seg(t, 2.0, 2.4), t):
        konoha(c, t, -60 * t / d, 'night', faces=True)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ff3010', 0.12), blend='add'))
        kurama_full(c, 1250, 1040, 0.6, t, 1.0, 1.0)
        for i in range(6):
            smoke_column(c, t, 200 + i * 300, 1000, 500, 150, (60, 30, 30), 0.5, 80 + i)
        particles(c, t, 80, '#ff7a30', 30, (0, 0, W, H), 120, (2, 4))
        # masked man on a roof
        c.saveLayer(None, None)
        draw_figure(c, 'obito', 330, 900, 0.28, t=t, head_kw=dict(blink=0, mask_mode='tobi_mask'))
        c.restore()
        if t > 1.5:
            p_ = seg(t, 1.5, 2.5)
            c.drawLine(380, 650, 380 + 380 * p_, 650 - 10 * p_, P(hexc('#ff2020', 0.5), stroke=6, blur=6, blend='add'))
    vignette(c, 0.85)

def seal(c, t, d):
    with Cam(c, 1.0 + 0.12 * ease(t / d), 0, 0, 0, 2 * seg(t, 1.5, 2.0), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 560, 1200, [hexc('#3a1a10'), hexc('#0a0406')])))
        # vortex of fox chakra spiraling into the baby
        k = ease(seg(t, 0.3, 3.5))
        c.save(); c.translate(960, 560); c.rotate(t * 120)
        for i in range(14):
            p = skia.Path(); r0 = 900 * (1 - k * 0.6)
            p.addArc(skia.Rect(-r0 + i * 40, -r0 * 0.6 + i * 25, r0 - i * 40, r0 * 0.6 - i * 25), i * 25, 160)
            c.drawPath(p, P(hexc('#ff7a10', 0.25), stroke=30, blur=10, blend='add'))
        c.restore()
        # the Fourth's sealing light from above-left
        light_rays(c, 300, -200, t, '#a8d0ff', 10, 0.18, 1800, 0.7, 50)
        glow_orb(c, 420, 260, 90, '#80c0ff', 0.7)
        baby(c, 1060, 600, 1.3, t, seal=ease(seg(t, 1.0, 3.0)))
        glow_orb(c, 1110, 620, 140 * k, '#ffa040', 0.7)
        particles(c, t, 60, '#ffb060', 31, (0, 0, W, H), 0, (2, 4), drift=80)
    flash(c, 0.6 * (1 - seg(t, 3.2, 3.8)) * (t > 3.2), '#fff0d0')
    vignette(c, 0.85)

def baby_shot(c, t, d):
    with Cam(c, 1.2 + 0.1 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 540, 1000, [hexc('#2a1a24'), hexc('#06040a')])))
        light_rays(c, 960, -100, t, '#ffe0c0', 10, 0.12, 1400, 0.6)
        baby(c, 1020, 600, 1.6, t, seal=1.0)
        # baby opens eyes for a moment: tiny red glint
        if t > 1.0:
            glow_orb(c, 1020 - 1.6 * 130, 600 - 1.6 * 110, 30, '#ff2020', seg(t, 1.0, 1.4))
    vignette(c, 0.85)

# ================================================================ CHILDHOOD
def child(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, -40 * t / d, 0, 0, 0, t):
        konoha(c, t, -80 * t / d, 'dusk')
        c.drawRect(skia.Rect(-W, 900, 2 * W, 2 * H), P(hexc('#2a1c1c')))
        r = rng_for(19)
        for i in range(9):
            x = 160 + i * 200 + r.uniform(-30, 30)
            if 800 < x < 1120:
                continue
            person(c, x, 1050, r.uniform(1.0, 1.2), hexc('#1a1016'), hexc('#ffd080', 0.9) if i % 2 == 0 else None)
        def kid():
            draw_figure(c, 'naruto_kid', 960, 1060, 0.4, head_scale=0.95, t=t * 0.5, head_kw=dict(expr='sad', sad=1, blink=0, look=(0, 6)))
        lit(c, kid, [side_light('#ff9a50', 0.3, False)])
        if t > d * 0.5:  # whispers: eyes of villagers + red flicker
            glow_orb(c, 960, 640, 40, '#ff2020', 0.3 * math.sin(t * 6) ** 2)
    vignette(c, 0.75)

def compound(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 30 * t / d, 0, 0, 0, t):
        uchiha_compound(c, t, 30 * t / d, 'day')
        def kids():
            jump = abs(math.sin(t * 4)) * 30
            draw_figure(c, 'naruto_kid', 760, 1060 - jump, 0.42, head_scale=0.95, t=t, arm=0.6, head_kw=dict(expr='grin', blink=0, look=(5, 0)))
            draw_figure(c, 'sasuke_kid', 1160, 1060, 0.42, head_scale=0.95, t=t, facing=-1, head_kw=dict(expr='smirk', blink=0, look=(-5, 0)))
        lit(c, kids, [side_light('#ffd8a0', 0.3, True)])
        particles(c, t, 25, '#ffe8c0', 32, (0, 0, W, H), -20, (1, 2.5), 0.5, None)
    vignette(c, 0.6)

def poke(c, t, d):
    p = ease(seg(t, 0.8, 1.6))
    with Cam(c, 1.05 + 0.05 * t / d, 0, 0, 0, 0, t):
        uchiha_compound(c, t, 0, 'day')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ffd8a0', 0.12)))
        def figs():
            draw_figure(c, 'itachi_y', 960, 1120, 0.62, t=t, outfit='uchiha_adult', arm=0.7 * p, head_kw=dict(expr='smirk', blink=0, look=(0, 6)))
            tilt = 8 * seg(t, 1.5, 1.8) * (1 - seg(t, 2.6, 3.2))
            c.save(); c.translate(600, 1080); c.rotate(-tilt)
            draw_figure(c, 'naruto_kid', 0, 0, 0.42, head_scale=0.95, t=t, head_kw=dict(expr='shout' if t > 1.6 else 'grin', blink=1 if 1.6 < t < 2.0 else 0, look=(6, -6)))
            c.restore()
            draw_figure(c, 'sasuke_kid', 1330, 1080, 0.42, head_scale=0.95, t=t, facing=-1, head_kw=dict(expr='smirk', blink=0, look=(-6, -6)))
        lit(c, figs, [side_light('#ffd8a0', 0.25, True)])
        if 1.5 < t < 2.1:
            shockwave(c, 640, 640, 40 + 200 * seg(t, 1.5, 2.1), 1 - seg(t, 1.5, 2.1), '#ffffff', 6)
    vignette(c, 0.6)

def fireball(c, t, d):
    with Cam(c, 1.0 + 0.04 * t, 0, 0, 0, 3 * seg(t, 0.8, 1.2), t):
        sky(c, [hexc('#3a2a5a'), hexc('#d07050'), hexc('#ffcf80')])
        c.drawCircle(960, 760, 200, P(shader=rad(960, 760, 600, [hexc('#fff0c0'), hexc('#ffb070', 0.3), hexc('#ffb070', 0)], [0, 0.3, 1])))
        mountains(c, 760, hexc('#4a3040'), 41, 60, 160)
        c.drawRect(skia.Rect(-W, 790, 2 * W, 2 * H), P(shader=lin(0, 790, 0, H, [hexc('#e08a5a'), hexc('#5a3040')])))
        # dock
        c.drawRect(skia.Rect(-100, 900, 900, 940), P(hexc('#3a2418')))
        for x in range(0, 900, 120):
            c.drawRect(skia.Rect(x, 940, x + 20, 1100), P(hexc('#2a1810')))
        def kids():
            draw_figure(c, 'sasuke_kid', 260, 920, 0.3, head_scale=0.95, t=t, arm=1, head_kw=dict(expr='shout', blink=0))
            draw_figure(c, 'naruto_kid', 600, 920, 0.3, head_scale=0.95, t=t, arm=1, head_kw=dict(expr='shout', blink=0))
        lit(c, kids, [side_light('#ff9a50', 0.4, False)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.25), hexc('#000000', 0.25)]))
        g1 = ease_out(seg(t, 0.5, 1.6)); g2 = ease_out(seg(t, 1.6, 3.0))
        glow_orb(c, 400 + 300 * g1, 640, 80 * g1, '#ff8a30', g1 * (1 - seg(t, 2.5, 3.5)))
        if t > 1.6:
            for k in range(3):
                glow_orb(c, 760 + 700 * g2, 600 - k * 30, 160 * g2 + k * 40, '#ff7a10' if k else '#ffa020', 0.9)
            flame_aura(c, (760 + 700 * g2, 760), t, '#ff6a10', '#ffd070', 1.2 * g2, 18, 400, 400, seed=9, a=0.7)
    vignette(c, 0.6)

# ================================================================ COUP & MASSACRE
def coup(c, t, d):
    with Cam(c, 1.0 + 0.1 * ease(t / d), 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=lin(0, 0, 0, H, [hexc('#0a0608'), hexc('#1a0c0e')])))
        # shrine meeting: torch light, uchiha crest on wall
        uchiha_fan(c, 960, 190, 1.5)
        for x in (300, 1620):
            flame_aura(c, (x, 520), t, '#ff7a20', '#ffd070', 0.6, 10, 160, 80, seed=int(x), a=0.9)
            c.drawRect(skia.Rect(x - 10, 520, x + 10, 900), P(hexc('#2a1a10')))
        r = rng_for(4)
        for i in range(14):
            x = 120 + i * 130 + r.uniform(-20, 20)
            if 820 < x < 1100:
                continue
            person(c, x, 1100, 1.25, hexc('#0c080a'), hexc('#ff2020', 0.95))
        # projection of the fox in the middle
        a = ease(seg(t, 1.0, 3.5))
        c.saveLayer(None, P(alpha=0.6 * a))
        draw_kurama(c, 960, 640, 0.5, t, eye_glow=1, grin=1)
        c.restore()
        glow_orb(c, 960, 700, 200 * a, '#ff5010', 0.5)
    vignette(c, 0.9)

def massacre(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        uchiha_compound(c, t, 0, 'blood', fire=0.0)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#200004', 0.3)))
        def it():
            draw_figure(c, 'itachi_y', 960, 1060, 0.55, t=t, arm=0.0, sword=True, head_kw=dict(etype='mangekyo', glow=1.0, blink=0, expr='neutral'))
        lit(c, it, [side_light('#ff3020', 0.25, True)], shadow=lin(0, 0, 0, H, [hexc('#0a0004', 0.78), hexc('#0a0004', 0.78)]))
        crows(c, t, 18, 7, (0, 0, W, H * 0.6), 40)
        rain(c, t, 150, 5, col='#ffb0b0', alpha=0.15)
    vignette(c, 0.9)

def blade(c, t, d):
    raise_ = ease(seg(t, 0.2, 1.2))
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, -3, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(1300, 300, 1500, [hexc('#6a0a10'), hexc('#120206')])))
        moon(c, 1350, 260, 160, col='#ff4030', glow='#ff2010', ga=0.6)
        def figs():
            draw_figure(c, 'itachi_y', 1280, 1160, 0.85, t=t, facing=-1, arm=raise_, sword=True,
                        head_kw=dict(etype='mangekyo', glow=1.0, blink=0, expr='neutral', tears=0.3))
            draw_figure(c, 'naruto_kid', 560, 1100, 0.45, head_scale=0.95, t=t, head_kw=dict(expr='shout', blink=0, look=(8, -8)))
        lit(c, figs, [side_light('#ff2a1a', 0.3, False)], shadow=lin(0, 0, 0, H, [hexc('#0a0004', 0.72), hexc('#0a0004', 0.72)]))
    vignette(c, 0.9)

def awaken(c, t, d):
    with Cam(c, 1.3 - 0.2 * ease_out(t / d), 0, 0, 0, 2 + 4 * seg(t, 0.6, 1.0), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0c0204')))
        def draw():
            c.save(); c.translate(960, 560); c.scale(4.8, 4.8)
            draw_head(c, 'naruto_kid', t=t, expr='serious', etype='sharingan2' if t > 0.6 else 'normal', glow=seg(t, 0.6, 1.0), blink=0, angry=0.8, tears=0.5)
            c.restore()
        lit(c, draw, [under_light('#ff2010', 0.3)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.5), hexc('#000000', 0.0), hexc('#000000', 0.5)], [0, 0.5, 1]))
        if t > 0.6:
            speed_lines(c, 960, 560, t, '#ff3030', 60, 0.35 * (1 - seg(t, 0.6, 2.2)))
    flash(c, 0.8 * (1 - seg(t, 0.6, 0.85)) * (t > 0.6), '#ff1010')
    vignette(c, 0.8)

def burst(c, t, d):
    e = ease_out(seg(t, 0.1, 1.5))
    with Cam(c, 1.0, 0, 0, 0, 14 * (1 - seg(t, 0.1, 2.0)), t):
        uchiha_compound(c, t, 0, 'blood', fire=e)
        glow_orb(c, 760, 760, 200 + 900 * e, '#ff7a10', 0.9 * (1 - e * 0.4))
        shockwave(c, 760, 800, 100 + 1600 * e, 1 - e, '#ffd080', 40, 0.4)
        kurama_cloak_glow(c, 760, 1080, 1.0, t, 1.0)
        def kid():
            draw_figure(c, 'naruto_kid', 760, 1080, 0.5, head_scale=0.95, t=t, wind=1.5, head_kw=dict(expr='shout', etype='sharingan2', glow=1, blink=0, fox_marks=True, angry=1))
        lit(c, kid, [under_light('#ff8a10', 0.5)])
        def it():
            c.save(); c.translate(1500 + 120 * e, 1080); c.rotate(6 * e)
            draw_figure(c, 'itachi_y', 0, 0, 0.6, t=t, facing=-1, sword=True, arm=0.5, head_kw=dict(etype='mangekyo', blink=0))
            c.restore()
        lit(c, it, [side_light('#ff8a10', 0.5, False)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.3), hexc('#000000', 0.3)]))
        rocks(c, 760, 1000, seg(t, 0.1, 2.5), 30, 5)
    flash(c, 0.9 * (1 - seg(t, 0.1, 0.4)), '#ffd8a0')
    vignette(c, 0.8)

def spare(c, t, d):
    with Cam(c, 1.0 + 0.08 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 300, 1300, [hexc('#4a0810'), hexc('#0c0204')])))
        def draw():
            draw_bust(c, 'itachi_y', 760, 560, 1.55, t=t, etype='mangekyo', glow=0.6, blink=0, look=(5, 6), tears=ease(seg(t, 0.8, 3.0)), sad=0.6)
        lit(c, draw, [side_light('#ff6040', 0.3, True)], shadow=lin(0, 0, W, 0, [hexc('#000000', 0.5), hexc('#000000', 0.0)]))
        # lowered blade glint
        bl = ease(seg(t, 0.2, 1.2))
        c.save(); c.translate(1450, 1100); c.rotate(-70 + 50 * bl)
        c.drawRect(skia.Rect(-8, -700, 8, 0), P(shader=lin(-8, 0, 8, 0, [hexc('#8a909c'), hexc('#ffffff'), hexc('#8a909c')])))
        c.restore()
    vignette(c, 0.85)

def spare2(c, t, d):
    with Cam(c, 1.2 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#08030a')))
        def draw():
            draw_bust(c, 'naruto_kid', 960, 560, 1.6, t=t, etype='sharingan2', glow=0.5, blink=0, look=(-6, -4), tears=0.9, sad=0.6, expr='sad')
        lit(c, draw, [side_light('#ff4040', 0.25, True)], shadow=dark_top(0.5))
        crows(c, t, 8, 12, (0, 0, W, H), 50)
    vignette(c, 0.85)

# ================================================================ RIVALS
def rival(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0a10')))
        # split: left Sasuke (cold blue), right Naruto (warm)
        left = poly([(-100, -100), (1010, -100), (910, 1200), (-100, 1200)])
        c.save(); c.clipPath(left, doAntiAlias=True)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(480, 540, 900, [hexc('#3a4a8a'), hexc('#0a0c1a')])))
        chidori(c, 760, 900, 120, t)
        draw_bust(c, 'sasuke', 480, 580, 1.35, t=t, expr='serious', etype='sharingan', glow=0.8, angry=1, blink=0, look=(6, 0))
        c.restore()
        c.save(); c.clipPath(left, skia.ClipOp.kDifference, True)
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(1440, 540, 900, [hexc('#8a4a1a'), hexc('#1a0a04')])))
        rasengan(c, 1180, 900, 100, t)
        draw_bust(c, NU, 1440, 580, 1.35, t=t, expr='serious', etype='sharingan', glow=0.8, blink=0, look=(-6, 0))
        c.restore()
        c.drawLine(1010, -100, 910, 1200, P(hexc('#ffffff'), stroke=10))
    vignette(c, 0.7)

def valley(c, t, d):
    k = ease_in(seg(t, 0.3, 2.0))
    with Cam(c, 1.0 + 0.08 * k, 0, 0, 0, 4 + 14 * k * (t < 2.6), t):
        valley_of_end(c, t, 0)
        def figs():
            c.save(); c.translate(300 + 520 * k, 900 - math.sin(k * math.pi) * 160); c.rotate(10)
            draw_figure(c, NU, 0, 0, 0.42, t=t, arm=1, wind=1, head_kw=dict(etype='sharingan', glow=1, blink=0, expr='shout', angry=1))
            c.restore()
            c.save(); c.translate(1620 - 520 * k, 900 - math.sin(k * math.pi) * 160); c.rotate(-10)
            draw_figure(c, 'sasuke', 0, 0, 0.42, t=t, facing=-1, arm=1, wind=1, head_kw=dict(etype='sharingan', glow=1, blink=0, expr='shout', angry=1))
            c.restore()
        lit(c, figs, [side_light('#c0d0ff', 0.2, True)])
        rasengan(c, 300 + 520 * k + 150, 900 - math.sin(k * math.pi) * 160 - 270, 70, t)
        chidori(c, 1620 - 520 * k - 150, 900 - math.sin(k * math.pi) * 160 - 270, 80, t)
        if t > 2.0:
            e = seg(t, 2.0, 3.4)
            glow_orb(c, 960, 640, 300 + 700 * e, '#d0e0ff', (1 - e) ** 2)
            shockwave(c, 960, 640, 100 + 1800 * e, 1 - e, '#ffffff', 40)
    flash(c, 0.95 * (1 - seg(t, 2.0, 2.4)) * (t > 2.0))
    vignette(c, 0.75)

def itachi_d(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        sky(c, [hexc('#2a3040'), hexc('#5a5a68'), hexc('#8a7a7a')])
        rain(c, t, 400, 6, alpha=0.3)
        c.drawRect(skia.Rect(-W, 900, 2 * W, 2 * H), P(hexc('#2a2a30')))
        def draw():
            draw_bust(c, 'itachi', 960, 600, 1.4, t=t, expr='smirk', blink=0 if t < 1.6 else 1, look=(0, 4), tears=0.6, tear_col='#b00010', collar_up=False)
        lit(c, draw, [side_light('#c0c8ff', 0.2, True)], shadow=dark_top(0.4))
        # two fingers poke from bottom right
        c.save(); c.translate(1400, 1100); c.rotate(-30)
        for k in range(2):
            c.drawRoundRect(skia.Rect(-30 + k * 50, -260, 10 + k * 50, 0), 20, 20, P(SKIN['pale'][0]))
            c.drawRoundRect(skia.Rect(-30 + k * 50, -260, 10 + k * 50, 0), 20, 20, P(OUT, stroke=5))
        c.restore()
        crows(c, t, 10, 22, (0, 0, W, H * 0.5), 40)
    vignette(c, 0.85)

def mangekyo(c, t, d):
    with Cam(c, 1.4 - 0.3 * ease_out(t / d), 0, 0, 0, 3, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#100204')))
        c.save(); c.translate(960, 540); c.rotate(t * 30)
        for k in range(12):
            p = skia.Path(); p.addArc(skia.Rect(-100 - k * 90, -100 - k * 90, 100 + k * 90, 100 + k * 90), k * 40, 200)
            c.drawPath(p, P(hexc('#ff2020', 0.15), stroke=18))
        c.restore()
        def draw():
            c.save(); c.translate(960, 600); c.scale(4.6, 4.6)
            draw_head(c, NU, t=t, expr='serious', etype='mangekyo_n' if t > 1.0 else 'sharingan', glow=1.0, blink=0, angry=0.7, tears=0.7 if t > 1.0 else 0.3,
                      tear_col='#b00010' if t > 1.0 else '#bfe6ff')
            c.restore()
        lit(c, draw, [side_light('#ff3030', 0.25, False)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.55), hexc('#000000', 0.0), hexc('#000000', 0.55)], [0, 0.5, 1]))
    flash(c, 0.85 * (1 - seg(t, 1.0, 1.35)) * (t > 1.0), '#ff2020')
    vignette(c, 0.8)

def truth(c, t, d):
    lunge = ease_out(seg(t, 2.2, 2.8))
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 8 * seg(t, 2.6, 2.8) * (1 - seg(t, 2.8, 3.6)), t):
        sky(c, [hexc('#0e0a18'), hexc('#2a1838'), hexc('#4a2a40')])
        clouds(c, t, (80, 60, 100), 0.5, 40)
        c.drawRect(skia.Rect(-W, 880, 2 * W, 2 * H), P(hexc('#1a1420')))
        def figs():
            draw_figure(c, 'sasuke', 600 + 380 * lunge, 1060, 0.62, t=t, arm=1, sword=True, wind=0.8,
                        head_kw=dict(etype='mangekyo', glow=1, blink=0, angry=1, expr='shout' if t > 2.0 else 'serious'))
            draw_figure(c, NU, 1420, 1060, 0.62, t=t, facing=-1, wind=0.6, head_kw=dict(etype='mangekyo_n', glow=0.6, blink=0, sad=0.8, expr='sad'))
        lit(c, figs, [side_light('#a080ff', 0.3, True)])
        chidori(c, 600 + 380 * lunge + 0.62 * 440, 1060 - 0.62 * 650, 90, t, black=True)
    vignette(c, 0.85)

def memories(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ffffff')))
        # genjutsu world: monochrome red memory panels drifting
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(960, 540, 1200, [hexc('#ffe8e0'), hexc('#c04040')])))
        mem = [('itachi_y', 'smirk', 360), ('sasuke_kid', 'grin', 960), ('naruto_kid', 'grin', 1560)]
        for k, (nm, ex_, x) in enumerate(mem):
            fn_ = lambda nm=nm, ex_=ex_: draw_bust(c, nm, 0, 0, 1.0, t=t, expr=ex_, blink=0)
            c.save(); c.translate(x, 300 + 20 * math.sin(t + k)); c.scale(0.55, 0.55); c.rotate(-4 + k * 4)
            c.drawRect(skia.Rect(-440, -340, 440, 360), P(hexc('#3a0a10')))
            c.save(); c.clipRect(skia.Rect(-420, -320, 420, 340))
            c.saveLayer(None, None); fn_(); c.drawRect(skia.Rect(-500, -500, 500, 900), P(hexc('#ff6040', 0.35), blend='srcatop')); c.restore()
            c.restore(); c.restore()
        def draw():
            draw_figure(c, 'sasuke', 960, 1180, 0.5, t=t, pose='stand', head_kw=dict(expr='sad', sad=1, blink=0, tears=ease(seg(t, 1.5, 3.5)), look=(0, 8)))
        lit(c, draw, [], shadow=lin(0, 0, 0, H, [hexc('#2a0008', 0.3), hexc('#2a0008', 0.3)]))
        crows(c, t, 12, 41, (0, 0, W, H), 40)
    vignette(c, 0.7, '#3a0008')

# ================================================================ WAR
def war(c, t, d):
    with Cam(c, 1.05, -60 * t / d, 0, 0, 2, t):
        battlefield(c, t, -100 * t / d, 'war')
        army(c, t, 760, 160, 0.9, '#e8e8e4', 6, 30 * t / d, 1.0, (300, 2100), white=True)
        army(c, t, 900, 70, 1.6, '#0a0606', 7, -60 * t / d, 1.0, (-200, 700))
        e = seg(t, 2.0, 4.5)
        if e > 0:
            glow_orb(c, 960, 500, 100 + 500 * e, '#ff7a10', 0.6)
        particles(c, t, 70, '#ffa040', 11, (0, 0, W, H), 90)
    vignette(c, 0.75)

def susanoo_shot(c, t, d):
    b = ease(seg(t, 0.0, 2.2))
    with Cam(c, 1.2 - 0.25 * ease(t / d), 0, 80 - 80 * ease(t / d), 0, 3 + 4 * b, t):
        battlefield(c, t, 0, 'dark', 760)
        susanoo(c, 960, 1180, 1.15, t, fox=True, build=b, sword=ease(seg(t, 1.8, 3.0)))
        def draw():
            draw_figure(c, NU, 960, 1080, 0.32, t=t, wind=1, head_kw=dict(etype='mangekyo_n', glow=1, blink=0, angry=0.6))
        lit(c, draw, [under_light('#ff8a10', 0.5)])
        kurama_cloak_glow(c, 960, 1080, 0.5, t, 0.8)
        particles(c, t, 90, '#ffb040', 13, (0, 0, W, H), 160, (2, 5))
    vignette(c, 0.75)

def sweep(c, t, d):
    e = ease_in(seg(t, 0.2, 1.2))
    with Cam(c, 1.0, 0, 0, 0, 14 * seg(t, 0.9, 1.2) * (1 - seg(t, 1.2, 2.6)), t):
        battlefield(c, t, 0, 'war')
        susanoo(c, 300, 1300, 0.9, t, fox=True, sword=0.0)
        # flaming blade arc sweeping across
        ang = -120 + 170 * e
        c.save(); c.translate(300, 500)
        p = skia.Path(); p.addArc(skia.Rect(-1500, -1500, 1500, 1500), -120, 170 * e)
        c.drawPath(p, P(hexc('#ff7a10', 0.5), stroke=160, blur=50, blend='add'))
        c.drawPath(p, P(hexc('#ffe0a0', 0.9), stroke=30, blend='add'))
        c.restore()
        r = rng_for(61)
        for i in range(140):
            x0 = r.uniform(600, 2000); y0 = r.uniform(780, 1000)
            hit = seg(t, 0.5 + (x0 - 600) / 2000, 1.6 + (x0 - 600) / 2000)
            x = x0 + 900 * ease_out(hit); y = y0 - 600 * math.sin(hit * math.pi) * r.random()
            if hit < 1:
                c.save(); c.translate(x, y); c.rotate(hit * r.uniform(-400, 400))
                person(c, 0, 0, 0.3, hexc('#e6e6e0'))
                c.restore()
        dust_burst(c, 1300, 950, seg(t, 0.9, 3.0), 1.6, (140, 100, 80))
    flash(c, 0.7 * (1 - seg(t, 1.0, 1.3)) * (t > 1.0), '#ffe0b0')
    vignette(c, 0.75)

# ================================================================ MADARA
def madara(c, t, d):
    with Cam(c, 1.08 - 0.06 * ease(t / d), 0, 40 - 40 * ease(t / d), 0, 2, t):
        battlefield(c, t, 0, 'dark')
        smoke_column(c, t, 960, 1100, 500, 300, (40, 30, 34), 0.7, 3)
        def draw():
            draw_bust(c, 'madara', 960, 560 + 60 * (1 - ease_out(t / d)), 1.5, t=t, expr='smirk' if t > 1.6 else 'neutral', glow=1.0, wind=0.9, blink=0)
        lit(c, draw, [under_light('#ff4020', 0.3), side_light('#8a70ff', 0.25, False)], shadow=dark_top(0.35))
        particles(c, t, 60, '#ff5020', 13, (0, 0, W, H), 80)
    vignette(c, 0.85)

def madara2(c, t, d):
    with Cam(c, 1.0 + 0.1 * t / d, 0, 0, 0, 0, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#06040a')))
        # Madara's rinnegan eye close-up on left, fox silhouette reflected
        def draw():
            c.save(); c.translate(1300, 560); c.scale(5.0, 5.0)
            draw_head(c, 'madara', t=t, expr='smirk', glow=1.0, blink=0)
            c.restore()
        lit(c, draw, [side_light('#8a70ff', 0.3, False)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.5), hexc('#000000', 0.0), hexc('#000000', 0.5)], [0, 0.5, 1]))
        c.saveLayer(None, P(alpha=0.35))
        draw_kurama(c, 400, 560, 0.5, t, eye_glow=1, grin=0.5)
        c.restore()
    vignette(c, 0.85)

def clash(c, t, d):
    e = ease_in(seg(t, 0.2, 1.4))
    with Cam(c, 1.0 + 0.04 * t / d, 0, 0, 0, 4 + 14 * seg(t, 1.3, 1.5) * (1 - seg(t, 1.5, 3.5)), t):
        battlefield(c, t, 0, 'dark', 820)
        susanoo(c, 380 + 300 * e, 1300, 0.95, t, fox=True)
        susanoo(c, 1540 - 300 * e, 1300, 0.95, t, col='#3a5aff', edge='#c0d8ff', wings=True)
        if t > 1.4:
            k = seg(t, 1.4, 3.5)
            glow_orb(c, 960, 560, 200 + 700 * k, '#ffffff', 1 - k * 0.6)
            shockwave(c, 960, 560, 100 + 2000 * k, 1 - k, '#ffffff', 50)
            # sky split
            c.drawPath(poly([(960 - 30, -100), (960 + 30, -100), (960 + 6, 560), (960 - 6, 560)]), P(hexc('#ffffff', 0.9 * (1 - k * 0.5)), blur=8, blend='add'))
            lightning(c, 960, -100, 960, 560, 91 + int(t * 10), col='#ffd0ff', width=8, branches=5)
    flash(c, 0.95 * (1 - seg(t, 1.4, 1.8)) * (t > 1.4))
    vignette(c, 0.75)

def losing(c, t, d):
    with Cam(c, 1.05 + 0.08 * t / d, 0, 0, 2, 3, t):
        battlefield(c, t, 0, 'dark')
        susanoo(c, 960, 1300, 1.0, t, fox=True, build=1 - 0.7 * seg(t, 0.5, 4.0), a=0.6 + 0.3 * math.sin(t * 20) ** 2)
        def draw():
            draw_bust(c, NU, 960, 600, 1.45, t=t, expr='shout', etype='mangekyo_n', glow=0.6, blink=0, angry=1,
                      tears=ease(seg(t, 0.3, 2.0)), tear_col='#b00010', fox_marks=True, wind=0.8)
        lit(c, draw, [under_light('#ff4010', 0.25)], shadow=dark_top(0.4))
        particles(c, t, 50, '#ffa040', 66, (0, 0, W, H), -120, (2, 4), 0.6)
    vignette(c, 0.9)

# ================================================================ TWIST
def twist(c, t, d):
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 0, t):
        uchiha_compound(c, t, 0, 'blood')
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#ffffff', 0.25), blend='overlay'))
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#400008', 0.35)))
        def figs():
            draw_figure(c, 'itachi_y', 1100, 1100, 0.7, t=t, facing=-1, arm=0.8, head_kw=dict(etype='mangekyo', blink=0, glow=1, sad=0.5))
            draw_figure(c, 'naruto_kid', 620, 1080, 0.45, head_scale=0.95, t=t, head_kw=dict(blink=1 if t > 1.2 else 0, expr='sad'))
        lit(c, figs, [side_light('#ff3030', 0.3, True)], shadow=lin(0, 0, 0, H, [hexc('#0a0004', 0.65), hexc('#0a0004', 0.65)]))
        # glowing light passing into the boy's eye
        k = seg(t, 1.0, 2.0)
        glow_orb(c, 640, 695, 20 + 50 * k, '#ff2020', k)
        crows(c, t, 6, 3, (0, 0, W, H * 0.5), 40)
    vignette(c, 0.85, '#200004')

def crow_shot(c, t, d):
    k = ease_out(seg(t, 0.4, 1.8))
    with Cam(c, 1.15 - 0.1 * t / d, 0, 0, 0, 3 * seg(t, 0.4, 0.8), t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(shader=rad(700, 540, 1200, [hexc('#4a0a10'), hexc('#08020a')])))
        def draw():
            c.save(); c.translate(700, 600); c.scale(4.2, 4.2)
            draw_head(c, NU, t=t, expr='serious', etype='sharingan', glow=1, blink=0, angry=0.6, tears=0.8, tear_col='#b00010')
            c.restore()
        lit(c, draw, [], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.5), hexc('#000000', 0.0), hexc('#000000', 0.5)], [0, 0.5, 1]))
        ex, ey = 700 + 48 * 4.2, 600
        big_crow(c, ex + 700 * k, ey - 250 * k, 0.4 + 0.8 * k, t)
        for i in range(12):
            a_ = i * 0.52 + t
            c.drawCircle(ex + 400 * k + math.cos(a_) * 300 * k, ey - 100 * k + math.sin(a_) * 200 * k, 8, P(hexc('#0a0a0a', k)))
    flash(c, 0.6 * (1 - seg(t, 0.4, 0.7)) * (t > 0.4), '#ff2020')
    vignette(c, 0.8)

def koto(c, t, d):
    e = ease_out(seg(t, 0.2, 2.5))
    with Cam(c, 1.0 + 0.05 * t / d, 0, 0, 0, 2, t):
        c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#08020a')))
        # Kotoamatsukami: enormous red tomoe vortex washing over Madara
        c.save(); c.translate(960, 540); c.rotate(t * 90)
        for k in range(3):
            c.save(); c.rotate(k * 120)
            tom = smooth([(0, -300 * e), (260 * e, -120 * e), (120 * e, 40 * e), (0, -60 * e)], True, 0.5)
            c.drawPath(tom, P(hexc('#ff1010', 0.75), blur=6))
            c.restore()
        c.drawCircle(0, 0, 420 * e, P(hexc('#ff2020', 0.6), stroke=14, blur=6))
        c.drawCircle(0, 0, 900 * e, P(hexc('#ff2020', 0.3), stroke=30, blur=20))
        c.restore()
        def m():
            draw_figure(c, 'madara', 960, 1120, 0.6, t=t, head_kw=dict(blink=0, glow=1, expr='shout' if t > 1.5 else 'serious'))
        lit(c, m, [side_light('#ff2020', 0.35, True), side_light('#ff2020', 0.35, False)])
        shockwave(c, 960, 540, 100 + 1500 * seg(t, 0.2, 2.0), 1 - seg(t, 0.2, 2.0), '#ff4040', 30)
    vignette(c, 0.8, '#200004')

def peace(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        battlefield(c, t, 0, 'dawn')
        light_rays(c, 960, 640, t, '#fff0c8', 16, 0.15, 1800, 3.0, 90)
        def m():
            draw_bust(c, 'madara', 960, 600, 1.4, t=t, expr='neutral', etype='normal' if t > 1.5 else 'rinnegan', blink=None if t > 1.5 else 0,
                      look=(0, -4), wind=0.5)
        lit(c, m, [side_light('#ffd8a0', 0.35, False)])
        particles(c, t, 50, '#fff0c8', 71, (0, 0, W, H), 30, (1, 3), 0.6)
    vignette(c, 0.7)

# ================================================================ ENDING
def ending(c, t, d):
    with Cam(c, 1.0 + 0.06 * t / d, 0, 0, 0, 0, t):
        konoha(c, t, 0, 'day', faces=True)
        # new face on the Hokage rock (5th slot, carved), with tomoe glint
        c.save(); c.translate(960 + 760, 480)
        face = smooth([(-95, -110), (95, -110), (100, 20), (60, 110), (0, 135), (-60, 110), (-100, 20)], True, 0.35)
        c.drawPath(face, P(hexc('#d8bc9c')))
        for k in range(7):
            a_ = math.radians(200 + k * 22)
            c.drawPath(poly([(math.cos(a_) * 80, -40 + math.sin(a_) * 80), (math.cos(a_) * 170, -40 + math.sin(a_) * 150), (math.cos(a_ + 0.25) * 80, -40 + math.sin(a_ + 0.25) * 80)]), P(hexc('#b89c7c')))
        for sd in (-1, 1):
            c.drawLine(sd * 50 - 22, -10, sd * 50 + 22, -14, P(hexc('#8a6e58'), stroke=10))
            for kk in range(3):
                c.drawLine(sd * 60, 40 + kk * 14, sd * 90, 42 + kk * 14, P(hexc('#8a6e58'), stroke=5))
        c.restore()
        confetti = rng_for(3)
        for i in range(60):
            x = confetti.uniform(0, W); y = (confetti.uniform(0, H) + t * 120) % H
            c.drawRect(skia.Rect(x, y, x + 10, y + 16), P(hexc(['#ff6040', '#ffffff', '#ffd040'][i % 3], 0.8)))
    vignette(c, 0.55)

def hat(c, t, d):
    with Cam(c, 1.05 - 0.05 * ease(t / d), 0, 0, 0, 0, t):
        sky(c, [hexc('#3a7ad0'), hexc('#7ab4ee'), hexc('#cfe6ff')])
        clouds(c, t, (255, 255, 255), 0.4, 15)
        def draw():
            draw_bust(c, NU, 960, 600, 1.45, t=t, expr='grin', blink=None, look=(0, -2), wind=0.4)
            drop = ease_out(seg(t, 0.0, 0.9))
            hokage_hat(c, 960, 600 - 1.45 * 160 - 300 * (1 - drop), 1.45)
        lit(c, draw, [side_light('#fff0c8', 0.25, True)])
        particles(c, t, 30, '#ffffff', 81, (0, 0, W, H), -30, (1, 2.5), 0.6, None)
    vignette(c, 0.5)

def brothers(c, t, d):
    with Cam(c, 1.06 - 0.06 * ease(t / d), 0, 0, 0, 0, t):
        konoha(c, t, 0, 'dusk', faces=True)
        c.drawPath(smooth([(-100, 1100), (-100, 900), (500, 860), (960, 850), (1500, 860), (2020, 900), (2020, 1100)], True, 0.3), P(hexc('#2a1c1c')))
        def figs():
            draw_figure(c, NU, 830, 900, 0.5, t=t, back=True, wind=0.5)
            hokage_hat(c, 830, 900 - 0.5 * 990, 0.5)
            draw_figure(c, 'sasuke', 1090, 905, 0.5, t=t, back=True, wind=0.5)
        lit(c, figs, [], shadow=lin(0, 0, 0, H, [hexc('#0a0608', 0.5), hexc('#0a0608', 0.5)]))
        particles(c, t, 40, '#ffe0b0', 91, (0, 0, W, H), 20, (1, 2.5), 0.5)
    vignette(c, 0.7)

def outro(c, t, d):
    p = t / d
    with Cam(c, 1.0 + 0.08 * ease(p), 0, 0, 0, 0, t):
        sky(c, [hexc('#0a0206'), hexc('#2a0810'), hexc('#5a1218')])
        susanoo(c, 960, 1300, 1.0, t, fox=True, a=0.6)
        def draw():
            draw_bust(c, NU, 960, 600, 1.35, t=t, expr='smirk', etype='mangekyo_n' if t > 2 else 'sharingan', glow=1, blink=0, wind=0.6)
        lit(c, draw, [under_light('#ff7a10', 0.3)], shadow=dark_top(0.4))
        k = ease(seg(t, 4.5, 6.5))
        if k > 0:
            c.saveLayer(None, P(alpha=k))
            uchiha_fan(c, 1680, 300, 1.4)
            c.restore()
        particles(c, t, 50, '#ffb040', 95, (0, 0, W, H), 60, (2, 4))
    vignette(c, 0.75)
    flash(c, ease(seg(t, d - 1.0, d)), '#000000')

SHOTS = {
    'hook': (hook, 'cut'), 'hook2': (hook2, 'flash'), 'night': (night, 'fade'), 'seal': (seal, 'fade'), 'baby': (baby_shot, 'flash'),
    'child': (child, 'fade'), 'compound': (compound, 'fade'), 'poke': (poke, 'cut'), 'fireball': (fireball, 'fade'),
    'coup': (coup, 'fade'), 'massacre': (massacre, 'fade'), 'blade': (blade, 'cut'), 'awaken': (awaken, 'cut'), 'burst': (burst, 'flash'),
    'spare': (spare, 'fade'), 'spare2': (spare2, 'cut'), 'rival': (rival, 'flash'), 'valley': (valley, 'cut'), 'itachi_d': (itachi_d, 'fade'),
    'mangekyo': (mangekyo, 'cut'), 'truth': (truth, 'fade'), 'memories': (memories, 'flash'), 'war': (war, 'fade'),
    'susanoo': (susanoo_shot, 'flash'), 'sweep': (sweep, 'cut'), 'madara': (madara, 'fade'), 'madara2': (madara2, 'cut'),
    'clash': (clash, 'cut'), 'losing': (losing, 'cut'), 'twist': (twist, 'flash'), 'crow': (crow_shot, 'cut'), 'koto': (koto, 'flash'),
    'peace': (peace, 'fade'), 'ending': (ending, 'fade'), 'hat': (hat, 'cut'), 'brothers': (brothers, 'fade'), 'outro': (outro, 'fade'),
}


# ---------------------------------------------------------------- 9:16 framing (world-x center per shot)
def focus(shot, t, d):
    from vertical import pan
    F = {'hook': 960, 'hook2': 960, 'seal': 1000, 'baby': 900, 'child': 960, 'coup': 960, 'massacre': 960, 'awaken': 960,
         'burst': 800, 'spare': 800, 'spare2': 960, 'valley': 960, 'itachi_d': 960, 'mangekyo': 960, 'memories': 960,
         'susanoo': 960, 'madara': 960, 'madara2': 1100, 'clash': 960, 'losing': 960, 'twist': 800, 'koto': 960, 'peace': 960,
         'hat': 960, 'brothers': 960, 'outro': 960}
    if shot in F:
        return F[shot]
    if shot == 'night':
        return pan(380, 950, t, d, 0.3, 2.5)
    if shot == 'compound':
        return pan(760, 1160, t, d, 0.5, d - 0.5)
    if shot == 'poke':
        return 780 if t < 2.6 else pan(780, 1150, t, d, 2.6, d)
    if shot == 'fireball':
        return pan(430, 1300, t, d, 1.2, 3.0)
    if shot == 'blade':
        return pan(1280, 600, t, d, 0.6, 1.8)
    if shot == 'rival':
        return 480 if t < d * 0.5 else 1440
    if shot == 'truth':
        return pan(650, 1250, t, d, 2.0, 2.9)
    if shot == 'war':
        return pan(600, 1300, t, d)
    if shot == 'sweep':
        return pan(400, 1300, t, d, 0.2, 2.0)
    if shot == 'crow':
        return pan(900, 1180, t, d, 0.4, 1.8)
    if shot == 'ending':
        return pan(960, 1650, t, d, 0.3, d - 0.3)
    return 960
