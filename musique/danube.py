"""« Le beau Danube bleu » : la valse nee dans une piscine et partie dans l'espace.
Usage : python3 danube.py <voix> <travail> image|video [scenes]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from commun import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="L'HISTOIRE D'UNE VALSE"; TP=1.09
B=[(.05,"La 100|valse 200|la 500|plus 600|chic 800|du 1000|monde 1100|est 1500|née... 1600|dans 2100|une 2200|piscine_! 2400"),
(.10,"Et 100|ses 200|premières 400|paroles_? 700|C'est 1700|un 1900|policier 2000|qui 2400|les 2500|a 2700|écrites. 2800|Pour 3500|faire 3700|rire_! 3900"),
(.05,"Vienne, 100|1867. 800|L'Autriche 2600|vient 3200|de 3400|perdre 3500|une 3800|guerre. 3900|Le 4820|moral 5000|est 5400|à 5500|zéro. 5600"),
(.05,"Alors 100|une 400|chorale 500|d'hommes 800|chante 1100|une 1400|valse 1500|toute 2000|neuve 2200|de 2600|Johann 2700|Strauss, 3000|pour 3700|le 3900|carnaval. 4000"),
(.05,"La 100|salle_? 200|Un 1100|grand 1300|bain 1600|public, 1800|transformé 2500|l'hiver 3100|en 3500|salle 3600|de 3800|bal. 3900|On 4700|y 4900|danse, 5000|et 5700|on 5800|rit_! 6000"),
(.05,"Mais 100|comment 200|cette 600|blague 800|de 1100|carnaval 1200|a 1700|fini... 1800|dans 2650|l'espace_? 2800"),
(.05,"D'abord, 100|elle 900|part 1100|à 1300|Paris. 1400|Sans 2200|les 2400|paroles, 2500|juste 3250|l'orchestre. 3600|Et 4650|là, 4800|c'est 5400|la 5600|folie_! 5700"),
(.05,"Un 100|siècle 200|plus 600|tard, 700|un 1480|film 1700|fait 2000|danser 2100|des 2500|vaisseaux 2600|spatiaux 3000|dessus. 3400|La 4200|voilà 4300|musique 4500|des 4900|étoiles. 5000"),
(.10,"Sauf 200|qu'en 500|1977, 800|une 2300|sonde 2500|part 2900|avec 3100|un 3400|disque 3500|pour 3900|les 4000|extraterrestres... 4200|et 5200|la 5400|valse 5500|n'est 5900|pas 6000|dessus_! 6100"),
(.05,"Alors 100|en 400|2025, 500|une 1600|antenne 1800|géante 2100|l'envoie 2500|dans 2900|le 3000|ciel, 3100|à 3700|la 3800|vitesse 3900|de 4300|la 4400|lumière. 4500"),
(.10,"23 200|heures 750|plus 900|tard, 1000|elle 1600|double 1800|la 2200|sonde... 2300|partie 2960|presque 3300|48 3750|ans 4450|avant 4600|elle_! 4800"),
(.17,"Son 200|nom_? 400|Le 1520|beau 1700|Danube 1900|bleu. 2250|Et 3230|le 3300|31, 3450|à 4260|minuit, 4350|l'Autriche 5220|danse 5800|dessus 6100|pour 6500|changer 6600|d'année. 6900"),
(.05,"À 100|ton 200|avis, 400|les 1010|extraterrestres... 1300|ils 2480|vont 2600|danser, 2800|ou 3620|se 3800|boucher 3900|les 4150|oreilles_? 4300")]
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N=len(B); CD=[clipdur(i) for i in range(N)]
DEB=[.05]+[.15]*(N-1); QUE=[.25]*(N-1)+[1.35]
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N)]; ST=[sum(SD[:i]) for i in range(N+1)]
def cale(i):
    ld,s=B[i][:2]; ws=[z.rsplit(' ',1) for z in s.split('|')]; d=[DEB[i]+max(0,(float(b)/1000-ld)/TP) for a,b in ws]
    return [[d[j],d[j+1] if j+1<len(ws) else DEB[i]+CD[i]+.25,ws[j][0].replace('_',' ')] for j in range(len(ws))]
MO=[cale(i) for i in range(N)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]
BAR=1.06   # une mesure a trois temps
def beat(t): return abs(math.sin(math.pi*t*3/BAR))
def rayons(c,x,y,t,h='#FFFFFF',a=46,n=14,r=1700):
    for i in range(n): q=i*2*math.pi/n+t*.35; poly(c,[(x,y),(x+r*math.cos(q),y+r*math.sin(q)),(x+r*math.cos(q+math.pi/n),y+r*math.sin(q+math.pi/n))],fill(h,a),0)
def T_(c,s,y,u,sz=70,h='#FFE14D',**k): titre(c,s,y,u,sz,h,**k)
# ------------------------------------------------------------------ personnages inventes
def V(c,x,y,s,t,mouth='smile',look=(0,0),wide=1.0,brow=0,rot=0,L=None,R=None,bouee=False,scaph=False,jambes=True,larmes=False,h='#4FB4F0',valise=False):
    """la valse : une grosse note bleue en haut-de-forme (centre de la tete en x,y)"""
    c.save(); c.translate(x,y); c.rotate(rot+5*math.sin(t*2*math.pi/BAR)); c.scale(s,s)
    if jambes:
        for d in(-1,1): q=max(0,math.sin(t*6*math.pi/BAR)*d)*18; c.drawLine(d*38,80,d*40,136-q,line(OUT,20)); c.drawLine(d*38,80,d*40,136-q,line(h,10)); ov(c,d*48,144-q,30,16,'#2B2A38',5)
    svg(c,'M 92 -10 L 92 -250 Q 190 -220 206 -120 Q 210 -70 190 -40 Q 188 -130 118 -160 L 118 -10 Z',h,7)
    L=L or(-132,30+12*math.sin(t*7)); R=R or(132,30-12*math.sin(t*7))
    for d,H in((-1,L),(1,R)):
        p=skia.Path(); p.moveTo(d*92,20); p.quadTo((d*92+H[0])/2+d*14,(20+H[1])/2+16,H[0],H[1]); c.drawPath(p,line(OUT,24)); c.drawPath(p,line(h,13)); ov(c,H[0],H[1],17,17,'#FFFFFF',5)
    if valise: c.save(); c.translate(L[0]-8,L[1]+52); rr(c,-46,-34,92,68,10,'#B5703F',6); rr(c,-18,-50,36,18,6,None or '#8A5A3A',5); c.drawLine(-46,0,46,0,line(OUT,5)); c.restore()
    ov(c,0,0,116,102,h,7); c.drawArc(skia.Rect.MakeLTRB(-96,-84,96,84),195,50,False,line('#CFEEFF',12,200))
    c.save(); c.translate(look[0]*12,look[1]*8)
    for d in(-1,1):
        c.drawOval(skia.Rect.MakeLTRB(d*78-20,22,d*78+20,46),fill('#FF8E93',190)); ex,ey=d*44,-10; r=40*wide; ov(c,ex,ey,r*.93,r,'#FFFFFF',5); px,py=ex+look[0]*13,ey+look[1]*13; ov(c,px,py,23,25,'#1A2440',0); ov(c,px-8,py-9,8,8,'#FFFFFF',0); ov(c,px+7,py+8,4,4,'#FFFFFF',0)
        if brow: c.drawLine(ex-d*22,ey-54+(8 if brow<0 else -8),ex+d*24,ey-54+(-8 if brow<0 else 8),line('#1F5F92',9))
        if larmes:
            q=(t*.9+d*.2)%1; svg(c,f'M {d*66} {24+q*70} Q {d*66+13} {46+q*70} {d*66} {52+q*70} Q {d*66-13} {46+q*70} {d*66} {24+q*70} Z','#E6F7FD',4)
    c.save(); c.translate(0,44); c.scale(.85,.85); bouche(c,mouth,t,0); c.restore(); c.restore()
    c.save(); c.translate(-24,-92); c.rotate(-10); rr(c,-52,-92,104,88,8,'#2B2A38',6); c.drawRect(skia.Rect.MakeXYWH(-49,-34,98,18),fill('#FFD35C')); rr(c,-80,-16,160,20,10,'#2B2A38',6); c.restore()
    if scaph: c.drawCircle(12,-46,196,fill('#D8F2FC',22)); c.drawCircle(12,-46,196,line('#FFFFFF',9,220)); c.drawArc(skia.Rect.MakeLTRB(-150,-208,174,116),200,50,False,line('#FFFFFF',14,200))
    if bouee:
        for a0,a1,hh in((0,180,1),): pass
        ov(c,0,86,150,46,'#FF5C5C',7); 
        for a in range(0,360,60): q=math.radians(a); ov(c,math.cos(q)*122,86+math.sin(q)*33,22,12,'#FFFFFF',0)
        c.drawOval(skia.Rect.MakeLTRB(-96,60,96,104),fill(h)); c.drawArc(skia.Rect.MakeLTRB(-96,60,96,104),0,180,False,line(OUT,5))
    c.restore()
def dame(c,x,y,s,t,rb='#FF9DB5',hc='#7A4B2E',**k):
    g(c,x,y,s,t,**{**dict(top=rb,jupe=rb,hair='chignon',hc=hc,cils=True),**k}); c.save(); c.translate(x,y); c.scale(s,s); w=8*math.sin(t*6)
    svg(c,f'M -58 -140 Q 0 -124 58 -140 Q 90 -70 {142+w} -10 Q 70 14 0 0 Q -70 14 {-142+w} -10 Q -90 -70 -58 -140 Z',rb,6)
    [c.drawPath(parse(f'M {q} -118 Q {q*1.6} -60 {q*2.2+w*.7} -8'),line('#FFFFFF',6,130)) for q in(-36,0,36)]; svg(c,'M -60 -138 Q 0 -120 60 -138',None,10,'#FFFFFF'); c.restore()
def mons(c,x,y,s,t,**k): g(c,x,y,s,t,**{**dict(top='#2F3A5C',bas='#2B2A38',hair='court',hc='#3A2A2C',cravate='#FFFFFF',gilet='#2F3A5C',pieds='#2B2A38'),**k})
def couple(c,x,y,s,t,rb='#FF9DB5',ph=0,hc='#7A4B2E',hh='#3A2A2C',mouth='grin',haut=0,v=1):
    """valse : ils tournent l'un autour de l'autre"""
    a=2*math.pi*(t/(BAR*2)*v+ph); dx=122*s*math.cos(a); dz=math.sin(a); y+=-10*beat(t); d=1 if math.cos(a)>0 else -1
    L=[(dz,lambda:dame(c,x+dx,y+14*dz*s,s,t,rb,hc,look=(-d*.8,0),mouth=mouth,L=(-96,-210) if d>0 else(-110,-130),R=(110,-130) if d>0 else(96,-210),blink=False,ph=ph)),(-dz,lambda:mons(c,x-dx,y-14*dz*s,s,t,hc=hh,look=(d*.8,0),mouth=mouth,L=(-110,-130) if d>0 else(-96,-210),R=(96,-210) if d>0 else(110,-130),blink=False,ph=ph+.5))]
    for z,f in sorted(L,key=lambda q:q[0]): f()
def alien(c,x,y,s,t,h='#A77BE8',h2='#C9A8F5',mouth='smile',look=(0,0),L=None,R=None,rot=0,wide=1.0,oreilles=True,ferme=False):
    """boule a trois yeux, inventee"""
    c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-130,-16,130,22),fill('#20131C',70)); c.rotate(rot)
    for d in(-1,1): ov(c,d*56,-12,44,22,h,6)
    for d in(-1,1):
        p=skia.Path(); p.moveTo(d*46,-330); p.quadTo(d*70,-390,d*96+8*math.sin(t*5+d),-420); c.drawPath(p,line(OUT,18)); c.drawPath(p,line(h,8)); ov(c,d*98+8*math.sin(t*5+d),-430,20,20,'#FFE14D',5)
        if oreilles: ov(c,d*150,-220,34,46,h,6); ov(c,d*150,-220,16,24,'#FF9DB5',0)
    svg(c,'M -150 -170 Q -150 -350 0 -350 Q 150 -350 150 -170 Q 150 -20 0 -20 Q -150 -20 -150 -170 Z',h,7); ov(c,0,-100,86,62,h2,0); [ov(c,a,b,12,9,h2,0) for a,b in((-96,-250),(-112,-210),(104,-150))]
    L=L or(-190,-90+14*math.sin(t*7)); R=R or(190,-90-14*math.sin(t*7))
    for d,H in((-1,L),(1,R)):
        p=skia.Path(); p.moveTo(d*130,-140); p.quadTo(d*200,(-140+H[1])/2+10,H[0],H[1]); c.drawPath(p,line(OUT,36)); c.drawPath(p,line(h,24)); ov(c,H[0],H[1],25,25,h2,6)
    for ex,ey,r in((-74,-226,38),(0,-262,44),(74,-226,38)):
        if ferme: svg(c,f'M {ex-28} {ey-8} L {ex+20} {ey+4} L {ex-28} {ey+16}' if ex<0 else f'M {ex+28} {ey-8} L {ex-20} {ey+4} L {ex+28} {ey+16}',None,8)
        else: r*=wide; ov(c,ex,ey,r*.95,r,'#FFFFFF',5); ov(c,ex+look[0]*12,ey+look[1]*12,20,22,'#1A2440',0); ov(c,ex+look[0]*12-6,ey+look[1]*12-8,7,7,'#FFFFFF',0)
    c.save(); c.translate(0,-160); bouche(c,mouth,t,0); c.restore(); c.restore()
def disque(c,x,y,r,t,v=1):
    ov(c,x,y,r,r,'#F2B632',max(5,r*.05)); [c.drawCircle(x,y,r*k,line('#B87D16',max(2,r*.018))) for k in(.86,.74,.62,.5)]
    a=t*150*v; [c.drawArc(skia.Rect.MakeLTRB(x-r*.8,y-r*.8,x+r*.8,y+r*.8),a+z,34,False,line('#FFF6C8',r*.09,180)) for z in(0,180)]; ov(c,x,y,r*.3,r*.3,'#FFF3C9',max(4,r*.04)); ov(c,x,y,r*.07,r*.07,OUT,0)
def sonde(c,x,y,s,t,mouth='smile',look=(0,0),wide=1.0,rot=0,brow=0):
    c.save(); c.translate(x,y); c.rotate(rot+2*math.sin(t*2)); c.scale(s,s)
    c.drawLine(-60,90,-400,190,line(OUT,18)); c.drawLine(-60,90,-400,190,line('#D7DCE4',8)); [c.drawLine(-120-i*70,108+i*20-24,-140-i*70,114+i*20+24,line(OUT,6)) for i in range(4)]
    c.drawLine(60,90,330,170,line(OUT,18)); c.drawLine(60,90,330,170,line('#D7DCE4',8)); rr(c,300,130,96,86,12,'#8A8896',7)
    poly(c,[(-120,60),(120,60),(150,130),(100,190),(-100,190),(-150,130)],'#E0A93C',8); disque(c,0,126,54,t)
    svg(c,'M -210 -40 Q -190 80 0 84 Q 190 80 210 -40 Z','#C9CFDB',8); ov(c,0,-40,212,120,'#FFFFFF',8); ov(c,0,-34,176,94,'#EDF1F7',0)
    c.save(); c.translate(look[0]*14,-30+look[1]*8)
    for d in(-1,1):
        ex=d*62; r=44*wide; c.drawOval(skia.Rect.MakeLTRB(d*122-20,18,d*122+20,42),fill('#FF8E93',150)); ov(c,ex,-14,r*.95,r,'#FFFFFF',5); ov(c,ex+look[0]*12,-14+look[1]*12,25,27,'#2B1A1F',0); ov(c,ex+look[0]*12-8,-24+look[1]*12,8,8,'#FFFFFF',0)
        if brow: c.drawLine(ex-d*24,-78,ex+d*26,-66,line('#5A6078',9))
    c.save(); c.translate(0,42); c.scale(.8,.8); bouche(c,mouth,t,0); c.restore(); c.restore(); c.restore()
def vaisseau(c,x,y,s,t,k=0,rot=0):
    """petit vaisseau rond ; k=0 noeud papillon, k=1 jupon"""
    h=['#8FE0FF','#FF9DB5'][k]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    for d in(-1,1): q=22*abs(math.sin(t*24+d)); poly(c,[(d*50-20,86),(d*50+20,86),(d*50,130+q)],'#FFB23C',4)
    if k: svg(c,'M -120 30 Q 0 60 120 30 L 170 96 Q 120 116 84 92 Q 42 120 0 92 Q -42 120 -84 92 Q -120 116 -170 96 Z','#FFFFFF',6)
    else: [poly(c,[(d*90,20),(d*180,80),(d*100,84)],'#4C8FC9',6) for d in(-1,1)]
    ov(c,0,0,124,94,h,7); c.drawArc(skia.Rect.MakeLTRB(-100,-76,100,76),200,50,False,line('#FFFFFF',11,200))
    for d in(-1,1): ov(c,d*44,-10,34,36,'#FFFFFF',5); ov(c,d*44+4,-6,19,21,'#2B1A1F',0); ov(c,d*44-3,-14,7,7,'#FFFFFF',0); c.drawOval(skia.Rect.MakeLTRB(d*82-16,18,d*82+16,38),fill('#FF6F7A',150)); k and c.drawLine(d*44+d*28,-34,d*44+d*42,-46,line(OUT,6))
    c.save(); c.translate(0,36); c.scale(.7,.7); bouche(c,'grin',t,0); c.restore()
    c.drawLine(0,-94,0,-138,line(OUT,8)); ov(c,0,-146,14,14,'#FFE14D' if math.sin(t*8)>0 else '#FF5C5C',5)
    if not k: svg(c,'M 0 84 L -40 62 L -40 106 Z','#C8433F',5); svg(c,'M 0 84 L 40 62 L 40 106 Z','#C8433F',5)
    c.restore()
def lustre(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,-600,0,0,line(OUT,8)); c.drawCircle(0,40,240,radial(0,40,240,'#FFF0B0',190))
    svg(c,'M -150 20 Q 0 120 150 20 Q 0 60 -150 20 Z','#FFD35C',6); [(rr(c,q-9,-22+abs(q)*-.06,18,44,4,'#FFFDF8',4),ov(c,q,-36-abs(q)*.06,9,15,'#FFB23C',3)) for q in(-140,-70,0,70,140)]; [ov(c,q,84-abs(q)*.4,9,14,'#D8F2FC',4) for q in(-90,-45,0,45,90)]; c.restore()
# ------------------------------------------------------------------ decors
def halle(c,bal=0):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1000,['#CFEDF7','#F6EFD8'] if not bal else ['#3A2A66','#B5607A']))
    for i in range(7):    # verriere
        x=i*180; c.drawLine(540,40,x*1.6-430,430,line('#FFFFFF' if not bal else '#FFD98A',9,200))
    for q in(0,1,2): svg(c,f'M -40 {470+q*4} Q 540 {60+q*120} 1120 {470+q*4}',None,16,OUT); svg(c,f'M -40 {470+q*4} Q 540 {60+q*120} 1120 {470+q*4}',None,8,'#6FA9A0' if not bal else '#E9B64C')
    rr(c,-20,460,1120,44,0,'#FFF6E6' if not bal else '#F3D9A0',6)
    for y,hh in((504,250),(790,210)):
        for i in range(7): x=-60+i*180; rr(c,x+34,y+16,112,hh+40,56,'#7FB9C9' if not bal else '#6A3F86',6); rr(c,x-12,y,38,hh+50,6,'#FFFDF8' if not bal else '#F6E3C5',6)
        rr(c,-20,y+hh,1120,36,0,'#FFF6E6' if not bal else '#F3D9A0',6)
        for i in range(28): rr(c,i*40+6,y+hh-46,12,46,4,'#6FA9A0' if not bal else '#E9B64C',3)
        rr(c,-20,y+hh-56,1120,14,4,'#6FA9A0' if not bal else '#E9B64C',4)
    c.drawRect(skia.Rect.MakeLTRB(0,1034,W,H),grad(1034,H,['#EAD9B8','#CDB48C'])); c.drawLine(0,1034,W,1034,line(OUT,6))
def bassin(c,t,y0=1110):
    poly(c,[(60,y0),(1020,y0),(1300,1980),(-220,1980)],grad(y0,1920,['#7AD3F0','#2F93CF']),10); poly(c,[(60,y0),(1020,y0),(1034,y0+30),(46,y0+30)],'#FFFFFF',6)
    for i in range(26):
        x=(i*197+40*math.sin(t*1.4+i))%1000+20; y=y0+70+(i*83)%700; w=40+(y-y0)*.08; svg(c,f'M {x} {y} Q {x+w/2} {y-13} {x+w} {y} Q {x+w*1.5} {y+13} {x+w*2} {y}',None,6,'#DDF5FD')
def echelle(c,x,y):
    for d in(0,70): p=parse(f'M {x+d} {y+150} L {x+d} {y-40} Q {x+d} {y-100} {x+d+44} {y-100} L {x+d+44} {y+10}'); c.drawPath(p,line(OUT,20)); c.drawPath(p,line('#D7DCE4',10))
    [c.drawLine(x,y+q,x+70,y+q,line(OUT,12)) for q in(40,90)]
def plouf(c,x,y,u,s=1):
    if not 0<u<1: return
    k=ease(u*1.8); f=1-max(0,u-.5)*2
    for i in range(18):
        a=math.pi*(.08+.84*i/17); r=(300+90*math.sin(i*2.7))*s*k; X=x+math.cos(a)*r; Y=y-math.sin(a)*r*1.35+260*u*u*s; ov(c,X,Y,24*s*f+2,32*s*f+2,'#DDF5FD',5,'#2F93CF')
    ov(c,x,y,260*s*k,46*s*k,fill('#FFFFFF',int(170*f)),0)
def vienne(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1150,['#6E7FA6','#C5CDE0']))
    poly(c,[(700,1100),(700,560),(760,300),(820,560),(820,1100)],'#5E6788'); [rr(c,736,y,48,80,24,'#3C4463',5) for y in(620,760)]
    random.seed(31); x=-30
    for w,h,k in((210,430,'#A98F96'),(190,520,'#8C9AB8'),(200,400,'#B9A58E'),(180,480,'#9C8AA8'),(210,430,'#8FA39C'),(200,510,'#B0938A')):
        rr(c,x,1150-h,w,h+40,4,k); poly(c,[(x-14,1150-h),(x+w+14,1150-h),(x+w-30,1150-h-100),(x+30,1150-h-100)],'#6A5663'); poly(c,[(x+26,1150-h-90),(x+w-26,1150-h-90),(x+w-34,1150-h-118),(x+34,1150-h-118)],'#FFFFFF',5)
        for a in range(3):
            for b in range(3): rr(c,x+22+a*(w-44)/3,1150-h+36+b*118,38,66,6,'#FFE28A' if random.random()<.3 else '#4A5474',4)
        x+=w-4
    c.drawRect(skia.Rect.MakeLTRB(0,1170,W,H),grad(1170,H,['#F4F7FC','#B9C6DE'])); c.drawLine(0,1170,W,1170,line(OUT,6)); [ov(c,x,y,r,r*.3,'#FFFFFF',0) for x,y,r in((200,1300,190),(820,1360,220),(420,1640,260),(960,1760,200))]
def neige(c,t,n=60):
    for i in range(n): x=(i*173+30*math.sin(t+i))%W; y=(i*211+t*(130+i%5*30))%1900; c.drawCircle(x,y,5+i%4*2,fill('#FFFFFF',220))
def poste(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#5C7A6B','#93AE94'])); [c.drawLine(x,0,x,1100,line('#FFFFFF',12,24)) for x in range(40,W,90)]
    rr(c,-20,960,1120,250,0,'#7A5038',7); [rr(c,q,990,160,190,8,'#8E6146',5) for q in range(20,1000,186)]
    rr(c,70,420,300,330,12,'#5A3A2E',7); rr(c,92,442,256,286,6,grad(442,728,['#1D2450','#6C5B94'])); [ov(c,x,y,4,4,'#FFFFFF',0) for x,y in((140,500),(220,480),(300,560),(180,610))]; c.drawLine(220,442,220,728,line('#5A3A2E',12)); c.drawLine(92,585,348,585,line('#5A3A2E',12)); rr(c,54,744,332,26,8,'#FFFFFF',6)
    for i in range(4): x=740+i*76; ov(c,x,500,20,20,'#D7DCE4',5); rr(c,x-7,516,14,96,3,'#D7DCE4',4)
    rr(c,700,450,340,18,6,'#5A3A2E',5); horloge(c,860,760,74,22); planches(c,1210,'#A87048','#6E4634')
def etoil(c,n=130,seed=3):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#0B0F2E','#2A1E5C','#4A2A6E'])); 
    for x,y,r,k in((200,520,420,'#6A4AC0'),(900,1200,520,'#C04A8A'),(800,300,300,'#2F7FC0')): c.drawCircle(x,y,r,radial(x,y,r,k,90))
    etoiles(c,n,seed,1920,255); random.seed(seed+1)
    for i in range(14): x,y,r=random.uniform(30,1050),random.uniform(230,1850),random.uniform(12,24); poly(c,[(x,y-r),(x+r*.25,y-r*.25),(x+r,y),(x+r*.25,y+r*.25),(x,y+r),(x-r*.25,y+r*.25),(x-r,y),(x-r*.25,y-r*.25)],'#FFF3C9',0)
def terre(c,x,y,r):
    c.drawCircle(x,y,r*1.22,radial(x,y,r*1.22,'#8FE0FF',170)); ov(c,x,y,r,r,'#4FA3DA',8); c.save(); p=skia.Path(); p.addCircle(x,y,r-4); c.clipPath(p,True)
    for a,b,q,z in((-.5,-.55,.5,.3),(-.25,-.25,.34,.3),(.45,-.3,.42,.44),(.3,.3,.3,.36),(-.55,.4,.3,.3)): ov(c,x+a*r,y+b*r,q*r,z*r,'#7FC46B',5,'#3F7436')
    [ov(c,x+a*r,y+b*r,.34*r,.07*r,fill('#FFFFFF',210),0) for a,b in((-.3,-.7),(.5,-.05),(-.2,.1),(.2,.65))]; c.restore()
def planete(c):
    etoil(c,120,8); ov(c,900,640,92,92,'#F2A65A',7); c.save(); c.translate(900,640); c.scale(.76,.76); c.rotate(-18); c.drawArc(skia.Rect.MakeLTRB(-210,-44,210,44),-20,220,False,line(OUT,26)); c.drawArc(skia.Rect.MakeLTRB(-210,-44,210,44),-20,220,False,line('#FFE0A0',14)); c.restore(); ov(c,130,620,46,46,'#8FE0C0',6)
    svg(c,'M -20 1180 Q 300 1090 560 1160 Q 840 1090 1100 1170 L 1100 1960 L -20 1960 Z',grad(1120,H,['#5FC0A8','#2A6E78']),8); [(ov(c,x,y,r,r*.36,'#3F9A90',6)) for x,y,r in((130,1260,70),(900,1300,100),(520,1640,140),(960,1720,90),(120,1750,110))]
def expo(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1100,['#8ED0F2','#FDEBC8'])); [ov(c,x,y,r,r*.6,fill('#FFFFFF',230),0) for x,y,r in((130,420,70),(220,400,90),(930,360,80))]
    svg(c,'M 60 1160 L 60 760 Q 60 420 540 420 Q 1020 420 1020 760 L 1020 1160 Z','#BFE6EE',9)
    for q in(0,1,2,3): svg(c,f'M {60+q*120} 1160 L {60+q*120} {770-q*4} Q {60+q*120} {430+q*22} 540 {430+q*22} Q {1020-q*120} {430+q*22} {1020-q*120} {770-q*4} L {1020-q*120} 1160',None,9,'#5E8C9C')
    for y in(620,780,940): c.drawLine(66,y,1014,y,line('#5E8C9C',8))
    rr(c,330,440,420,100,14,'#C8604A',7); text(c,'PARIS 1867',540,510,62,'#FFF3C9')
    for i,x in enumerate((90,240,840,990)): c.drawLine(x,480,x,330,line(OUT,9)); svg(c,f'M {x} 330 Q {x+30} 312 {x+50} 334 Q {x+70} 350 {x+90} 334 L {x+90} 386 Q {x+60} 404 {x+44} 386 Q {x+24} 368 {x} 386 Z',['#C8433F','#FFD35C','#4C8FC9','#8FCB7A'][i],5)
    c.drawRect(skia.Rect.MakeLTRB(0,1150,W,H),grad(1150,H,['#F0DDB8','#C9A97C'])); c.drawLine(0,1150,W,1150,line(OUT,6))
def cine(c):
    c.drawRect(skia.Rect.MakeWH(W,H),fill('#1C1430')); c.drawCircle(540,760,900,radial(540,760,900,'#5A4AA0',120)); rr(c,60,430,960,690,18,'#0B0F2E',12)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(66,436,1014,1114)); c.translate(0,-60); etoil(c,120,5); terre(c,860,1190,230); c.restore(); c.drawRoundRect(skia.Rect.MakeXYWH(60,430,960,690),18,18,line('#E9C46A',10))
    for d,X in((1,-20),(-1,1100)): svg(c,f'M {X} 200 L {X+d*110} 200 Q {X+d*140} 700 {X+d*70} 1250 L {X} 1250 Z','#B5303A')
def spect(c,t):
    for r,(y,s,n) in enumerate(((1330,.62,6),(1560,.80,5),(1800,1.0,4))):
        for i in range(n):
            x=(i+.5+(r%2)*.0)*W/n; q=10*math.sin(t*2*math.pi/BAR+i); rr(c,x-90*s,y-40,180*s,400,40,'#7E1F2A',7); ov(c,x+q,y-70*s,74*s,70*s,['#3A2A35','#5A3A2E','#2B2A38','#7A4B2E'][(i+r)%4],6)
def colline(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1150,['#0F1440','#3A3A8C','#C97A9A'])); etoiles(c,150,12,900,255); svg(c,'M -20 1120 Q 260 960 560 1080 Q 830 980 1100 1100 L 1100 1300 L -20 1300 Z','#3F4F8A',6); svg(c,'M -20 1230 Q 300 1130 620 1210 Q 860 1150 1100 1220 L 1100 1960 L -20 1960 Z',grad(1180,H,['#4C8A6A','#1F4A48']),7); random.seed(4)
    for i in range(40): x=random.uniform(0,W); y=random.uniform(1300,1880); svg(c,f'M {x} {y} Q {x+6} {y-20} {x+14} {y-34}',None,6,'#7CC09A')
def antenne(c,x,y,s,a,t):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-90,0),(90,0),(50,-300),(-50,-300)],'#C9CFDB',9); rr(c,-130,-30,260,60,12,'#8A93A8',8); [c.drawLine(-80+i*8,-40-i*80,80-i*8,-100-i*70,line(OUT,6)) for i in range(3)]; rr(c,-26,-150,52,80,8,'#5A6078',6)
    c.translate(0,-310); c.rotate(a); svg(c,'M -330 -130 Q -250 70 0 76 Q 250 70 330 -130 Z','#D7DCE4',10); ov(c,0,-130,332,86,'#FFFFFF',10); ov(c,0,-122,270,60,'#E3E9F3',0); [c.drawLine(q*200,-120,0,-330,line(OUT,11)) for q in(-1,0,1)]; ov(c,0,-340,34,34,'#C8433F',7); k=.5+.5*math.sin(t*12); c.drawCircle(0,-340,120,radial(0,-340,120,'#FFE14D',int(200*k))); c.restore()
def riviere(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,900,['#FFC9A0','#FFF1D6'])); ov(c,540,760,150,150,'#FFF7D0',0); svg(c,'M -20 900 Q 200 700 420 870 Q 700 690 1100 880 L 1100 1100 L -20 1100 Z','#8FB7C8',6)
    svg(c,'M -20 980 Q 260 900 460 970 L 460 1960 L -20 1960 Z','#8FC47A',6); svg(c,'M 620 970 Q 860 890 1100 970 L 1100 1960 L 620 1960 Z','#8FC47A',6)
    svg(c,'M 470 960 Q 640 1080 420 1240 Q 60 1460 -60 1960 L 1140 1960 Q 1000 1500 700 1260 Q 700 1060 600 960 Z',grad(960,H,['#7AD3F0','#2F7FD0']),8)
    rr(c,820,760,150,190,6,'#F3E4C4',6); poly(c,[(800,770),(990,770),(895,640)],'#C8604A',6); rr(c,872,850,46,100,20,'#7A5A62',5)
    for x,y in((120,960),(210,940),(300,968)): ov(c,x,y-70,50,70,'#5E9B4C',6); rr(c,x-8,y-10,16,46,3,'#7A4F38',4)
def place(c):
    vienne(c); c.drawRect(skia.Rect.MakeWH(W,1172),fill('#141038',170)); etoiles(c,60,5,480)
    for x in(80,1000): rr(c,x-9,820,18,400,4,'#2B2A38',5); c.drawCircle(x,780,170,radial(x,780,170,'#FFE9A8',190)); rr(c,x-34,736,68,90,14,'#FFF3C9',6)
moteur.DEC.update(halle=halle,halle_bal=lambda c:halle(c,1),vienne=vienne,poste=poste,etoil=etoil,planete=planete,expo=expo,cine=cine,colline=colline,riviere=riviere,place=place)
# ------------------------------------------------------------------ scenes
def s1(c,t,d):
    tp=at(0,'piscine')-.12; cam(c,1.03+.05*t/d,540,1050); decor(c,'halle'); echelle(c,900,1120); bassin(c,t)
    y=1330+8*math.sin(t*3); poly(c,[(230,y-60),(770,y-60),(850,y+44),(150,y+44)],'#C98F5F',9); [c.drawLine(230+i*90-(40 if i==0 else 0)*0,y-58,150+i*116,y+42,line(OUT,5)) for i in range(1,6)]; poly(c,[(150,y+44),(850,y+44),(850,y+76),(150,y+76)],'#8A5A3A',8)
    couple(c,500,y,1.02,t+.12,'#FF7FA8'); gars(c,945,1165,.62,t,look=(-.8,.3),mouth='o',wide=1.2,brow=1,L=(-120,-240))
    u=(t-tp)/.9; X=195; Y=1405
    if t<tp: q=max(0,t-tp+.45)/.45; V(c,X,Y-0*q,.72,t,'smile',look=(.6,-.6),bouee=True,jambes=False)
    else: V(c,X,Y-60*math.sin(math.pi*min(1,u)),.80,t,'grin',look=(.4,-.4),wide=1.1,bouee=True,jambes=False,L=(-120,-110),R=(136,-90)); plouf(c,X+20,Y+60,u,1.0)
    notes(c,t+1,520,700,6,360,260,.9,.6,('#4FB4F0','#FFE14D','#FF9DB5'))
def t1(c,t): T_(c,'NÉE DANS\nUNE PISCINE ?!',300,1,112)
def s2(c,t,d):
    tc=at(1,"C'est")-.12; tr=at(1,'pour')-.1
    if t<tc:
        cam(c,1.0+.07*t,540,900); decor(c,'poste'); q=pop(t/.3); pose_(c,540,880,lambda:(rr(c,-290,-330,580,680,16,'#FFF6E0',9),[svg(c,f'M {-220} {-200+i*84} Q {-160} {-226+i*84} {-100} {-200+i*84} Q {-40} {-174+i*84} {20} {-200+i*84} Q {90} {-226+i*84} {190-(i%3)*60} {-200+i*84}',None,9,'#8E8B99') for i in range(6)],text(c,'?',0,190,420,'#C8433F',26,'#FFF6E0')),-5+3*math.sin(t*4),q); T_(c,'LES PAROLES ?',340,(t-at(1,'premières'))/.2,104); return
    v=t-tc; r=t>tr; cam(c,1.02+.05*v+.03*r,560,930); decor(c,'poste'); q=6*math.sin(t*26) if r else 0
    g(c,540,1330+q,1.42,t,top='#2F4A8C',bas='#2F4A8C',hair='court',hc='#5A3A2E',hat='casq',hatc=('#2F4A8C','#1C2C5C'),barbe='moustache',bc='#5A3A2E',mouth='grin' if r else 'smile',look=(0,.6) if not r else(0,-.2),wide=1.0,L=(-150,-120),R=(120+16*math.sin(t*16),-86) if not r else(150,-260),objR=lambda c:(c.rotate(24),poly(c,[(-6,20),(6,20),(20,-120),(-16,-130)],'#FFFFFF',5)),blink=r and int(t*5)%2==0,ombre=False); [ov(c,540+d_*0,1330-142*1.42+i*46,10,10,'#FFD35C',4) for d_ in(0,) for i in range(2)]
    rr(c,60,1210,960,54,12,'#8A5A3A',9); rr(c,100,1264,880,400,8,'#6E4634',8); poly(c,[(330,1206),(640,1206),(690,1236),(290,1236)],'#FFF6E0',6); bougie(c,890,1080,t)
    gars(c,140,1206,.62,t,look=(.8,-.3),mouth='grin' if r else 'o',wide=1.1,ombre=False)
    if r: [text(c,'HA !',x+10*math.sin(t*9+x),y-60*(t-tr),s_,'#FFE14D',18) for x,y,s_ in((250,640,90),(840,600,110),(190,840,70))]
    T_(c,'POUR FAIRE RIRE' if r else 'UN POLICIER !',340,(t-(tr if r else at(1,'policier')))/.2,100 if r else 118); flash(c,v,.14)
def s3(c,t,d):
    ta=at(2,"L'Autriche")-.1; tm=at(2,'le')-.12
    if t<ta: cam(c,1.14-.10*ease(t/2),540,900); decor(c,'vienne'); neige(c,t); [g(c,x+t*v_*40,1330,.72,t,top=k,bas='#4A4E5C',hat='mou',hatc=('#5A6078','#2B2A38'),echarpe='#C8433F',look=(v_*.7,.6),mouth='sad',walk=8,ph=i) for i,(x,k,v_) in enumerate(((230,'#6A5648',1),(850,'#5A6078',-1)))]; T_(c,'VIENNE',400,(t-.1)/.25,140,'#FFFFFF'); T_(c,'1867',560,(t-at(2,'1867'))/.25,170); return
    if t<tm:
        v=t-ta; cam(c,1.0+.05*v,540,960); decor(c,'vienne'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1A3C',90)); neige(c,t)
        for x,k,h in((250,'#8FA39C','chignon'),(540,'#6A5648','court'),(830,'#9C8AA8','court')): g(c,x,1400-10*abs(math.sin(t*2+x)),1.02,t,top=k,bas='#4A4E5C',hair=h,hc='#5A3A2E',cils=h=='chignon',jupe='#6E6A8C' if h=='chignon' else None,look=(0,.7),mouth='sad',brow=1,larmes=x==540,echarpe='#8E8B99',ph=x)
        q=ease((t-at(2,'perdre'))/.5); pose_(c,540,640,lambda:(c.drawLine(0,-150,0,180,line(OUT,22)),c.drawLine(0,-150,0,180,line('#8A5A3A',11)),svg(c,f'M 8 {-140+150*q} Q 90 {-170+190*q} 170 {-130+190*q} L 160 {0+170*q} Q 90 {-30+170*q} 8 {10+130*q} Z','#FFFFFF',7)),18*q); T_(c,'GUERRE PERDUE',330,(t-at(2,'perdre'))/.2,108,'#FFFFFF'); return
    v=t-tm; u=ease((t-at(2,'moral'))/.6); cam(c,1.0+.05*v,540,900); decor(c,'vienne'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1A3C',150)); neige(c,t)
    rr(c,430,470,150,790,75,'#FFFFFF',10); rr(c,474,520,62,640,31,'#E3E9F3',5); hh=lerp(560,6,u); rr(c,478,1160-hh,54,hh+20,24,'#FF5C5C',0); ov(c,505,1190,96,96,'#FF5C5C' if u<.8 else '#8FA7D8',9); [c.drawLine(590,540+i*150,630,540+i*150,line('#FFFFFF',9)) for i in range(5)]
    for d_ in(-1,1): ov(c,505+d_*34,1180,18,20,'#FFFFFF',4); ov(c,505+d_*34,1186,10,11,OUT,0)
    svg(c,'M 480 1232 Q 505 1212 530 1232',None,7); text(c,str(int(100*(1-u)))+' %',825,1130,112 if u<1 else 150,'#FF9A80' if u>.6 else '#FFFFFF',24); T_(c,'LE MORAL',340,v/.2,120,'#FFFFFF')
def s4(c,t,d):
    tv=at(3,'valse')-.15; tc=at(3,'pour')-.1; cam(c,1.0+.05*t/d+.02*beat(t)*(t>tv),540,960); decor(c,'scene_')
    rayons(c,540,700,t,'#FFE9A8',40); K=(('#2F3A5C','court','#3A2A2C','moustache','#3A2A2C'),('#5A3A5E','cotes','#B9B7C2','barbe','#B9B7C2'),('#2F5A4C','raide','#C98A3F',None,None),('#6A3A3A','court','#6B4226','barbe','#6B4226'),('#2F3A5C','boucles','#8E5A32','moustache','#8E5A32'))
    e=t>=at(3,'chante')-.1
    for i,(x,y,s) in enumerate(((330,1130,.80),(750,1130,.80),(170,1360,1.0),(540,1380,1.05),(910,1360,1.0))):
        k,h,hc,b,bc=K[i]; g(c,x,y-14*beat(t+i*.1)*e,s,t,top=k,bas='#2B2A38',hair=h,hc=hc,barbe=b,bc=bc or '#FFFFFF',cravate='#FFFFFF',pieds='#2B2A38',mouth='o' if e and math.sin(t*2*math.pi/BAR*1.5+i*.5)>-.3 else 'smile',look=(0,-.2),L=(-60,-120),R=(60,-120),objR=lambda c:(rr(c,-128,-46,136,70,6,'#FFF6E0',5),) if i>1 else None,blink=False)
    if t>tv: V(c,540,690,.92*pop((t-tv)/.3)+.01,t,'grin',wide=1.05,jambes=True)
    if t>tc: confetti(c,t,50); [pose_(c,x,y,lambda:(svg(c,'M -90 -10 Q -80 -60 0 -36 Q 80 -60 90 -10 Q 80 50 34 30 Q 0 10 -34 30 Q -80 50 -90 -10 Z',k,7),[ov(c,q,-4,20,14,'#2B1A1F',4) for q in(-44,44)],[poly(c,[(q,-40),(q-16,-110),(q+18,-46)],'#FFE14D',5) for q in(-40,0,40)]),r+8*math.sin(t*4),pop((t-tc)/.25)) for x,y,k,r in((200,620,'#FF5C7A',-16),(880,620,'#4FB4F0',16))]
    elif t<tv: notes(c,t,540,900,7,460,330,.9,.7)
    T_(c,'CARNAVAL !' if t>tc else 'JOHANN STRAUSS',340,(t-(tc if t>tc else at(3,'Johann')))/.2,130 if t>tc else 100)
def s5(c,t,d):
    tb=at(4,'un')-.1; tt=at(4,'transformé')-.05; to=at(4,'on')-.1
    if t<tb: cam(c,1.0+.06*t,540,900); decor(c,'halle'); bassin(c,t); echelle(c,880,1120); gars(c,540,1130,.95,t,look=(.7*math.sin(t*4),-.3),mouth='smallo',wide=1.15,brow=1,R=(130,-280),L=(-130,-280)); T_(c,'LA SALLE ?',340,(t-.05)/.2,130); return
    if t<to:
        u=ease((t-tt)/1.0); v=t-tb; cam(c,1.0+.04*v,540,980); decor(c,'halle')
        if u>0: c.saveLayerAlpha(None,int(255*u)); decor(c,'halle_bal'); c.restore()
        bassin(c,t); 
        for i,(x,y,k) in enumerate(((250,1270,'#FF9DB5'),(560,1210,'#8FCB7A'),(840,1290,'#FFD35C'))):
            if u<.7: Y=y+8*math.sin(t*3+i)+u*200; c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,W,Y+4)); g(c,x,Y+150,.78,t,top='#C8433F',raye='#FFFFFF',bas='#C8433F',hair=('court','cotes','frange')[i],hc=('#3A2A2C','#B9B7C2','#C98A3F')[i],barbe='moustache' if i<2 else None,bc=('#3A2A2C','#B9B7C2')[min(i,1)],mouth='grin',look=(math.sin(t*2+i),-.2),L=(-130,-160),R=(130,-160-40*math.sin(t*8+i)),ombre=False); c.restore(); ov(c,x,Y,110,20,fill('#FFFFFF',150),0)
        if u>0:   # le plancher glisse par-dessus
            c.save(); c.translate(-1500*(1-u),0); poly(c,[(-20,1090),(1100,1090),(1400,1980),(-320,1980)],grad(1090,H,['#D89A5A','#9A6038']),9); [c.drawLine(540+(q-540)*1.0,1090,540+(q-540)*2.0,1960,line(OUT,5,130)) for q in range(-60,1200,110)]; c.restore(); [lustre(c,x,lerp(-300,y,u),s,t) for x,y,s in((250,560,.8),(830,560,.8),(540,650,1.0))]
        T_(c,"L'HIVER : SALLE DE BAL" if t>tt else 'UN BAIN PUBLIC !',340,(t-(tt if t>tt else tb))/.2,78 if t>tt else 104,'#FFE14D' if t>tt else '#FFFFFF'); flash(c,v,.13); return
    v=t-to; cam(c,1.04+.05*v+.012*beat(t),540,980); decor(c,'halle_bal'); poly(c,[(-20,1090),(1100,1090),(1400,1980),(-320,1980)],grad(1090,H,['#D89A5A','#9A6038']),9); [c.drawLine(540+(q-540),1090,540+(q-540)*2,1960,line(OUT,5,130)) for q in range(-60,1200,110)]
    [lustre(c,x,y,s,t) for x,y,s in((250,560,.8),(830,560,.8))]; couple(c,250,1190,.62,t,'#8FCB7A',.3); couple(c,830,1190,.62,t,'#FFD35C',.7,'#C98A3F'); couple(c,540,1352,1.0,t,'#FF7FA8',0); confetti(c,t,36)
    if t>at(4,'on',1)-.05: [text(c,'HA HA !',x,y-50*(t-to),62,'#FFFFFF',16) for x,y in((215,800),(865,760))]
    T_(c,'ON DANSE !',340,v/.2,130); flash(c,v,.13)
def s6(c,t,d):
    td=at(5,'dans')-.15
    if t<td: cam(c,1.0+.10*t/td,540,900); decor(c,'noir'); rayons(c,540,860,t,'#4FB4F0',60); V(c,690,900,1.25,t,'smallo',look=(-.5,0),wide=1.1,brow=1); gars(c,260,1390,1.1,t,look=(.7,-.4),mouth='talk',wide=1.1,brow=1,R=(130,-260)); [text(c,'?',x,y+16*math.sin(t*4+x),s_,'#FFE14D',22) for x,y,s_ in((200,650,150),(900,640,190),(480,560,110))]; T_(c,'MAIS COMMENT...',340,(t-.1)/.2,104,'#FFFFFF'); return
    v=t-td; u=ease(v/.6); decor(c,'etoil'); cam(c,1.0+.04*v,540,900); terre(c,540,lerp(1500,1830,u),520); X,Y=540,lerp(1250,880,u); [c.drawLine(X+q,Y+190,X+q*1.3,Y+190+560*u,line('#8FE0FF',16,130)) for q in(-70,0,70)]
    V(c,X,Y,1.35,t,'o',look=(0,.5),wide=1.25,brow=1,scaph=True,L=(-150,-60),R=(150,-60)); T_(c,"DANS L'ESPACE ?!",350,v/.2,112); flash(c,v,.2)
def violon(c,x,y,s,t,k,h,hc,jp=None,ph=0):
    b=40*math.sin(t*2*math.pi/BAR*1.5+ph); g(c,x,y,s,t,top=k,bas='#2B2A38',hair=h,hc=hc,cravate='#FFFFFF' if not jp else None,jupe=jp,cils=bool(jp),mouth='grin',look=(-.4,.1),tilt=3*math.sin(t*3+ph),L=(-120,-180),R=(-40+b,-168-b*.3),blink=False)
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.translate(-78,-186); c.rotate(-22); ov(c,18,0,44,30,'#B5602F',6); ov(c,-30,0,34,24,'#B5602F',6); rr(c,-128,-7,84,14,4,'#3A2A2C',5); c.restore(); c.drawLine(-120+b,-250-b*.3,-20+b,-150-b*.3,line(OUT,9)); c.drawLine(-120+b,-250-b*.3,-20+b,-150-b*.3,line('#FFF6E0',4)); c.restore()
def s7(c,t,d):
    ts=at(6,'sans')-.12; tj=at(6,'juste')-.1; te=at(6,'et')-.1
    if t<ts:
        cam(c,1.0+.05*t,540,900); decor(c,'expo'); x=lerp(-200,540,ease(t/1.3)); V(c,x,1010,1.35,t,'grin',look=(.6,0),valise=True,L=(-150,60)); gars(c,900,1390,.85,t,look=(-.8,-.2),mouth='grin',R=(120,-280+20*math.sin(t*9))); return
    if t<tj:
        v=t-ts; u=ease((v-.35)/.4); cam(c,1.0+.05*v,540,900); decor(c,'expo'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#2A1C3A',110))
        for d_ in(-1,1): c.save(); c.translate(540+d_*190*u,870+160*u*u); c.rotate(d_*22*u); c.clipPath(parse('M -20 -400 L 330 -400 L 330 400 L 12 400 L -16 300 L 14 200 L -16 100 L 14 0 L -16 -100 L 14 -200 L -16 -300 Z' if d_>0 else 'M 12 400 L -16 300 L 14 200 L -16 100 L 14 0 L -16 -100 L 14 -200 L -16 -300 L 12 -400 L -330 -400 L -330 400 Z'),True); rr(c,-280,-330,560,660,14,'#FFF6E0',9); text(c,'PAROLES',0,-220,94,'#C8433F'); [c.drawLine(-210,-130+i*78,210-(i%3)*70,-130+i*78,line('#8E8B99',12)) for i in range(6)]; c.restore()
        T_(c,'SANS LES PAROLES',350,v/.2,96,'#FFFFFF'); return
    if t<te:
        v=t-tj; cam(c,1.0+.05*v,540,980); decor(c,'expo'); violon(c,280,1190,.78,t,'#2F3A5C','court','#5A3A2E',ph=0); violon(c,790,1190,.78,t,'#5A3A5E','boucles','#8E5A32',ph=.6); violon(c,190,1400,.95,t,'#2F5A4C','cotes','#B9B7C2',ph=1.1); violon(c,900,1400,.95,t,'#6A3A3A','raide','#C98A3F',ph=1.7); V(c,540,1090,1.05,t,'talk',look=(0,-.2),L=(-150,-90+60*math.sin(t*9)),R=(150,-90-60*math.sin(t*9))); notes(c,t,540,900,8,460,330,.9,.8); T_(c,"JUSTE L'ORCHESTRE",350-60*0,v/.2,92); flash(c,v,.13); return
    v=t-te; cam(c,1.03+.06*v+.015*beat(t),540,960); decor(c,'expo'); rayons(c,540,820,t,'#FFE14D',90); confetti(c,t,60)
    for i in range(6): x=100+i*176; j=60*abs(math.sin(t*7+i*1.3)); (dame if i%2 else mons)(c,x,1385+(i%2)*20-j,.66,t,mouth='grin',look=(0,-.7),L=(-120,-300),R=(120,-300),ph=i,**({'rb':['#FF9DB5','#8FCB7A','#FFD35C'][i//2]} if i%2 else {})); q=(t*1.1+i*.17)%1; pose_(c,x+40*math.sin(i*3),1000-420*math.sin(math.pi*q),lambda:(rr(c,-34,-60,68,58,6,'#2B2A38',5),rr(c,-54,-8,108,14,6,'#2B2A38',5)),q*360,.9)
    V(c,540,850-40*beat(t),1.5,t,'grin',wide=1.1,L=(-160,-110),R=(160,-110))
    T_(c,"C'EST LA FOLIE !",350,(t-at(6,"c'est"))/.2,116); flash(c,v,.15)
def valseurs(c,x,y,s,t,r=230):
    a=2*math.pi*t/(BAR*2); L=[(math.sin(a),0,a),(math.sin(a+math.pi),1,a+math.pi)]
    for z,k,q in sorted(L): vaisseau(c,x+r*math.cos(q),y+r*.38*math.sin(q)-14*beat(t),s*(1+.16*z),t,k,14*math.sin(q+.6))
def s8(c,t,d):
    tf=at(7,'un',1)-.12; tl=at(7,'la')-.12
    if t<tf: cam(c,1.0+.06*t,540,900); decor(c,'noir'); rayons(c,540,860,t,'#8E8BFF',60); v=min(1,t/.9); n=int(lerp(1867,1968,ease(v))); q=(t*6)%1; rr(c,190,640,700,430,30,'#FFFDF8',11); rr(c,190,640,700,96,30,'#C8433F',10); text(c,str(n),540,985,230,'#3B2A2E'); T_(c,'UN SIÈCLE PLUS TARD',360,.3+t/.2,84,'#FFFFFF'); gars(c,170,1420,.8,t,look=(.7,-.5),mouth='o',wide=1.15); return
    if t<tl:
        v=t-tf; cam(c,1.0+.09*v,540,800); decor(c,'cine'); c.save(); c.clipRect(skia.Rect.MakeLTRB(66,436,1014,1114)); valseurs(c,540,760,1.0,t); c.restore(); poly(c,[(500,1960),(580,1960),(1014,1114),(66,1114)],fill('#FFF3C9',26),0); spect(c,t); T_(c,'AU CINÉMA',340,v/.2,120); flash(c,v,.13); return
    v=t-tl; decor(c,'etoil'); cam(c,1.0+.05*v,540,900); terre(c,200,1560,330); valseurs(c,540,1100,1.05,t,270); notes(c,t,540,1000,8,480,520,.9,.6,C4); V(c,540,720,1.25,t,'grin',scaph=True,wide=1.05); T_(c,'MUSIQUE DES ÉTOILES',340,v/.2,84); flash(c,v,.2)
def s9(c,t,d):
    ts=at(8,'une')-.1; td=at(8,'un',1)-.1; tx=at(8,'pour')-.05; te=at(8,'et')-.12; tn=at(8,"n'est")-.05
    if t<ts: decor(c,'noir'); cam(c,1.0+.05*t,540,900); rayons(c,540,860,t,'#FF9A80',50); pose_(c,540,880,lambda:text(c,'1977',0,110,340,'#FFE14D',34),-4+2*math.sin(t*5),pop((t-at(8,'1977')+.1)/.3)); gars(c,190,1410,.9,t,look=(.6,-.5),mouth='o',wide=1.15,brow=1); V(c,890,1230,.9,t,'smallo',look=(-.4,-.6)); T_(c,'SAUF QUE...',340,(t-.05)/.2,120,'#FFFFFF'); return
    if t<td: v=t-ts; decor(c,'etoil'); terre(c,120,1700,480); u=ease(v/.9); sonde(c,lerp(200,620,u),lerp(1250,820,u),1.1,t,'grin',look=(.6,-.4),rot=-10); T_(c,'UNE SONDE PART',340,v/.2,104,'#FFFFFF'); flash(c,v,.13); return
    if t<tx: v=t-td; decor(c,'etoil'); rayons(c,540,860,t,'#FFE14D',60); disque(c,540,860,330*pop(v/.25)+1,t); T_(c,"UN DISQUE D'OR",340,v/.2,112); flash(c,v,.13); return
    if t<te: v=t-tx; cam(c,1.0+.05*v,540,960); decor(c,'planete'); disque(c,540,720+10*math.sin(t*4),150,t); [alien(c,x,1390,s_,t,h,h2,'grin' if i else 'o',look=((540-x)/500,-.8),L=(-180,-300),R=(180,-300)) for i,(x,s_,h,h2) in enumerate(((200,.80,'#A77BE8','#C9A8F5'),(880,.80,'#F2935A','#FFC79A'),(540,.95,'#6FC46B','#A8E89A')))]; T_(c,'POUR EUX !',340,v/.2,124); flash(c,v,.13); return
    v=t-te; e=t>tn; cam(c,1.0+.06*v,540,960); decor(c,'colline'); q=max(0,v-.1); sonde(c,760+120*q,640-90*q,.55,t,'smile',look=(.6,-.6),rot=-14); [c.drawCircle(560-i*70+100*q,740+i*50-70*q,22-i*3,fill('#FFFFFF',150-i*25)) for i in range(5)]
    V(c,400,1160,1.55,t,'o' if not e else 'sad',look=(.7,-.8),wide=1.2,brow=1,larmes=e,valise=True,L=(-160,60),R=(170,-140) if not e else None); gars(c,890,1410,.85,t,look=(-.8,-.2),mouth='o',wide=1.25,brow=1)
    T_(c,'PAS DESSUS !' if e else 'ET LA VALSE ?',340,(t-(tn if e else te))/.2,128,'#FF7A6A' if e else '#FFFFFF')
def s10(c,t,d):
    ta=at(9,'une')-.1; tl=at(9,"l'envoie")-.1; tv=at(9,'à')-.1
    if t<ta: decor(c,'colline'); cam(c,1.0+.05*t,540,900); rayons(c,540,860,t,'#8FE0FF',50); pose_(c,540,880,lambda:text(c,'2025',0,110,340,'#8FE0FF',34),4+2*math.sin(t*5),pop((t-at(9,'2025')+.15)/.3)); V(c,220,1240,.95,t,'smallo',look=(.6,-.6),wide=1.1); T_(c,'ALORS...',340,t/.2,120,'#FFFFFF'); return
    if t<tv:
        cam(c,1.0+.03*(t-ta),540,960); decor(c,'colline'); u=max(0,(t-tl)/.55); a=lerp(-30,26,ease((t-ta)/.8)); antenne(c,430,1400,1.12,a,t)
        q=math.radians(a); ox,oy=430+math.sin(q)*250,1400-347-math.cos(q)*250
        if u>0:
            for i in range(6): z=((t-tl)*1.5+i/6)%1; r=z*1100; X,Y=ox+math.sin(q)*r,oy-math.cos(q)*r; c.save(); c.translate(X,Y); c.rotate(a); c.drawArc(skia.Rect.MakeLTRB(-60-r*.25,-30,60+r*.25,60),200,140,False,line('#8FE0FF',16,int(255*(1-z)))); c.restore()
            r=min(1500,u*u*620); V(c,ox+math.sin(q)*r,oy-math.cos(q)*r,1.0-.3*min(1,u*.6),t,'o',wide=1.25,rot=a,L=(-120,-120),R=(120,-120))
        else: V(c,ox,oy-60,.85,t,'grin',look=(0,-.8),rot=a*.5)
        gars(c,900,1415,.8,t,look=(-.4,-.9),mouth='o' if u<=0 else 'grin',wide=1.15,R=(120,-300)); T_(c,"L'ENVOL !" if u>0 else 'UNE ANTENNE GÉANTE',340,(t-(tl if u>0 else ta))/.2,130 if u>0 else 86); flash(c,t-ta,.13); return
    v=t-tv; decor(c,'etoil'); vite(c,t); V(c,540+14*math.sin(t*30),900+10*math.sin(t*37),1.5,t,'o',look=(0,-.5),wide=1.3,rot=12,L=(-150,80),R=(150,80),scaph=True); T_(c,'300 000 KM/S',350,v/.2,120); flash(c,v,.2)
def vite(c,t,a=60):
    for i in range(34):
        q=(t*2.6+i*.137)%1; X=(i*167)%1300-60; Y=-300+q*2500; dx=-math.tan(math.radians(12))*260; c.drawLine(X-(Y-900)*.21,Y,X-(Y-900)*.21-55,Y+260,line(['#FFFFFF','#8FE0FF','#FFE14D'][i%3],6+i%3*4,120))
def s11(c,t,d):
    te=at(10,'elle')-.1; tp=at(10,'partie')-.1
    if t<te: decor(c,'etoil'); rayons(c,540,860,t,'#8FE0FF',40); horloge(c,540,860,250,(t*110)%60); v=int(23*ease((t-.05)/.9)); T_(c,f'{v} HEURES',340,1,130); V(c,840,1210,.7,t,'talk',look=(-.5,-.5),scaph=True); return
    if t<tp:
        v=t-te; u=v/(tp-te); decor(c,'etoil'); 
        for i in range(16): y=(i*131)%1500+260; x=1200-((t*1900+i*317)%1600); c.drawLine(x,y,x+230,y,line('#FFFFFF',5+i%3*3,110))
        sonde(c,560,1130,1.15,t,'o',look=(lerp(-.9,.9,ease(u*1.2)),-.6),wide=1.25,brow=1,rot=-3); x=lerp(-260,1000,ease(u*1.05)); [c.drawLine(x-150-60*i,700+q,x-420-60*i,700+q,line('#4FB4F0',18,150)) for i,q in enumerate((-60,0,60))]; V(c,x,700,1.15,t,'grin',look=(-.2,.6),wide=1.1,rot=14,scaph=True,R=(130,-60)); T_(c,'DOUBLÉE !',340,(t-at(10,'double'))/.2,150); flash(c,v,.13); return
    v=t-tp; decor(c,'etoil'); cam(c,1.0+.05*v,540,900); sonde(c,330,1130,.95,t,'sad',look=(.8,-.6),wide=1.15,brow=1,rot=-3); V(c,800,820,1.15,t,'grin',look=(-.7,.6),scaph=True,R=(150,-130+20*math.sin(t*12)))
    for x,y,s_,k in((330,890,'1977','#FFFFFF'),(800,1080,'2025','#8FE0FF')): text(c,s_,x,y,92,k,20)
    T_(c,"PRESQUE 48 ANS !",350,(t-at(10,'48')+.1)/.2,100); flash(c,v,.13)
def s12(c,t,d):
    tl=at(11,'le')-.12; tm=at(11,'et')-.1; ta=at(11,"l'Autriche")-.12
    if t<tl: decor(c,'noir'); rayons(c,540,860,t,'#4FB4F0',90); cam(c,1.0+.1*t,540,900); V(c,540,900,1.7,t,'smallo' if t<.6 else 'smile',wide=1.15,look=(0,-.1)); T_(c,'SON NOM ?',350,(t-.05)/.2,140,'#FFFFFF'); return
    if t<tm:
        v=t-tl; cam(c,1.0+.05*v,540,960); decor(c,'riviere'); [svg(c,f'M {x} {y} Q {x+30} {y-14} {x+60} {y} Q {x+90} {y+14} {x+120} {y}',None,7,'#DDF5FD') for x,y in(((i*187+60*math.sin(t*2+i))%520+250,1330+(i*71)%520) for i in range(14))]
        V(c,540,1090+12*math.sin(t*3),1.25,t,'grin',wide=1.05); notes(c,t,540,1000,8,480,420,.9,.6,('#4FB4F0','#FFFFFF','#FFE14D')); T_(c,'LE BEAU',360,v/.18,130,'#FFFFFF'); T_(c,'DANUBE BLEU',530,(t-at(11,'Danube')+.08)/.2,146,'#7AD3FF'); flash(c,v,.25); return
    cam(c,1.0+.03*(t-tm),540,960); decor(c,'place'); [feu_art(c,x,y,r,((t-ta)*.85+ph)%1.25,h) for x,y,r,ph,h in((240,620,240,0,'#FFE14D'),(820,560,260,.45,'#FF9DB5'),(520,720,200,.8,'#8FE0FF'))] if t>ta else None
    if t<ta:
        v=t-tm; q=min(1,v/1.7); horloge(c,540,800,280,lerp(52,60,q)); neige(c,t,40); T_(c,'31 DÉCEMBRE',340,(t-at(11,'31')+.1)/.2,118,'#FFFFFF'); [couple(c,x,1400,.62,0,k,.02,mouth='smile') for x,k in((180,'#8FCB7A'),(900,'#FFD35C'))]
    else: neige(c,t,40); couple(c,210,1260,.66,t,'#8FCB7A',.3); couple(c,870,1260,.66,t,'#FFD35C',.7,'#C98A3F'); couple(c,540,1370,.98,t,'#4FB4F0',0); T_(c,'MINUIT !',340,(t-ta)/.2,150); flash(c,t-ta,.25)
def s13(c,t,d):
    ti=at(12,'ils')-.1; to=at(12,'ou')-.08; cam(c,1.0+.03*t/d,540,960); decor(c,'planete')
    if t<ti: gars(c,540,1400,1.3,t,look=(0,0),mouth='talk',wide=1.05,L=(-130,-260),R=(130,-260)); [alien(c,x,1330,.62,t,h,h2,'smallo',look=((540-x)/400,0)) for x,h,h2 in((150,'#A77BE8','#C9A8F5'),(930,'#F2935A','#FFC79A'))]; T_(c,'À TON AVIS ?',340,(t-.05)/.2,130); return
    q=2*math.pi*t/BAR; alien(c,290,1390+-30*abs(math.sin(q*1.5)),1.0,t,'#A77BE8','#C9A8F5','grin',look=(.2,-.2),rot=9*math.sin(q),L=(-190,-280+50*math.sin(q*1.5)),R=(190,-280-50*math.sin(q*1.5))); notes(c,t,290,960,5,220,260,.8,.7)
    T_(c,'DANSER',480,(t-at(12,'danser')+.1)/.2,96,'#B6F09A',x=290)
    if t>to: k=pop((t-to)/.25); c.save(); c.translate(800,1390); c.scale(k,k); alien(c,0,0,1.0,t,'#F2935A','#FFC79A','sad',ferme=True,L=(-158,-216),R=(158,-216),rot=3*math.sin(t*20)); c.restore(); T_(c,'OU PAS ?',480,(t-to)/.2,96,'#FF9A80',x=800)
    if t>d-1.45: V(c,545,800,.82*pop((t-d+1.45)/.25)+.01,t,'smallo',look=(0,.3),wide=1.15,brow=1,scaph=True); T_(c,'DIS-LE EN COMMENTAIRE',330,(t-d+1.45)/.2,72,'#FFFFFF')
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13]
def dessine(c,i,t):
    c.clear(0xFF000000); c.save(); SC[i](c,t,SD[i]); c.restore()
    if i==0: t1(c,t)
    finition(c,MO[i],t,ETIQ,70)
def rendu(i):
    n=round(SD[i]*30); f=f'{TR}/s{i+1:02d}.mp4'; tmp=f'{TR}/tmp{i+1:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-nostdin','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','pipe:0','-c:v','libx264','-crf',os.environ.get('CRF','22'),'-preset','medium','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    s=skia.Surface(W,H); c=s.getCanvas()
    for k in range(n): dessine(c,i,k/30); p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,f); return i
if __name__=='__main__':
    print('duree',round(sum(SD),2),[round(x,2) for x in ST])
    if MODE=='image':
        n=6; s=skia.Surface(W,H); c=s.getCanvas(); lst=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(len(SC)); pl=skia.Surface(324*n,576*len(lst)); pc=pl.getCanvas()
        for a,i in enumerate(lst):
            for k in range(n):
                dessine(c,i,(SD[i]-.05)*(k+(.0 if i==0 else .25))/(n-1+(0 if i==0 else .3))); pc.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(k*324,a*576,324,576),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        pl.makeImageSnapshot().save(f'{TR}/planche{lst[0]:02d}.png')
    elif MODE=='video':
        l=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
        with Pool(os.cpu_count()) as p: print(p.map(rendu,l,chunksize=1))
