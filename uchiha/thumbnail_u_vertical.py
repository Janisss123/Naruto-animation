import sys, os
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'), os.path.dirname(os.path.abspath(__file__))]
from gfx import *; from fx import *; from chars import *; from fx_u import *
from shots import lit, side_light, under_light, dark_top
from PIL import Image
VW, VH = 1080, 1920
s = skia.Surface(VW, VH); c = s.getCanvas(); t = 1.4
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, VH, [hexc('#0c0206'), hexc('#3a0610'), hexc('#8a1a10'), hexc('#2a0406')], [0, 0.35, 0.7, 1])))
clouds(c, t, (130, 40, 30), 0.5, 30, -100, 900, 5, 1.2)
susanoo(c, 540, 1500, 1.2, t, fox=True, sword=0.0, a=0.75)
flame_aura(c, (540, 1450), t, '#ff7a10', '#ffe070', 2.0, 28, 1150, 900, seed=3, a=0.95)
def fg():
    draw_bust(c, 'naruto_u', 540, 720, 1.75, t=t, expr='smirk', etype='mangekyo_n', glow=1.0, angry=0.8, fox_marks=True, blink=0, wind=0.8,
              tears=0.5, tear_col='#b00010')
lit(c, fg, [side_light('#ff5a10', 0.3, False, 0, VW), under_light('#ff7010', 0.4, VH, VH * 0.4)], shadow=dark_top(0.35, 0, VH * 0.25))
uchiha_fan(c, 920, 170, 1.4)
particles(c, t, 80, '#ffb040', 5, (0, 0, VW, VH), 80, (2, 5))
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(VW / 2, VH / 2, VH * 0.62, [hexc('#000000', 0), hexc('#000000', 0), hexc('#000000', 0.65)], [0, 0.55, 1])))
c.drawRect(skia.Rect(0, 1350, VW, VH), P(shader=lin(0, 1350, 0, VH, [hexc('#000000', 0), hexc('#000000', 0.75)])))
c.save(); c.translate(VW / 2, 1520); c.rotate(-3)
text_center(c, 'WHAT IF NARUTO', 0, 0, font('bangers', 120), lin(0, -100, 0, 0, [hexc('#ffffff'), hexc('#ffe8a0')]), hexc('#000000'), 20, hexc('#ff2010', 0.9), 28, spacing=3)
text_center(c, 'WAS BORN AN', 0, 135, font('bangers', 120), lin(0, 30, 0, 135, [hexc('#ffffff'), hexc('#ffe8a0')]), hexc('#000000'), 20, hexc('#ff2010', 0.9), 28, spacing=3)
text_center(c, 'UCHIHA?!', 0, 330, font('bangers', 220), lin(0, 150, 0, 330, [hexc('#ff6060'), hexc('#e01010'), hexc('#8a0008')], [0, 0.5, 1]), hexc('#000000'), 26, hexc('#ff2010', 1.0), 40, spacing=4)
c.restore()
s.makeImageSnapshot().save('build_u/vthumb.png')
Image.open('build_u/vthumb.png').convert('RGB').save('out_u/thumbnail_vertical_1080x1920.png', optimize=True)
