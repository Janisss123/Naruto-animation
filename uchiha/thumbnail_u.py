import sys, os
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'), os.path.dirname(os.path.abspath(__file__))]
from gfx import *; from fx import *; from chars import *; from fx_u import *
from shots import lit, side_light, under_light, dark_top
from PIL import Image
s = skia.Surface(W, H); c = s.getCanvas(); t = 1.4
sky(c, [hexc('#0c0206'), hexc('#3a0610'), hexc('#8a1a10')])
clouds(c, t, (130, 40, 30), 0.5, 30, -100, 700, 5, 1.2)
susanoo(c, 600, 1350, 1.15, t, fox=True, sword=0.0, a=0.75)
flame_aura(c, (600, 1250), t, '#ff7a10', '#ffe070', 2.1, 28, 1150, 950, seed=3, a=0.95)
def fg():
    draw_bust(c, 'naruto_u', 600, 520, 1.85, t=t, expr='smirk', etype='mangekyo_n', glow=1.0, angry=0.8, fox_marks=True, blink=0, wind=0.8,
              tears=0.5, tear_col='#b00010')
lit(c, fg, [side_light('#ff5a10', 0.3, False), under_light('#ff7010', 0.4)], shadow=dark_top(0.35, 0, H * 0.3))
uchiha_fan(c, 1620, 300, 2.2)
particles(c, t, 70, '#ffb040', 5, (0, 0, W, H), 80, (2, 5))
vignette(c, 0.6)
c.save(); c.translate(1380, 780); c.rotate(-4)
text_center(c, 'NARUTO', 0, 0, font('bangers', 190), lin(0, -160, 0, 0, [hexc('#ffffff'), hexc('#ffe8a0')]), hexc('#000000'), 24, hexc('#ff2010', 0.9), 30, spacing=4)
text_center(c, 'UCHIHA?!', 0, 200, font('bangers', 230), lin(0, 20, 0, 200, [hexc('#ff6060'), hexc('#e01010'), hexc('#8a0008')], [0, 0.5, 1]), hexc('#000000'), 28, hexc('#ff2010', 1.0), 40, spacing=4)
c.restore()
s.makeImageSnapshot().save('build_u/thumb_full.png')
Image.open('build_u/thumb_full.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save('out_u/thumbnail.png', optimize=True)
