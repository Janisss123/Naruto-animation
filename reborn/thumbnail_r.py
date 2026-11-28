import sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(here, '..', 'src'), os.path.join(here, '..', 'uchiha'), here]
from gfx import *; from fx import *; from chars import *
from shots import lit, side_light, under_light, dark_top
from shots_r import time_spiral
from PIL import Image
VW, VH = 1080, 1920
s = skia.Surface(VW, VH); c = s.getCanvas(); t = 1.3
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=lin(0, 0, 0, VH, [hexc('#06081a'), hexc('#1a1440'), hexc('#3a1a2a'), hexc('#0a0610')], [0, 0.35, 0.7, 1])))
stars(c, 3, 200, 0.8, t)
time_spiral(c, 540, 560, 560, t, '#9ad8ff', 0.8)
# adult ghosts behind
c.saveLayer(None, P(alpha=0.45))
draw_bust(c, 'naruto', 300, 520, 1.15, t=t, expr='serious', etype='sage_fox', glow=1, blink=0, wind=0.6)
draw_bust(c, 'sasuke_a', 780, 520, 1.15, t=t, expr='serious', etype='dual', glow=1, blink=0, wind=0.6)
c.restore()
glow_orb(c, 540, 1000, 300, '#bfe6ff', 0.35)
def kids():
    draw_bust(c, 'naruto_c', 300, 1050, 1.1, t=t, expr='grin', blink=0, look=(4, -2))
    draw_bust(c, 'sasuke_kid', 790, 1050, 1.1, t=t, expr='smirk', etype='sharingan1', glow=1, blink=0, look=(-4, -2))
lit(c, kids, [side_light('#ffd8a0', 0.25, False, 0, VW), side_light('#9ad8ff', 0.25, True, 0, VW)])
rasengan(c, 230, 1450, 90, t)
chidori(c, 860, 1450, 90, t)
particles(c, t, 70, '#e0f0ff', 5, (0, 0, VW, VH), 60, (2, 4))
c.drawRect(skia.Rect(0, 0, VW, VH), P(shader=rad(VW / 2, VH / 2, VH * 0.62, [hexc('#000000', 0), hexc('#000000', 0), hexc('#000000', 0.6)], [0, 0.55, 1])))
c.drawRect(skia.Rect(0, 1380, VW, VH), P(shader=lin(0, 1380, 0, VH, [hexc('#000000', 0), hexc('#000000', 0.8)])))
c.save(); c.translate(VW / 2, 1560); c.rotate(-3)
text_center(c, 'REBORN WITH', 0, 0, font('bangers', 130), lin(0, -110, 0, 0, [hexc('#ffffff'), hexc('#d8f0ff')]), hexc('#000000'), 20, hexc('#2080ff', 0.9), 28, spacing=3)
text_center(c, 'ALL MEMORIES?!', 0, 190, font('bangers', 170), lin(0, 40, 0, 190, [hexc('#ffb02a'), hexc('#ff5a10'), hexc('#d01818')], [0, 0.5, 1]), hexc('#000000'), 26, hexc('#ff2010', 1.0), 40, spacing=4)
c.restore()
s.makeImageSnapshot().save('build_r/vthumb.png')
Image.open('build_r/vthumb.png').convert('RGB').save('out_r/thumbnail_vertical_1080x1920.png', optimize=True)
