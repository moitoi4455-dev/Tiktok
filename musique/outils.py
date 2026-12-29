"""Petits effets communs aux videos musique (titres, confettis, croix, eclairs...)"""
from moteur import *
from gens import *
from lieux import *
def titre(c,s,y,u,sz=70,h='#FFE14D',x=540,rot=-2,mx=960):
    k=pop(u)
    if k<=0: return
    c.save(); c.resetMatrix(); c.translate(x,y); c.scale(k,k); c.rotate(rot)
    for i,l in enumerate(s.split('\n')): text(c,l,0,i*sz*1.15,sz,h,22,mx=mx)
    c.restore()
def coeur(c,x,y,s,h='#FF5C7A',a=0):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); svg(c,'M 0 40 C -70 -10 -46 -56 -14 -46 Q -4 -42 0 -28 Q 4 -42 14 -46 C 46 -56 70 -10 0 40 Z',h,6); c.restore()
def coeurs(c,t,x,y,n=6,w=260,h=420):
    for i in range(n):
        v=(t*.45+i/n)%1; coeur(c,x+w*math.sin(i*2.4)+18*math.sin(t*3+i),y-h*v,(.55+.25*(i%3))*min(1,v*6)*(1-max(0,v-.8)*5),['#FF5C7A','#FF9DB5'][i%2],12*math.sin(t*2+i))
def confetti(c,t,n=46):
    for i in range(n):
        x=(i*173.3)%W+30*math.sin(t*2+i); y=((i*211)%1500+t*(260+i%5*50))%1500-60
        c.save(); c.translate(x,y); c.rotate(t*200+i*40); c.scale(1,abs(math.cos(t*5+i))*.8+.2); rr(c,-13,-8,26,16,3,['#FFD35C','#FF9DB5','#8FC1E8','#FFFFFF'][i%4],3); c.restore()
def flash(c,v,d=.2):
    if 0<=v<d: c.save(); c.resetMatrix(); c.drawRect(skia.Rect.MakeWH(W,H),fill('#FFFFFF',int(165*(1-v/d)))); c.restore()
def croix(c,x0,y0,x1,y1,u,w=30,h='#E6322E'):
    u=ease(u)
    if u>0: c.drawLine(x0,y0,lerp(x0,x1,u),lerp(y0,y1,u),line('#FFFFFF',w+16)); c.drawLine(x0,y0,lerp(x0,x1,u),lerp(y0,y1,u),line(h,w))
def gouttes(c,t,x,y,n=8,r=120,ph=0):
    for i in range(n):
        q=(t*1.5+i/n+ph)%1; a=math.pi*(.12+.76*((i*.37)%1)); X=x+math.cos(a)*r*q*1.5; Y=y-math.sin(a)*r*1.5*q+r*1.6*q*q; ov(c,X,Y,11*(1-q*.4),14*(1-q*.4),'#D8F2FC',4,'#3B7DB8')
def micro(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,0,0,-330,line(OUT,22)); c.drawLine(0,0,0,-330,line('#B9B7C2',12)); ov(c,0,0,80,20,'#4A4E5C'); ov(c,0,-400,74,74,'#D7DCE4',7); ov(c,0,-400,46,46,'#8A8896',5); [c.drawLine(-40,-400+q,40,-400+q,line(OUT,4)) for q in(-22,0,22)]; [c.drawLine(math.cos(a)*48,-400+math.sin(a)*48,math.cos(a)*70,-400+math.sin(a)*70,line(OUT,5)) for a in(.78,2.35,3.92,5.5)]; c.restore()
