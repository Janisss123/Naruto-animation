import sys
from PIL import Image, ImageDraw
out=sys.argv[1]; files=sys.argv[2:]
cols=3; rows=(len(files)+cols-1)//cols
im=Image.new('RGB',(1920,360*rows))
d=ImageDraw.Draw(im)
for i,f in enumerate(files):
    a=Image.open(f).convert('RGB').resize((640,360))
    im.paste(a,((i%cols)*640,(i//cols)*360))
    d.text(((i%cols)*640+6,(i//cols)*360+4), f.split('still_')[-1], fill=(255,255,0))
im.save(out)
