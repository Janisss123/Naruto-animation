import sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(here, '..', 'src'), os.path.join(here, '..', 'uchiha'), os.path.join(here, '..', 'reborn'), here]
from gfx import *; from fx import *; from chars import *
from shots import lit, side_light, under_light, dark_top
from shots_m import tsukuyomi_moon
from PIL import Image
VW, VH = 1080, 1920
s = skia.Surface(VW, VH); c = s.getCanvas(); t = 1.3
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, VH, [hexc('#160010'), hexc('#4a0612'), hexc('#7a1a08'), hexc('#140404')], [0, 0.35, 0.7, 1])))
tsukuyomi_moon(c, 540, 300, 220, t)
def m():
    draw_bust(c, 'madara', 540, 620, 1.25, t=t, expr='smirk', glow=1, blink=0, wind=0.8)
lit(c, m, [side_light('#9a80ff', 0.35, True, 0, VW)], shadow=dark_top(0.3, 0, VH * 0.3))
flame_aura(c, (540, 1700), t, '#ff8a10', '#ffe070', 1.8, 26, 900, 800, seed=3, a=0.95)
def n():
    draw_bust(c, 'naruto_c', 540, 1150, 1.05, t=t, expr='serious', etype='sage_fox', glow=1, angry=0.7, fox_marks=True, blink=0, wind=0.8)
lit(c, n, [under_light('#ff8a20', 0.45, VH, VH * 0.5)])
particles(c, t, 80, '#ffb040', 5, (0, 0, VW, VH), 80, (2, 5))
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(VW / 2, VH / 2, VH * 0.62, [hexc('#000000', 0), hexc('#000000', 0), hexc('#000000', 0.6)], [0, 0.55, 1])))
c.drawRect(skia.Rect(0, 1420, VW, VH), P(shader=lin(0, 1420, 0, VH, [hexc('#000000', 0), hexc('#000000', 0.8)])))
c.save(); c.translate(VW / 2, 1600); c.rotate(-3)
text_center(c, 'MADARA', 0, 0, font('bangers', 190), lin(0, -160, 0, 0, [hexc('#e8e0ff'), hexc('#9a80ff')]), hexc('#000000'), 24, hexc('#6a40ff', 0.9), 32, spacing=4)
text_center(c, "NARUTO'S SENSEI?!", 0, 175, font('bangers', 135), lin(0, 40, 0, 175, [hexc('#ffb02a'), hexc('#ff5a10'), hexc('#d01818')], [0, 0.5, 1]), hexc('#000000'), 22, hexc('#ff2010', 1.0), 36, spacing=3)
c.restore()
s.makeImageSnapshot().save('build_m/vthumb.png')
Image.open('build_m/vthumb.png').convert('RGB').save('out_m/thumbnail_vertical_1080x1920.png', optimize=True)
