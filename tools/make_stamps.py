from PIL import Image, ImageDraw, ImageFilter
import random, math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "stamps"
N = 256
OUT.mkdir(parents=True, exist_ok=True)

def make_stamp(name, draw):
    image = Image.new("L", (N, N), 0)
    draw(image, ImageDraw.Draw(image), random.Random(name))
    image.filter(ImageFilter.GaussianBlur(0.35)).save(OUT / f"{name}.png")

def graphite(im, d, r):
    for i in range(18):
        x=34+i*10+r.randint(-3,3); y0=60+r.randint(-20,25); y1=190+r.randint(-25,25)
        d.line((x,y0,x-36,y1),fill=r.randint(35,150),width=r.randint(2,5))
        for _ in range(3):
            xx=x+r.randint(-5,4); yy=y0+r.randint(0,40)
            d.line((xx,yy,xx-25,yy+55),fill=r.randint(20,90),width=1)
def ink(im, d, r):
    pts=[(25+i*4.7,120+35*math.sin(i/5)+r.uniform(-6,6)) for i in range(45)]
    for w in range(1,10): d.line(pts,fill=235-w*13,width=w*2,joint="curve")
def charcoal(im, d, r):
    for _ in range(6000):
        x=r.gauss(128,47); y=r.gauss(128,27)
        if 0<=x<N and 0<=y<N: d.ellipse((x,y,x+r.randint(1,4),y+r.randint(1,3)),fill=r.randint(30,180))
def spray(im, d, r):
    for _ in range(1400):
        x=r.gauss(128,48); y=r.gauss(128,44); rad=r.choices([1,2,3,4],[.55,.28,.13,.04])[0]
        if 0<=x<N and 0<=y<N: d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=r.randint(80,255))
def spread(im, d, r):
    for i in range(24):
        y=70+i*5+r.randint(-3,3)
        d.line((28+r.randint(-5,10),y,225+r.randint(-10,10),y+r.randint(-13,13)),fill=r.randint(35,145),width=r.randint(1,5))
def grass(im, d, r):
    for _ in range(260):
        x=r.randint(20,236); y=r.randint(160,235); h=r.randint(35,130)
        d.line((x,y,x+r.randint(-24,24),y-h),fill=r.randint(45,200),width=r.choice([1,2,3]))
def leaves(im, d, r):
    for _ in range(90):
        x=r.gauss(128,48); y=r.gauss(128,40); a=r.uniform(0,math.pi); L=r.randint(10,26); W=r.randint(3,8)
        dx=math.cos(a)*L; dy=math.sin(a)*L
        box=(min(x-dx-W,x+dx-W),min(y-dy-W,y+dy-W),max(x-dx+W,x+dx+W),max(y-dy+W,y+dy+W))
        d.ellipse(box,fill=r.randint(55,210))
def oil(im, d, r):
    for _ in range(120):
        x=r.randint(25,225); y=r.randint(25,225); ang=r.uniform(-.7,.7); L=r.randint(18,60); w=r.randint(2,8)
        dx=math.cos(ang)*L; dy=math.sin(ang)*L
        d.line((x-dx,y-dy,x+dx,y+dy),fill=r.randint(70,210),width=w)
def stone(im, d, r):
    for _ in range(170):
        x=r.gauss(128,48); y=r.gauss(128,44); rad=r.randint(2,11); c=r.randint(45,210)
        d.polygon([(x-rad,y-rad*.4),(x-rad*.4,y-rad),(x+rad*.8,y-rad*.6),(x+rad,y+rad*.3),(x,y+rad)],fill=c)
def soft_cloud(im, d, r, blur):
    for _ in range(42 if blur==8 else 85):
        x=r.gauss(128,43 if blur==8 else 40); y=r.gauss(128,35 if blur==8 else 32)
        rx=r.randint(10,32) if blur==8 else r.randint(12,35); ry=r.randint(10,30) if blur==8 else r.randint(10,28)
        d.ellipse((x-rx,y-ry,x+rx,y+ry),fill=r.randint(35,110))
    im.paste(im.filter(ImageFilter.GaussianBlur(blur)))

for name,fn in [("Graphite",graphite),("Ink Rough",ink),("sCharcoal",charcoal),("Spray",spray),("Spread",spread),("tex_grass_1",grass),("tex_leafs_1",leaves),("tex_oil_1",oil),("tex_stone_1",stone),("tex_wet",lambda i,d,r:soft_cloud(i,d,r,8)),("Clouds",lambda i,d,r:soft_cloud(i,d,r,12))]:
    make_stamp(name,fn)
