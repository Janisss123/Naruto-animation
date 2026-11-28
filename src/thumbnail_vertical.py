import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gfx import *
from fx import *
from chars import *
from shots import lit, side_light, under_light, dark_top
from PIL import Image
VW, VH = 1080, 1920
s = skia.Surface(VW, VH); c = s.getCanvas()
t = 1.3
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, VH, [hexc('#12040a'), hexc('#4a0a14'), hexc('#b01a1a'), hexc('#3a0608')], [0, 0.35, 0.7, 1])))
clouds(c, t, (120, 30, 40), 0.6, 30, -100, 900, 5, 1.2)
draw_kurama(c, 540, 260, 0.62, t, eye_glow=1.0, grin=0.0, only_eyes=True)
lightning(c, 900, -50, 760, 700, 11, col='#ffb0a0', width=6)
def bg():
    draw_bust(c, 'pain', 860, 760, 0.9, t=t, expr='serious', glow=1.0, blink=0, look=(-6, 0))
lit(c, bg, [side_light('#ff3020', 0.35, True, 0, VW)], shadow=lin(0, 0, 0, VH, [hexc('#000000', 0.35), hexc('#000000', 0.6)]))
flame_aura(c, (480, 1500), t, '#ff5a10', '#ffd060', 1.9, 26, 1000, 850, seed=3, a=0.85)
def fg():
    draw_bust(c, 'naruto', 480, 820, 1.55, outfit='akatsuki_open', t=t, expr='smirk', etype='fox', glow=1.0, angry=0.8,
              fox_marks=True, band_scratch=0.0, blink=0, wind=0.8)
lit(c, fg, [side_light('#ff3a10', 0.3, False, 0, VW), under_light('#ff5010', 0.35, VH, VH * 0.4)], shadow=dark_top(0.35, 0, VH * 0.3))
particles(c, t, 70, '#ffb040', 5, (0, 0, VW, VH), 80, (2, 5))
rain(c, t, 300, 14, alpha=0.25, area=(-200, -100, VW + 200, VH + 100))
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(VW / 2, VH / 2, VH * 0.62, [hexc('#000000', 0), hexc('#000000', 0), hexc('#000000', 0.7)], [0, 0.55, 1])))
c.drawRect(skia.Rect(0, 1350, VW, VH), P(shader=lin(0, 1350, 0, VH, [hexc('#000000', 0), hexc('#000000', 0.75)])))
c.save(); c.translate(VW / 2, 1520); c.rotate(-3)
text_center(c, 'WHAT IF NARUTO', 0, 0, font('bangers', 128), lin(0, -110, 0, 0, [hexc('#ffffff'), hexc('#ffe8a0')]), hexc('#000000'), 20, hexc('#ff2010', 0.9), 28, spacing=3)
text_center(c, 'JOINED THE', 0, 140, font('bangers', 128), lin(0, 30, 0, 140, [hexc('#ffffff'), hexc('#ffe8a0')]), hexc('#000000'), 20, hexc('#ff2010', 0.9), 28, spacing=3)
text_center(c, 'AKATSUKI?!', 0, 330, font('bangers', 210), lin(0, 160, 0, 330, [hexc('#ffb020'), hexc('#ff4010'), hexc('#c01010')], [0, 0.5, 1]), hexc('#000000'), 26, hexc('#ff2010', 1.0), 40, spacing=4)
c.restore()
draw_red_cloud(c, 960, 110, 70)
s.makeImageSnapshot().save(ROOT + '/build/vthumb.png')
Image.open(ROOT + '/build/vthumb.png').convert('RGB').save(ROOT + '/video/Title_Banner_vertical_1080x1920.png', optimize=True)
Image.open(ROOT + '/build/vthumb.png').convert('RGB').save(ROOT + '/out/thumbnail_vertical_1080x1920.png', optimize=True)
