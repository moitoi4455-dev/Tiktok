"""Briques communes tirees de lune.py : personnages, objets et decors reutilisables"""
from outils import *
import moteur
C4=('#FFE14D','#FF9DB5','#8FE0FF','#B6F09A')
def cherch(c,x,y,s,t,i=0,**k): g(c,x,y,s,t,**{**(dict(top='#FFFFFF',bas='#33466F',cravate='#4C8FC9',hair='court',hc='#2B2430',lun='#2B2A38') if i==0 else dict(top='#FFFFFF',jupe='#7A5A8C',hair='chignon',hc='#7A4B2E',cils=True,cravate='#FF9DB5')),**dict(ph=i*1.4),**k})
def gars(c,x,y,s,t,**k): perso(c,x,y,s,'garcon',t,**{**dict(blink=False),**k})
def ombre_de(c,f,h='#120C22',a=1.0):
    """dessine f en silhouette"""
    p=skia.Paint(ColorFilter=skia.ColorFilters.Blend(col(h,int(255*a)),skia.BlendMode.kSrcIn if a>=1 else skia.BlendMode.kSrcATop)); c.saveLayer(None,p); f(c); c.restore()
def onde(c,x0,x1,y,amp,t,k=.09,h='#FFF6E0',w=6,u=1,reg=False,sd=0):
    p=skia.Path(); x=x0; f=True; X1=lerp(x0,x1,u)
    while x<=X1:
        e=1 if reg else .22+.78*abs(math.sin((x+sd*37)*.0105)*math.sin((x-sd*19)*.0043+1.1)); v=y+amp*e*math.sin(x*k+t*7+sd)
        p.moveTo(x,v) if f else p.lineTo(x,v); f=False; x+=4
    if not f: c.drawPath(p,line(h,w))
    return X1
def loupe(c,x,y,r,a=40):
    c.save(); c.translate(x,y); c.rotate(a); c.drawLine(0,r,0,r+170,line(OUT,46)); c.drawLine(0,r,0,r+170,line('#8A5A3A',32)); c.drawCircle(0,0,r,fill('#D8F2FC',50)); c.drawCircle(0,0,r,line(OUT,34)); c.drawCircle(0,0,r,line('#E9C46A',20)); c.drawArc(skia.Rect.MakeLTRB(-r*.7,-r*.7,r*.7,r*.7),190,60,False,line('#FFFFFF',10,200)); c.restore()
def compteur(c,x,y,r,v,t):
    """cadran de vitesse : v=1 bonne vitesse, v=2 trop vite"""
    ov(c,x,y,r,r,'#2B2A38',9); c.drawArc(skia.Rect.MakeLTRB(x-r*.8,y-r*.8,x+r*.8,y+r*.8),160,110,False,line('#8FCB7A',r*.16)); c.drawArc(skia.Rect.MakeLTRB(x-r*.8,y-r*.8,x+r*.8,y+r*.8),276,104,False,line('#E6483D',r*.16))
    text(c,'×1',x-r*.36,y+r*.02-r*.18,r*.30,'#B6F09A'); text(c,'×2',x+r*.38,y+r*.02-r*.18,r*.30,'#FF9A80'); a=math.radians(lerp(215,325,v-1)+(3*math.sin(t*40) if v>1.8 else 0)); c.drawLine(x,y,x+math.cos(a)*r*.68,y+math.sin(a)*r*.68,line('#FFFFFF',r*.07)); ov(c,x,y,r*.12,r*.12,'#FFD35C',5); text(c,f'×{v:.1f}'.replace('.',','),x,y+r*.62,r*.34,'#FFFFFF')
def ecran(c,x,y,w,h):
    rr(c,x-50,y+h/2,100,70,6,'#5A6078',7); rr(c,x-150,y+h/2+58,300,26,10,'#5A6078',7); rr(c,x-w/2,y-h/2,w,h,24,'#2B2A38',9); rr(c,x-w/2+24,y-h/2+24,w-48,h-48,10,grad(y-h/2,y+h/2,['#12304A','#0E1E38']),4)
def casque(c,x,y,s): # casque audio sur la tete du garcon (pieds en x,y)
    c.save(); c.translate(x,y); c.scale(s,s); c.drawArc(skia.Rect.MakeLTRB(-168,-548,168,-190),195,150,False,line(OUT,30)); c.drawArc(skia.Rect.MakeLTRB(-168,-548,168,-190),195,150,False,line('#FF5C7A',18)); [rr(c,d*156-26,-366,52,96,22,'#FF5C7A') for d in(-1,1)]; c.restore()
def labo(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#CDE8F2','#A4CCE0'])); [c.drawLine(x,0,x,1200,line('#FFFFFF',5,120)) for x in range(0,W,135)]
    rr(c,40,440,250,320,10,'#FFFFFF',7); [rr(c,60,466+i*56,130+(i*47)%80,20,8,['#FF9DB5','#8FC1E8','#FFD35C','#8FCB8A'][i%4],0) for i in range(5)]
    rr(c,810,430,230,26,6,'#5A6078',6); [rr(c,824+i*50,330,40,100,6,['#4C8FC9','#E98B7B','#8FCB8A','#C9A0DC'][i],5) for i in range(4)]
    for x in(260,820): rr(c,x-120,196,240,34,8,'#FFFFFF',6); c.drawCircle(x,240,260,radial(x,240,260,'#FFFFFF',130))
    c.drawRect(skia.Rect.MakeLTRB(0,1200,W,H),grad(1200,H,['#8FA3B8','#5E7088'])); c.drawLine(0,1200,W,1200,line(OUT,6)); [c.drawLine(540+(x-540)*.7,1200,540+(x-540)*1.8,H,line('#5E7088',5,150)) for x in range(-400,1500,170)]
def noir(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#2A1D3A','#4A2F52','#241A34'])); c.drawCircle(540,760,760,radial(540,760,760,'#C98F5F',110)); c.drawRect(skia.Rect.MakeLTRB(0,1250,W,H),grad(1250,H,['#3A2646','#1C1428'])); c.drawLine(0,1250,W,1250,line(OUT,6))
def scene_(c):
    noir(c); planches(c,1210,'#B5703F','#6E3F2C'); c.drawLine(0,1210,W,1210,line(OUT,6)); c.drawCircle(540,700,560,radial(540,700,560,'#FFD98A',110))
    for d,X in((1,-20),(-1,1100)): svg(c,f'M {X} -20 L {X+d*210} -20 Q {X+d*230} 500 {X+d*90} 900 Q {X+d*150} 1080 {X+d*170} 1230 L {X} 1230 Z','#B5303A'); [c.drawPath(parse(f'M {X+d*q} -20 Q {X+d*q} 500 {X+d*q*.6} 1200'),line('#7E1F2A',5)) for q in(60,120,170)]
    rr(c,-20,-20,1120,130,0,'#B5303A'); [ov(c,i*98,112,52,34,'#FFD35C',5) for i in range(12)]
def pose_(c,x,y,f,a=0,k=1): c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); f(); c.restore()
moteur.DEC.update(scene_=scene_,labo=labo,noir=noir)
