import sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(here, '..', 'src'), os.path.join(here, '..', 'uchiha'), os.path.join(here, '..', 'reborn'), os.path.join(here, '..', 'madara'), here]
from gfx import *; from fx import *; from chars import *
from shots import lit, side_light, under_light, dark_top
from fx_u import valley_of_end
from PIL import Image
VW, VH = 1080, 1920
s = skia.Surface(VW, VH); c = s.getCanvas(); t = 1.3
c.save(); c.scale(VH / H, VH / H); c.translate(-(960 - 303), 0)
valley_of_end(c, t, 0)
c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), P(hexc('#0a0c18', 0.55)))
rain(c, t, 500, 8, alpha=0.35)
c.restore()
def sas():
    draw_bust(c, 'sasuke_a', 540, 400, 0.95, t=t, outfit='sasuke', expr='serious', etype='dual', glow=1, blink=0, angry=0.8, wind=0.8, tears=0.6, tear_col='#b00010')
lit(c, sas, [side_light('#a080ff', 0.35, True, 0, VW)], shadow=dark_top(0.3, 0, VH * 0.25))
chidori(c, 820, 700, 140, t, black=True)
def nar():
    draw_bust(c, 'naruto', 540, 1130, 0.95, t=t, expr='grin', blink=1, tilt=-10, sad=0.4)
    c.drawLine(560, 1250, 590, 1310, P(hexc('#b00010'), stroke=8))
c.drawRect(skia.Rect(0, 820, VW, VH), P(shader=lin(0, 820, 0, 1000, [hexc('#000010', 0), hexc('#000010', 0.6)])))
lit(c, nar, [side_light('#9ab0ff', 0.4, True, 0, VW)], shadow=lin(0, 900, 0, VH, [hexc('#000010', 0.3), hexc('#000010', 0.55)]))
rain(c, t, 300, 8, alpha=0.25, area=(-100, -100, VW + 100, VH + 100))
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(VW / 2, VH / 2, VH * 0.62, [hexc('#000000', 0), hexc('#000000', 0), hexc('#000000', 0.6)], [0, 0.55, 1])))
c.drawRect(skia.Rect(0, 1380, VW, VH), P(shader=lin(0, 1380, 0, VH, [hexc('#000000', 0), hexc('#000000', 0.85)])))
c.save(); c.translate(VW / 2, 1590); c.rotate(-3)
text_center(c, 'SASUKE', 0, 0, font('bangers', 180), lin(0, -150, 0, 0, [hexc('#e8e0ff'), hexc('#9a80ff')]), hexc('#000000'), 24, hexc('#6a40ff', 0.9), 32, spacing=4)
text_center(c, 'KILLED NARUTO?!', 0, 180, font('bangers', 150), lin(0, 40, 0, 180, [hexc('#ff6060'), hexc('#e01010'), hexc('#8a0008')], [0, 0.5, 1]), hexc('#000000'), 24, hexc('#ff2010', 1.0), 36, spacing=3)
c.restore()
s.makeImageSnapshot().save('build_f/vthumb.png')
Image.open('build_f/vthumb.png').convert('RGB').save('out_f/thumbnail_vertical_1080x1920.png', optimize=True)
