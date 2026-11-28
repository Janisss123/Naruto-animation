import sys; sys.path.insert(0,'src')
from gfx import *; from chars import *
s=skia.Surface(W,H); c=s.getCanvas(); c.clear(hexc('#4a5a78'))
names=['naruto','sasuke','pain','kakashi','itachi','konan','madara','obito']
for i,n in enumerate(names):
    x=150+i*230; 
    kw=dict(t=1.0, blink=0)
    if n=='obito': kw['mask_mode']=None
    draw_bust(c,n,x,330,0.55,expr='smirk' if n=='naruto' else 'neutral',**kw)
draw_bust(c,'naruto',200,800,0.55,outfit='akatsuki_open',t=1,blink=0,expr='grin',etype='sage_fox',band_scratch=0)
draw_bust(c,'obito',450,800,0.55,t=1,blink=0,mask_mode='tobi_mask')
draw_bust(c,'kakashi',700,800,0.55,t=1,blink=0,etype='closed_smile')
draw_bust(c,'sasuke',950,800,0.55,t=1,blink=0,etype='mangekyo',angry=1,expr='serious')
draw_figure(c,'naruto',1250,1060,0.4,t=1)
draw_figure(c,'sasuke',1450,1060,0.4,t=1,head_kw=dict(blink=0))
draw_figure(c,'kakashi',1650,1060,0.4,t=1,arm=1)
draw_kurama(c,1800,300,0.25,t=1)
s.makeImageSnapshot().save('build/test_chars.png')
