"""Generate original portrait point data from the bundled GitHub avatar."""
import json
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageEnhance
import random, math, html
from pathlib import Path
out=Path(__file__).resolve().parent
im=Image.open(out/'avatar.jpg').convert('RGB').resize((460,460))
# Isolate the profile silhouette from the existing avatar's illustrated background.
mask=Image.new('L',im.size)
d=ImageDraw.Draw(mask)
d.polygon([(0,460),(0,410),(12,369),(40,345),(90,323),(140,305),(167,279),(170,252),(149,221),(137,190),(139,154),(144,115),(146,83),(159,51),(190,26),(224,13),(259,11),(291,18),(314,32),(329,54),(333,83),(326,113),(326,138),(335,151),(337,181),(326,210),(312,235),(302,253),(302,278),(327,302),(371,325),(419,346),(448,378),(460,404),(460,460)],fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(1.4))
gray=ImageOps.grayscale(im)
gray=ImageOps.autocontrast(gray,cutoff=2)
edge=gray.filter(ImageFilter.FIND_EDGES)
random.seed(738)
points=[]
ox,oy,sz=34,145,296
for py in range(3,460,4):
    for px in range(3,460,4):
        xx=min(459,max(0,px+random.randint(-1,1)));yy=min(459,max(0,py+random.randint(-1,1)))
        m=mask.getpixel((xx,yy))/255
        if m<.4:continue
        lum=gray.getpixel((xx,yy))/255
        ed=edge.getpixel((xx,yy))/255
        strength=(min(1,lum*2.55)**.72)*.87+min(ed,.5)*.30 if yy<310 else (lum**.82)*.66+min(ed,.5)*.30
        if random.random()>.26+.73*strength:continue
        cx=ox+xx*sz/460;cy=oy+yy*sz/460
        # hair and dark shadow remain sparse; features and shirt brighten.
        radius=.28+.88*strength+random.random()*.16
        opacity=.28+.64*strength
        points.append([round(cx,2),round(cy,2),round(radius,2),round(opacity,2)])
(out/'dots.json').write_text(json.dumps(points,separators=(',',':'))+'\n')
print(f'Generated {len(points)} dots')
