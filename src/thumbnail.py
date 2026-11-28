import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gfx import *
from fx import *
from chars import *
from shots import lit, side_light, under_light, dark_top
from PIL import Image
s = skia.Surface(W, H); c = s.getCanvas()
t = 1.3
# background: storm red sky, giant kurama eyes, lightning
sky(c, [hexc('#12040a'), hexc('#4a0a14'), hexc('#b01a1a')])
clouds(c, t, (120, 30, 40), 0.6, 30, -100, 700, 5, 1.2)
draw_kurama(c, 1350, 230, 0.75, t, eye_glow=1.0, grin=0.0, only_eyes=True)
lightning(c, 1150, -50, 1050, 650, 11, col='#ffb0a0', width=6)
# Pain in the back right
def bg():
    draw_bust(c, 'pain', 1560, 560, 1.15, t=t, expr='serious', glow=1.0, blink=0, look=(-6, 0))
lit(c, bg, [side_light('#ff3020', 0.35, True)], shadow=lin(0, 0, 0, H, [hexc('#000000', 0.3), hexc('#000000', 0.6)]))
flame_aura(c, (640, 1250), t, '#ff5a10', '#ffd060', 2.0, 26, 1100, 900, seed=3, a=0.85)
def fg():
    draw_bust(c, 'naruto', 640, 520, 1.85, outfit='akatsuki_open', t=t, expr='smirk', etype='fox', glow=1.0, angry=0.8,
              fox_marks=True, band_scratch=0.0, blink=0, wind=0.8)
lit(c, fg, [side_light('#ff3a10', 0.3, False), under_light('#ff5010', 0.35)], shadow=dark_top(0.35, 0, H * 0.35))
particles(c, t, 60, '#ffb040', 5, (0, 0, W, H), 80, (2, 5))
rain(c, t, 250, 14, alpha=0.25)
vignette(c, 0.7)
# text block bottom-right
c.save(); c.translate(1340, 860); c.rotate(-4)
text_center(c, 'NARUTO JOINS', 0, 0, font('bangers', 150), lin(0, -120, 0, 0, [hexc('#ffffff'), hexc('#ffe8a0')]), hexc('#000000'), 22, hexc('#ff2010', 0.9), 30, spacing=3)
text_center(c, 'AKATSUKI?!', 0, 175, font('bangers', 210), lin(0, 10, 0, 175, [hexc('#ffb020'), hexc('#ff4010'), hexc('#c01010')], [0, 0.5, 1]), hexc('#000000'), 26, hexc('#ff2010', 1.0), 40, spacing=4)
c.restore()
# red cloud badge
draw_red_cloud(c, 1820, 110, 70)
out = ROOT + '/out/thumbnail.png'
os.makedirs(ROOT + '/out', exist_ok=True)
s.makeImageSnapshot().save(ROOT + '/build/thumb_full.png')
Image.open(ROOT + '/build/thumb_full.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(out, optimize=True)
Image.open(ROOT + '/build/thumb_full.png').convert('RGB').save(ROOT + '/out/thumbnail_1920x1080.jpg', quality=93)
print(out)
