"""Visage, membres, rayons : tires de nouvelan.py, reutilisables partout"""
from commun import *
def rayons(c,x,y,t,h='#FFFFFF',a=46,n=14,r=1700):
    for i in range(n): q=i*2*math.pi/n+t*.35; poly(c,[(x,y),(x+r*math.cos(q),y+r*math.sin(q)),(x+r*math.cos(q+math.pi/n),y+r*math.sin(q+math.pi/n))],fill(h,a),0)
def visage(c,t,look=(0,0),mouth='smile',wide=1.0,brow=0,larmes=False,ferme=False,y=0,e=1.0,rouge=False):
    """visage pose sur un objet, centre des yeux en (0,y)"""
    c.save(); c.translate(look[0]*10,y+look[1]*7); c.scale(e,e)
    for d in(-1,1):
        c.drawOval(skia.Rect.MakeLTRB(d*88-22,34,d*88+22,60),fill('#FF7F8A',190)); ex=d*48; r=42*wide
        if ferme: svg(c,f'M {ex-30} 6 Q {ex} -24 {ex+30} 6',None,8)
        else:
            ov(c,ex,0,r*.94,r,'#FFFFFF',5); px,py=ex+look[0]*13,look[1]*13+2; ov(c,px,py,24,26,'#2B1A1F',0); ov(c,px-8,py-10,9,9,'#FFFFFF',0); ov(c,px+8,py+8,5,5,'#FFFFFF',0)
        if brow: c.drawLine(ex-d*24,-56+(10 if brow<0 else -8)*(1 if brow!=2 else 1.6),ex+d*26,-56+(-8 if brow<0 else 8)*(1 if brow!=2 else 1.6),line(OUT,9))
        if larmes:
            for z in(0,.5): q=(t*.8+z+d*.13)%1; X=d*(66+14*q); Y=36+q*70; svg(c,f'M {X} {Y-14} Q {X+13} {Y+8} {X} {Y+13} Q {X-13} {Y+8} {X} {Y-14} Z','#8FD3F4',4)
    bouche(c,mouth,t,66); c.restore()
def membre(c,x0,y0,x1,y1,h='#3B2A2E',b=20,w=20,main=True):
    p=skia.Path(); p.moveTo(x0,y0); p.quadTo((x0+x1)/2+(b if x1>x0 else -b),(y0+y1)/2+14,x1,y1); c.drawPath(p,line(OUT,w)); 
    if h!='#3B2A2E': c.drawPath(p,line(h,w-10))
    if main: ov(c,x1,y1,20,19,'#FFFFFF',5)
def fondc(c,a,b): c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,[a,b]))
