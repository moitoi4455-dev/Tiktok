"""« Happy New Year » (ABBA) : la chanson de fete qui commence quand la fete est finie.
Usage : python3 nouvelan.py <voix> <travail> image|video [scenes]
Heroine reutilisable : la note N() ; compositeurs = un piano et une guitare vivants (aucune ressemblance avec de vraies personnes)."""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from commun import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="L'HISTOIRE D'UNE CHANSON"; TP=1.09
B=[(.0,"Cette 100|chanson 350|de 700|fête 780|commence... 1000|quand 1720|la 1950|fête 2050|est 2230|finie_! 2330"),
(.0,"Et 100|son 200|tout 450|premier 600|titre 1000|était 1300|une 1600|blague. 1750|Je 2450|te 2600|le 2700|dis 2800|à 3000|la 3080|fin_! 3170"),
(.13,"C'est 200|Happy 400|New 800|Year, 1050|du 1600|groupe 1780|ABBA. 2150|Tout 2950|le 3100|monde 3180|la 3400|croit 3500|joyeuse. 3700"),
(.09,"Mais 100|elle 200|raconte 400|le 780|matin 880|d'après : 1150|les 1400|verres 1550|vides, 1800|le 2350|ciel 2470|gris, 2750|et 3400|un 3650|gros 3750|coup 4020|de 4200|cafard. 4290"),
(.0,"Pourquoi 100|écrire 500|une 850|chanson 980|triste... 1350|pour 2400|le 2570|Nouvel 2670|An_? 3000"),
(.10,"Janvier 100|1980. 500|Dans 1700|un 1870|avion, 2000|les 2600|deux 2750|compositeurs 2950|ont 3650|une 3780|idée 3870|folle : 4080|une 4480|comédie 4580|musicale_! 5000"),
(.0,"Un 50|soir 150|de 480|réveillon, 580|des 1400|gens 1550|dans 1800|une 1950|pièce 2100|repensent 2450|au 2850|passé, 2950|et 3550|rêvent 3750|de 4080|l'avenir. 4180"),
(.10,"Sur 100|place, 230|ils 980|croisent 1100|un 1470|célèbre 1580|comique 2050|anglais. 2400|« Tu 3350|nous 3500|écris 3620|l'histoire_? » 3850|Réponse : 4550|NON_! 5000"),
(.0,"Le 50|spectacle 200|tombe 750|à 980|l'eau. 1080|Et 1850|il 2000|ne 2180|reste... 2300|qu'une 3250|seule 3550|chanson. 3850"),
(.11,"Le 100|plus 230|fou_? 400|Elle 1250|se 1400|demande 1480|ce 1770|qui 1880|nous 1980|attend, 2150|fin 2850|1989. 3080"),
(.07,"9 100|ans 250|plus 400|tard, 520|on 1150|a 1350|la 1450|réponse : 1550|le 2150|mur 2280|de 2620|Berlin 2750|tombe_! 3180"),
(.10,"Et 100|son 200|premier 380|titre, 680|alors_? 1150|« Papa, 2100|ne 2650|te 2850|saoule 3050|pas 3400|le 3600|jour 3750|de 3950|Noël_! » 4080"),
(.10,"Finalement, 180|elle 950|dit 1100|une 1280|chose 1380|toute 1650|simple : 1880|même 2280|un 2550|matin 2680|gris, 2950|on 3650|a 3850|le 3950|droit 4080|d'espérer. 4350"),
(.09,"Et 100|toi, 200|tu 950|souhaites 1080|quoi 1300|pour 1480|2027_? 1680|En 2650|un 2850|seul 2980|mot_! 3200")]
PAUSE={7:[(4.95,.35)],11:[(2.02,.55)]}
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N_=len(B); N=N_; CD=[clipdur(i) for i in range(N)]
DEB=[.05]+[.15]*(N-1); QUE=[.32]*(N-1)+[1.6]
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N)]; ST=[sum(SD[:i]) for i in range(N+1)]
def cale(i):
    ld,s=B[i][:2]; ws=[z.rsplit(' ',1) for z in s.split('|')]; d=[DEB[i]+max(0,(float(b)/1000-ld)/TP)+sum(l for p,l in PAUSE.get(i,[]) if float(b)/1000>p) for a,b in ws]
    r=[[d[j],d[j+1] if j+1<len(ws) else DEB[i]+CD[i]+.25,ws[j][0].replace('_',' ')] for j in range(len(ws))]
    for q in r: q[1]=min(q[1],q[0]+1.1)
    return r
MO=[cale(i) for i in range(N)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().lstrip('« ').startswith(mot.lower())][k]
BT=.5
G0=[0.]
def bt(t): return (t+G0[0])/BT
def sw(t): return math.sin(math.pi*bt(t))
def hop(t): return abs(math.sin(math.pi*bt(t)))
def rayons(c,x,y,t,h='#FFFFFF',a=46,n=14,r=1700):
    for i in range(n): q=i*2*math.pi/n+t*.35; poly(c,[(x,y),(x+r*math.cos(q),y+r*math.sin(q)),(x+r*math.cos(q+math.pi/n),y+r*math.sin(q+math.pi/n))],fill(h,a),0)
T_=titre
def fondc(c,a,b): c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,[a,b]))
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
def cotillon(c,x,y,s,a=0,k=('#FF5C7A','#FFE14D')):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); poly(c,[(-62,0),(62,0),(0,-150)],k[0],7); c.save(); p=skia.Path(); p.moveTo(-60,0); p.lineTo(60,0); p.lineTo(0,-148); p.close(); c.clipPath(p,True); [c.drawLine(-80,-30-q*44,80,-60-q*44,line(k[1],15)) for q in range(3)]; c.restore(); poly(c,[(-62,0),(62,0),(0,-150)],None,7); ov(c,0,-152,24,24,'#FFFFFF',6); svg(c,'M -66 0 Q 0 26 66 0',None,13,k[1]); c.restore()
def N(c,x,y,s,t,h='#FF6F91',h2='#E4486F',tilt=0,L=None,R=None,marche=0,chap=True,objL=None,objR=None,ombre=True,jambes=True,**k):
    """l'heroine : une croche avec un chapeau de fete (pieds en x,y)"""
    br=math.sin(t*3); c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-120,-16,120,22),fill('#20131C',60))
    c.rotate(tilt)
    if jambes:
        for d in(-1,1): up=max(0,math.sin(t*marche)*d)*26 if marche else 0; membre(c,d*44,-70,d*50,-16-up,main=False); ov(c,d*56,-10-up,36,18,'#FFFFFF',6)
    c.translate(0,br*3)
    svg(c,'M 108 -190 L 108 -560 Q 220 -530 250 -430 Q 262 -370 236 -320 Q 230 -410 136 -436 L 136 -170 Z',h2,8)
    L=L or(-176,-120+br*5); R=R or(182,-120-br*5); membre(c,-128,-176,*L,b=16); 
    if objL: c.save(); c.translate(*L); objL(c); c.restore()
    c.save(); c.translate(0,-186); c.rotate(-8); ov(c,0,0,160,132,h,8); c.drawArc(skia.Rect.MakeLTRB(-138,-112,138,112),190,58,False,line('#FFFFFF',12,130)); c.restore()
    membre(c,128,-160,*R,b=16)
    if objR: c.save(); c.translate(*R); objR(c); c.restore()
    if chap: cotillon(c,-46,-300,.86,-14)
    visage(c,t,y=-214,**k); c.restore()
def P(c,x,y,s,t,L=None,R=None,tilt=0,marche=0,h='#7A4AA8',ombre=True,**k):
    """le compositeur piano"""
    br=math.sin(t*3+1); c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-170,-16,170,24),fill('#20131C',60))
    c.rotate(tilt)
    for d in(-1,1): up=max(0,math.sin(t*marche)*d)*24 if marche else 0; membre(c,d*90,-70,d*92,-18-up,main=False); ov(c,d*98,-10-up,38,19,'#FFFFFF',6)
    c.translate(0,br*3); L=L or(-226,-130); R=R or(226,-130); membre(c,-150,-200,*L,h=h,w=34); membre(c,150,-200,*R,h=h,w=34)
    rr(c,-160,-420,320,360,22,h,8); rr(c,-180,-446,360,44,14,'#9566C6',8); rr(c,-172,-160,344,72,10,'#FFFFFF',7)
    for i in range(1,9): c.drawLine(-172+i*38.2,-160,-172+i*38.2,-88,line(OUT,4))
    for i in(1,2,4,5,6,8): rr(c,-172+i*38.2-11,-160,22,42,3,OUT,0)
    visage(c,t,y=-310,**k); c.restore()
def G(c,x,y,s,t,L=None,R=None,tilt=0,marche=0,h='#F2A541',ombre=True,**k):
    """le compositeur guitare"""
    br=math.sin(t*3+2); c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-140,-16,140,24),fill('#20131C',60))
    c.rotate(tilt)
    for d in(-1,1): up=max(0,math.sin(t*marche)*d)*24 if marche else 0; membre(c,d*56,-60,d*60,-18-up,main=False); ov(c,d*66,-10-up,38,19,'#FFFFFF',6)
    c.translate(0,br*3); rr(c,-26,-690,52,330,8,'#8A5232',7); [c.drawLine(-24,-640+q*42,24,-640+q*42,line('#FFE9A8',4)) for q in range(6)]; poly(c,[(-44,-770),(44,-770),(32,-680),(-32,-680)],'#6E3F2C',7); [ov(c,d*52,-750+q*36,11,10,'#FFFFFF',4) for d in(-1,1) for q in(0,1)]
    L=L or(-206,-130); R=R or(206,-130); membre(c,-128,-180,*L,h=h,w=34); membre(c,128,-180,*R,h=h,w=34)
    svg(c,'M 0 -430 Q 128 -440 128 -344 Q 128 -300 112 -278 Q 168 -230 168 -160 Q 168 -46 0 -46 Q -168 -46 -168 -160 Q -168 -230 -112 -278 Q -128 -300 -128 -344 Q -128 -440 0 -430 Z',h,8)
    [c.drawLine(q,-470,q,-392,line('#FFF6E0',3)) for q in(-12,0,12)]; rr(c,-52,-96,104,20,8,'#6E3F2C',5); visage(c,t,y=-250,**k); c.restore()
def nuage(c,x,y,s,h='#FFFFFF',o=7):
    c.save(); c.translate(x,y); c.scale(s,s); L=((-120,10,90,66),(0,-34,110,90),(120,8,92,68))
    [ov(c,a,b,p,q,h,o*2) for a,b,p,q in L]; rr(c,-180,20,360,56,28,h,o*2) ; [ov(c,a,b,p-1,q-1,h,0) for a,b,p,q in L]; rr(c,-178,22,356,52,26,h,0); c.restore()
def verre(c,x,y,s,plein=0,a=0):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); ov(c,0,0,46,11,'#E8F4FA',5); c.drawLine(0,-4,0,-80,line(OUT,13)); c.drawLine(0,-4,0,-80,line('#E8F4FA',5)); svg(c,'M -30 -230 L 30 -230 Q 36 -110 0 -78 Q -36 -110 -30 -230 Z',fill('#F2FAFF',190),6)
    if plein: svg(c,'M -28 -180 L 28 -180 Q 28 -110 0 -86 Q -28 -110 -28 -180 Z','#FFD35C',0)
    c.restore()
def boule(c,x,y,r,t):
    c.drawLine(x,-20,x,y-r,line(OUT,7)); c.drawCircle(x,y,r*2.4,radial(x,y,r*2.4,'#FFFFFF',130)); ov(c,x,y,r,r,'#C9D6EA',7); c.save(); p=skia.Path(); p.addCircle(x,y,r-3); c.clipPath(p,True)
    for i in range(-5,6):
        for j in range(-5,6): c.drawRect(skia.Rect.MakeXYWH(x+i*r*.24+2,y+j*r*.24+2,r*.2,r*.2),fill(['#FFFFFF','#FF9DB5','#8FE0FF','#FFE14D','#A9B8D6'][(i*3+j*5+int(t*7))%5]))
    c.restore(); c.drawCircle(x,y,r,line(OUT,7))
def ballon(c,x,y,s,h,t=0,mot=None):
    c.save(); c.translate(x+8*math.sin(t*2+x),y); c.scale(s,s); svg(c,'M 0 66 Q 20 130 -6 190 Q -20 240 4 290',None,5); ov(c,0,0,78,90,h,7); poly(c,[(0,86),(-16,108),(16,108)],h,6); ov(c,-28,-34,13,22,fill('#FFFFFF',200),0)
    c.restore()
# ------------------------------------------------------------------ decors
def fete(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#3B1E6E','#A8357E'])); [c.drawLine(x,0,x,1090,line('#FFFFFF',14,22)) for x in range(30,W,90)]
    rr(c,120,500,840,440,14,'#FFFFFF',8); rr(c,144,524,792,392,6,grad(524,916,['#120F38','#4A3476']),5); random.seed(3); [c.drawCircle(random.uniform(150,930),random.uniform(530,900),random.uniform(1.5,4),fill('#FFFFFF',210)) for _ in range(40)]
    x=150; random.seed(8)
    while x<930: w=random.uniform(50,90); h_=random.uniform(50,150); w=min(w,934-x); c.drawRect(skia.Rect.MakeXYWH(x,914-h_,w,h_),fill('#1C1744')); [c.drawRect(skia.Rect.MakeXYWH(x+10+a*20,914-h_+12+b*26,9,13),fill('#FFE28A',210)) for a in range(int(w/22)) for b in range(int(h_/30))]; x+=w
    c.drawLine(540,524,540,916,line('#FFFFFF',16)); rr(c,96,930,888,28,8,'#FFFFFF',7)
    for x in(40,965): svg(c,f'M {x-60} 440 L {x+140 if x<500 else x+130} 440 Q {x+(110 if x<500 else -20)} 700 {x+(70 if x<500 else 10)} 1010 L {x-60 if x<500 else x+130} 1010 Z','#E6483D',7)
    rr(c,-20,420,1120,34,10,'#FFD35C',7)
    for d in(0,1): 
        svg(c,f'M {d*540} 200 Q {d*540+270} 370 {d*540+540} 200',None,6); [poly(c,[(d*540+540*u-26,200+4*85*u*(1-u)),(d*540+540*u+26,200+4*85*u*(1-u)),(d*540+540*u,254+4*85*u*(1-u))],['#E6483D','#FFD35C','#4C8FC9','#8FCB8A'][i%4],4) for i in range(9) for u in(i/8,)]
    rr(c,-20,1088,1120,60,0,'#FFFFFF',7); planches(c,1140,'#C98F5F','#7A4A3A')
GRIS=skia.ColorFilters.Matrix([.36,.36,.14,0,.06, .34,.38,.16,0,.07, .34,.38,.24,0,.11, 0,0,0,1,0])
def gris(c,f):
    c.saveLayer(None,skia.Paint(ColorFilter=GRIS)); f(c); c.restore()
def apres(c):
    gris(c,fete); rr(c,144,524,792,392,6,grad(524,916,['#8C97A6','#C3CAD2']),5); [nuage(c,x,y,s,'#A9B2BE',5) for x,y,s in((270,600,.62),(560,650,.8),(820,590,.6))]; c.drawLine(540,524,540,916,line('#E3E4E6',16))
    x=150; random.seed(8)
    while x<930: w=min(random.uniform(50,90),934-x); h_=random.uniform(50,150); c.drawRect(skia.Rect.MakeXYWH(x,914-h_,w,h_),fill('#6C7685')); x+=w
    c.drawLine(540,760,540,916,line('#E3E4E6',16)); c.drawRoundRect(skia.Rect.MakeXYWH(144,524,792,392),6,6,line(OUT,5)); random.seed(5)
    for i in range(60): x=random.uniform(0,W); y=random.uniform(1170,1880); c.save(); c.translate(x,y); c.rotate(random.uniform(0,180)); rr(c,-14,-7,28,14,3,['#C9A8AE','#A9B4C6','#C9C2A2','#E3E4E6'][i%4],3); c.restore()
    for x,y,h in((120,1240,'#B58F98'),(960,1220,'#8E9DB2')): svg(c,f'M {x-60} {y} Q {x-40} {y-50} {x} {y-34} Q {x+50} {y-54} {x+62} {y} Q {x} {y+22} {x-60} {y} Z',h,6)
def ciel(c): c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#3E9BE0','#CFEFFC']))
def plage(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,900,['#36B0E8','#D8F6FB'])); ov(c,850,400,84,84,'#FFF3A8',0); [nuage(c,x,y,s) for x,y,s in((200,520,.5),(640,600,.38))]
    c.drawRect(skia.Rect.MakeLTRB(0,820,W,1100),grad(820,1100,['#1FA7C9','#7FE3DC'])); c.drawLine(0,820,W,820,line(OUT,6)); [svg(c,f'M {x} {y} Q {x+40} {y-14} {x+80} {y}',None,6,'#FFFFFF') for x,y in((120,880),(380,930),(620,870),(840,950),(250,1000))]
    svg(c,'M -20 1080 Q 260 1010 540 1070 Q 820 1130 1100 1050 L 1100 1940 L -20 1940 Z',grad(1050,H,['#FFE7AE','#EDBE74']),7); random.seed(3); [c.drawCircle(random.uniform(0,W),random.uniform(1130,1880),4,fill('#C9964F',150)) for _ in range(90)]
    for d,X in((1,70),(-1,1010)):
        p=parse(f'M {X} 1180 Q {X-d*30} 850 {X+d*60} 620'); c.drawPath(p,line(OUT,56)); c.drawPath(p,line('#A8703F',42)); 
        for a in(-160,-120,-60,-20,20,200): q=math.radians(a); x1,y1=X+d*60+math.cos(q)*250,620+math.sin(q)*170+70; svg(c,f'M {X+d*60} 620 Q {(X+d*60+x1)/2} {620+math.sin(q)*170-70} {x1} {y1} Q {(X+d*60+x1)/2} {620+math.sin(q)*170+20} {X+d*60} 620 Z','#3FA35A',6)
        [ov(c,X+d*60+q,644,22,22,'#7A4A2E',5) for q in(-18,20)]
def cabine(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1300,['#F3F6FA','#C9D5E2'])); rr(c,-20,200,1120,130,30,'#E3E9F1',7); c.drawLine(0,1180,W,1180,line(OUT,6)); c.drawRect(skia.Rect.MakeLTRB(0,1183,W,H),grad(1183,H,['#5A6F96','#33426A']))
    for x in(180,540,900): rr(c,x-110,430,220,300,90,'#FFFFFF',8); rr(c,x-84,456,168,248,70,grad(456,704,['#3E9BE0','#CFEFFC']),6); nuage(c,x+10,640,.32)
    for x in(290,790): rr(c,x-220,770,440,560,60,'#C8433F',8); rr(c,x-150,700,300,150,40,'#FFFFFF',7)
def berlin(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#141A4A','#7A4A9A'])); etoiles(c,90,5,700); random.seed(4); x=-20
    while x<W: w=random.uniform(100,170); h_=random.uniform(230,420); rr(c,x,1000-h_,w,h_+40,4,'#2A2A62',5); [c.drawRect(skia.Rect.MakeXYWH(x+16+a*34,1000-h_+24+b*48,16,22),fill('#FFE28A',220)) for a in range(int(w/38)) for b in range(int(h_/50)) if random.random()<.7]; x+=w
    c.drawRect(skia.Rect.MakeLTRB(0,1000,W,H),grad(1000,H,['#5A5A86','#33305A'])); c.drawLine(0,1000,W,1000,line(OUT,6)); c.drawCircle(540,950,600,radial(540,950,600,'#FFD98A',170))
def nuit(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#1B1650','#5B3C9A','#B45BA0'])); etoiles(c,140,9,1250); svg(c,'M -20 1300 Q 540 1180 1100 1300 L 1100 1940 L -20 1940 Z',grad(1240,H,['#3A2A72','#1E1546']),7)
def salon2(c): moteur.DEC['salon_fen'](c)
moteur.DEC.update(fete=fete,apres=apres,ciel=ciel,plage=plage,cabine=cabine,berlin=berlin,nuit=nuit)
def pluie(c,t,x0,y0,x1,y1,n=34):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0,y0,x1,y1)); [c.drawLine(x,y,x-9,y+34,line('#DCE8F4',5,210)) for i in range(n) for x,y in((x0+(i*97.3)%(x1-x0),y0-40+((i*61.7+t*620)%(y1-y0+60))),)]; c.restore()
def feux(c,t,L):
    [feu_art(c,x,y,r,(t*.8+ph)%1.2,h) for x,y,r,ph,h in L]
FX=((290,660,120,.1,'#FFE14D'),(760,640,120,.6,'#FF9DB5'),(420,740,80,.9,'#8FE0FF'))
FE=(dict(top='#4C8FC9',hair='court',hc='#3A2A2C'),dict(top='#FFD35C',jupe='#E9A23B',hair='couettes',hc='#7A4B2E',cils=True),dict(top='#8FCB7A',hair='boucles',hc='#5A3A2E'),dict(top='#C9A0DC',jupe='#8A62B8',hair='long',hc='#C98A3F',cils=True))
def fetard(c,x,y,s,t,i,**k):
    u=math.sin(math.pi*bt(t)+i*1.6); g(c,x,y-26*hop(t+i*.1),s,t,**{**dict(L=(-140,-270+30*u),R=(140,-270-30*u),mouth='grin',tilt=7*u,blink=False),**FE[i%4],**k}); c.save(); c.translate(x,y-26*hop(t+i*.1)); c.scale(s,s); c.rotate(7*u); cotillon(c,0,-446,.7,0,(('#FF5C7A','#FFE14D'),('#4C8FC9','#FFFFFF'),('#8A62B8','#FFE14D'),('#3FA35A','#FFFFFF'))[i%4]); c.restore()
# ------------------------------------------------------------------ scenes
def monde_fete(c,t):
    decor(c,'fete'); feux(c,t+.35,FX); boule(c,540,330,0.01+88,t); [ballon(c,x,y,.85,h,t) for x,y,h in((90,620,'#FFE14D'),(990,640,'#8FE0FF'))]
def s1(c,t,d):
    tq=at(0,'quand')-.1; k=ease((t-tq)/.45); X=lerp(540,-160,k)
    c.save(); cam(c,1.0+.05*t/d,540,1000)
    def cote(gauche):
        if gauche: monde_fete(c,t); fetard(c,150,1290,.62,t,1); N(c,540,1400,1.75,t,mouth='grin',wide=1.08,L=(-190,-300+20*math.sin(t*12)),R=(196,-300),tilt=3*sw(t)); confetti(c,t,46)
        else: decor(c,'apres'); pluie(c,t,150,530,930,912); verre(c,930,1290,1.0,0,-74); gris(c,lambda c:ballon(c,960,1000,.55,'#8FE0FF',t)); N(c,540,1400,1.75,t,h='#B9889A',h2='#93687A',mouth='sad',wide=1.08,brow=1,larmes=True,look=(0,.25),L=(-176,-80),R=(182,-80),tilt=0)
    if X>-150:
        c.save(); p=skia.Path(); p.addRect(skia.Rect.MakeLTRB(-10,-10,X,H+10)); c.clipPath(p); cote(True); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(X,-10,W+10,H+10)); cote(False); c.restore()
    if X>-100: c.drawLine(X,0,X,H,line('#FFFFFF',14)); 
    c.restore()
def t1(c,t):
    tq=at(0,'quand')-.1
    if t<tq: T_(c,'JOYEUSE',285,1,96,x=285,rot=-3,mx=470); T_(c,'...OU TRISTE ?',285,1,80,'#DCE8F4',x=800,rot=3,mx=490)
    else: T_(c,'LA FÊTE EST FINIE',300,(t-tq)/.2+.1,100,'#FFFFFF')
def pochette(c,x,y,s,a,u,t):
    """fiche du premier titre, cachee par un ruban noir ; u = ruban arrache"""
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); rr(c,-400,-230,800,460,26,'#FFFDF8',10); rr(c,-376,-206,752,110,14,'#FF6F91',6); text(c,'PREMIER TITRE',0,-128,74,'#FFFFFF')
    for i,l in enumerate(('« PAPA, NE TE SAOULE','PAS À NOËL ! »')): text(c,l,0,-10+i*96,66 if i==0 else 78,'#3B2A2E',mx=720)
    if u<1:
        c.save(); c.translate(u*900,-u*500); c.rotate(-3+u*50); rr(c,-380,-78,760,226,8,'#2B2430',8); text(c,'TOP SECRET',0,66,96,'#FFE14D',mx=660); c.restore()
    c.restore()
def s2(c,t,d):
    tj=at(1,'je')-.1; cam(c,1.0+.05*t/d,540,950); decor(c,'scene_'); rayons(c,540,800,t,'#FFE9A8',56); pochette(c,540,650,pop(t/.22+.3),-3+1.5*math.sin(t*3),0,t)
    if t<tj: N(c,790,1410,1.0,t,mouth='grin',ferme=(t>at(1,'blague')-.1),look=(-.3,-.4),L=(-170,-330),R=(190,-150+20*math.sin(t*14))); gars(c,270,1410,1.0,t,look=(.4,-.6),mouth='o',wide=1.2,brow=1,L=(-120,-110),R=(110,-330)); T_(c,'UNE BLAGUE ?!',360,(t-at(1,'blague')+.1)/.2,120)
    else:
        v=t-tj; N(c,800,1410,1.0,t,mouth='smallo',brow=-1,look=(-.6,-.1),L=(-330,-380),R=(190,-120)); gars(c,250-20*ease(v/.2),1410,1.0,t,look=(.5,-.3),mouth='sad',wide=1.15,brow=1,L=(-130,-120),R=(130,-120)); T_(c,'RÉPONSE À LA FIN !',360,v/.2,100,'#FFFFFF'); flash(c,v,.1)
def s3(c,t,d):
    tt=at(2,'tout')-.1; cam(c,1.0+.06*t/d+.012*hop(t),540,950); monde_fete(c,t); rayons(c,540,700,t,'#FFFFFF',34)
    [fetard(c,x,y,s,t,i) for i,(x,y,s) in enumerate(((130,1230,.72),(950,1230,.72)))]
    if t<tt:
        N(c,540,1390,1.5,t,mouth='talk',look=(0,-.1),L=(-190,-150),R=(150,-120),tilt=4*sw(t),objR=lambda c:(c.drawLine(0,30,0,-10,line(OUT,20)),ov(c,0,-34,30,34,'#D7DCE4',6))); notes(c,t,540,900,8,480,420,.95,.7)
        a=t>at(2,'du')-.1; T_(c,'DU GROUPE ABBA' if a else 'HAPPY NEW YEAR',345,(t-(at(2,'du')-.1 if a else at(2,'happy')-.1))/.2,108,'#FFFFFF' if a else '#FFE14D')
    else:
        v=t-tt; N(c,540,1180-20*hop(t),1.0,t,mouth='grin',ferme=True,L=(-190,-320),R=(196,-320),tilt=6*sw(t)); fetard(c,300,1410,.98,t,2); fetard(c,790,1410,.98,t,3); coeurs(c,t,540,900,7,420,360); T_(c,'CHANSON JOYEUSE ?',345,v/.2,102); flash(c,v,.12)
    confetti(c,t,50)
def s4(c,t,d):
    tv=at(3,'les')-.12; tc=at(3,'ciel')-.22; tg=at(3,'et')-.05
    if t<tv: cam(c,1.0+.06*t,540,950); decor(c,'apres'); pluie(c,t,150,530,930,912); gris(c,lambda c:ballon(c,170,1060,.6,'#FFE14D',t)); N(c,500,1410,1.3,t,h='#C88AA0',h2='#A06A80',mouth='flat',ferme=False,look=(.2,.4),brow=1,L=(-190,-90),R=(190,-90),marche=0); T_(c,'LE LENDEMAIN MATIN',345,(t-at(3,'matin')+.1)/.2,92,'#FFFFFF'); return
    if t<tc:
        v=t-tv; fondc(c,'#7F8A9A','#B4BBC6'); cam(c,1.0+.08*v,540,1000); rr(c,-40,1180,1160,800,0,'#D8D3CC',9); [c.drawLine(x,1184,x-40,1920,line('#BDB7AF',5)) for x in range(80,1200,180)]
        for x,y,s,a in((200,1290,1.9,0),(480,1370,2.3,0),(900,1330,2.0,-78)): verre(c,x,y,s,0,a)
        ov(c,230,1420,60,22,'#C9B45A',5); [rr(c,x,y,34,15,3,k,3) for x,y,k in((620,1250,'#FF9DB5'),(700,1420,'#8FE0FF'),(340,1230,'#FFE14D'),(80,1390,'#FF9DB5'),(980,1210,'#FFE14D'))]; T_(c,'VERRES VIDES',345,v/.18,122,'#FFFFFF'); return flash(c,v,.1)
    if t<tg: v=t-tc; cam(c,1.35+.1*v,540,740); decor(c,'apres'); pluie(c,t,150,530,930,912,60); c.save(); c.resetMatrix(); T_(c,'CIEL GRIS',345,v/.18,140,'#DCE8F4'); c.restore(); return flash(c,v,.1)
    v=t-tg; cam(c,1.0+.05*v,540,1000); decor(c,'apres'); k=pop(v/.3); nuage(c,540,690,1.35*k+.01,'#7C8798'); pluie(c,t,330,770,750,1180,34); N(c,540,1410,1.45,t,h='#8FA0C8',h2='#6B7CA6',mouth='sad',brow=1,larmes=True,look=(0,.3),L=(-160,-70),R=(166,-70),wide=1.1); T_(c,'GROS CAFARD',345,(t-at(3,'gros')+.1)/.2,126,'#8FD3F4')
def s5(c,t,d):
    tp=at(4,'pour',1)-.1; decor(c,'nuit'); rayons(c,540,900,t,'#FFFFFF',26); cam(c,1.0+.06*t/d,540,950)
    a=lerp(-9,9,ease((t-tp)/.35))+1.5*math.sin(t*4); gars(c,540,1420,1.12,t,look=(.9*math.sin(t*2.2),-.7),mouth='talk' if t<d-.4 else 'smallo',wide=1.25,brow=1,L=(-120,-420),R=(120,-420))
    c.save(); c.translate(540,850); c.rotate(a); rr(c,-430,-14,860,30,12,'#FFD35C',7); ov(c,0,0,30,30,'#E6483D',7)
    for dd in(-1,1): c.drawLine(dd*390,0,dd*390-70,120,line(OUT,5)); c.drawLine(dd*390,0,dd*390+70,120,line(OUT,5)); svg(c,f'M {dd*390-110} 118 Q {dd*390} 200 {dd*390+110} 118 Z','#FFFFFF',7)
    N(c,-390,122,.52,t,h='#8FA0C8',h2='#6B7CA6',mouth='sad',brow=1,larmes=True,ombre=False,chap=False); [cotillon(c,390+q*62,120,.8,q*12,k) for q,k in((-1,('#4C8FC9','#FFFFFF')),(1,('#FF5C7A','#FFE14D')))]; verre(c,390,120,.8,1); c.restore()
    [text(c,'?',x,y+16*math.sin(t*4+x),s_,'#FFE14D',22) for x,y,s_ in((130,1240,170),(950,1240,170))]
    if t<tp: T_(c,'POURQUOI SI TRISTE ?',345,(t-.05)/.2,96,'#FFFFFF')
    else: T_(c,'UN SOIR DE FÊTE ?',345,(t-tp)/.2,108)
def avion(c,x,y,s,t):
    c.save(); c.translate(x,y+14*math.sin(t*2.5)); c.rotate(-5+1.5*math.sin(t*2)); c.scale(s,s)
    poly(c,[(-400,-60),(-520,-250),(-430,-250),(-270,-90)],'#E6483D',9); svg(c,'M -430 0 Q -440 -120 -250 -126 L 240 -126 Q 430 -110 460 10 Q 400 100 200 104 L -230 104 Q -400 80 -430 0 Z','#FFFFFF',9); svg(c,'M -418 40 Q 0 74 446 40 Q 400 100 200 104 L -230 104 Q -390 84 -418 40 Z','#4C8FC9',6); svg(c,'M 320 -92 Q 410 -70 430 -20 L 330 -20 Z','#BFE6F7',6)
    for i,X in enumerate((-260,-80,130)): 
        ov(c,X,-30,72,72,'#BFE6F7',8)
        if i>0: c.save(); p=skia.Path(); p.addCircle(X,-30,68); c.clipPath(p,True); (P if i==1 else G)(c,X,96,.42,t,ombre=False,mouth='grin',look=(.5,0)); c.restore(); c.drawCircle(X,-30,72,line(OUT,8))
    poly(c,[(-60,70),(110,70),(-60,250),(-150,250)],'#D7E3EE',9); c.restore()
def s6(c,t,d):
    tl=at(5,'les')-.1; ti=at(5,'une')-.1; tc=at(5,'une',1)-.1
    if t<tl:
        decor(c,'ciel'); [nuage(c,1300-((t*v+o)%1700),y,s) for v,o,y,s in((260,200,500,.7),(420,900,1180,1.2),(300,1400,1000,.6),(520,300,1420,1.5),(200,700,640,.5))]; avion(c,lerp(300,600,ease(t/2.2)),850,1.12,t); T_(c,'JANVIER 1980',345,(t-.1)/.2,126,'#FFFFFF'); return
    if t<tc:
        v=t-tl; cam(c,1.0+.05*v,540,950); decor(c,'cabine'); e=t>ti
        P(c,290,1420,1.15,t,mouth='grin' if e else 'smile',look=(.7,-.1 if not e else -.6),wide=1.15 if e else 1,L=(-190,-160),R=(200,-430) if e else(196,-150)); G(c,800,1420,1.12,t,mouth='o' if e else 'smile',look=(-.7,-.1 if not e else -.5),wide=1.2 if e else 1,R=(190,-160),L=(-190,-150))
        if e:
            k=pop((t-ti)/.25); c.save(); c.translate(540,640); c.scale(k,k); c.drawCircle(0,0,260,radial(0,0,260,'#FFE14D',220)); [c.drawLine(math.cos(q)*150,math.sin(q)*150-10,math.cos(q)*195,math.sin(q)*195-10,line('#FFB23C',14)) for q in[i*math.pi/4+t for i in range(8)]]; svg(c,'M -44 90 L -44 60 Q -104 10 -92 -50 Q -70 -124 0 -124 Q 70 -124 92 -50 Q 104 10 44 60 L 44 90 Z','#FFE14D',9); rr(c,-42,88,84,44,10,'#B9B7C2',8); note(c,-10,40,1.0,'#FFFFFF',1); c.restore()
        T_(c,'UNE IDÉE FOLLE' if e else 'LES 2 COMPOSITEURS',345,(t-(ti if e else tl))/.2,112 if e else 92); return
    v=t-tc; cam(c,1.0+.05*v,540,950); decor(c,'scene_'); rayons(c,540,800,t,'#FFE9A8',70); P(c,270,1410,.95,t,mouth='grin',look=(.3,-.2),L=(-230,-380),R=(226,-300),tilt=5*sw(t)); G(c,820,1410,.92,t,mouth='grin',look=(-.3,-.2),L=(-206,-300),R=(210,-380),tilt=-5*sw(t)); confetti(c,t,30); T_(c,'COMÉDIE\nMUSICALE !',400,v/.2,150); flash(c,v,.13)
def s7(c,t,d):
    tg=.45; tr=at(6,'repensent')-.1; tv=at(6,'et')-.1; cam(c,1.0+.05*t/d,540,950); decor(c,'scene_')
    # petite piece de theatre : trois murs
    poly(c,[(130,470),(950,470),(950,1200),(130,1200)],'#F7D9A8',9); [c.drawLine(x,474,x,1196,line('#FFFFFF',12,90)) for x in range(170,950,70)]; rr(c,390,530,300,250,10,'#FFFFFF',8); rr(c,410,550,260,210,4,'#1C1744',5); feux(c,t,((540,650,80,.2,'#FFE14D'),(480,620,50,.7,'#FF9DB5'))); poly(c,[(130,1200),(950,1200),(1010,1400),(70,1400)],'#C98F5F',9)
    horloge(c,240,610,66,lerp(52,59,t/d)); k=t>tg
    if k:
        for i,x in enumerate((230,430,650,850)):
            q=pop((t-tg-i*.09)/.25)
            if q: g(c,x,1390,.86*q,t,look=(-.4,-.7) if tr<t<tv else((.4,-.7) if t>=tv else(0,0)),mouth='smallo' if tr<t<tv else('grin' if t>=tv else 'smile'),blink=False,ph=i,**FE[i])
    if tr<t<tv:
        q=pop((t-tr)/.25); c.save(); c.translate(300,800); c.scale(q,q); [ov(c,x,y,r,r,'#FFFFFF',6) for x,y,r in((40,205,16),(20,165,24))]; ov(c,0,0,230,140,'#FFFFFF',9); rr(c,-120,-90,240,180,8,'#D9BE8C',7); g(c,-40,80,.34,0,ombre=False,blink=False,top='#B08A5A',hc='#5A3A2E',skin='#EBCB9C',joues=False); g(c,50,80,.34,0,ombre=False,blink=False,top='#8A6A44',hair='long',hc='#5A3A2E',skin='#EBCB9C',joues=False); c.restore()
    if t>=tv:
        q=pop((t-tv)/.25); c.save(); c.translate(770,800); c.scale(q,q); [ov(c,x,y,r,r,'#FFFFFF',6) for x,y,r in((-40,205,16),(-20,165,24))]; ov(c,0,0,240,146,'#2B2A72',9); random.seed(1); [c.drawCircle(random.uniform(-190,190),random.uniform(-90,90),4,fill('#FFFFFF')) for _ in range(22)]; c.rotate(24); c.translate(0,-12*math.sin(t*6)); svg(c,'M -34 60 Q -50 -40 0 -106 Q 50 -40 34 60 Z','#FFFFFF',7); ov(c,0,-20,17,17,'#8FE0FF',6); poly(c,[(-34,20),(-64,70),(-32,60)],'#E6483D',6); poly(c,[(34,20),(64,70),(32,60)],'#E6483D',6); poly(c,[(-22,62),(22,62),(0,104+14*math.sin(t*30))],'#FFB23C',6); c.restore()
    s,a,h=('UN SOIR DE RÉVEILLON',.05,'#FFE14D') if t<tr else(('LE PASSÉ...',tr,'#F1D39B') if t<tv else('...ET L\'AVENIR',tv,'#8FE0FF')); T_(c,s,335,(t-a)/.2,88 if t<tr else 118,h)
def comique(c,x,y,s,t,**k): g(c,x,y,s,t,**{**dict(top='#8FCB7A',bas='#E6483D',hair='boucles',hc='#E8752E',barbe='moustache',bc='#E8752E',raye='#FFFFFF',blink=False),**k}); c.save(); c.translate(x,y); c.scale(s,s); svg(c,'M 0 -196 L -58 -226 L -58 -166 Z','#8A62B8',6); svg(c,'M 0 -196 L 58 -226 L 58 -166 Z','#8A62B8',6); ov(c,0,-196,15,15,'#FFE14D',5); c.restore()
def s8(c,t,d):
    ti=at(7,'ils')-.1; tt=at(7,'tu')-.1; tn=at(7,'non')-.06; tr=at(7,'réponse')-.1
    if t<ti: cam(c,1.0+.06*t,540,950); decor(c,'plage'); P(c,300,1410,1.0,t,mouth='grin',marche=10,look=(.4,0),L=(-226,-260)); G(c,780,1410,.98,t,mouth='grin',marche=10,look=(.4,0)); T_(c,'À LA BARBADE',345,(t-.08)/.2,122,'#FFFFFF'); return
    if t<tt:
        v=t-ti; cam(c,1.0+.05*v,540,950); decor(c,'plage'); X=lerp(-200,540,ease(v/.9)); comique(c,X,1410,1.6,t,walk=9 if v<.9 else 0,mouth='grin',look=(.1,0),R=(150,-300+16*math.sin(t*9))); T_(c,'CÉLÈBRE COMIQUE ANGLAIS',345,(t-at(7,'célèbre')+.1)/.2,72); return
    if t<tn:
        v=t-tt; z=t>tr; cam(c,1.0+(.05*v if not z else .1+.10*(t-tr)),540,1000); decor(c,'plage'); P(c,180,1410,.82,t,mouth='grin' if not z else 'smallo',look=(.8,-.1),wide=1.15,brow=1,R=(200,-240)); G(c,430,1430,.76,t,mouth='grin' if not z else 'smallo',look=(.8,-.1),wide=1.15,brow=1,R=(230,-330),L=(-190,-140))
        pose_(c,590,1090,lambda:(rr(c,-90,-116,180,232,8,'#FFFDF8',8),text(c,'HISTOIRE',0,-66,32,'#E6322E'),[c.drawLine(-64,-34+i*30,64,-34+i*30,line('#C9C4BC',6)) for i in range(4)],text(c,'?',0,72,120,'#4C8FC9',10,'#FFFFFF')),6*math.sin(t*5),pop(v/.25)); comique(c,875,1410,1.15,t,mouth='flat',look=(-.7,.1) if not z else(.6*math.sin(t*5),-.4),brow=1 if z else 0,L=(-100,-100),R=(50,-216) if z else None)
        T_(c,'TU NOUS ÉCRIS ÇA ?' if not z else 'RÉPONSE...',345,(t-(tr if z else tt))/.2,94,'#FFFFFF' if not z else '#FFE14D'); return
    v=t-tn; fondc(c,'#FF6A5C','#B5203A'); rayons(c,540,900,t,'#FFFFFF',46); comique(c,540,1410,1.5,t,mouth='o',look=(0,0),brow=-1,wide=1.1,L=(-150,-230),R=(150,-230)); q=1+1.1*max(0,1-v/.13); c.save(); c.translate(540,560); c.scale(q,q); c.rotate(-6+2*math.sin(t*30)*(v<.3)); text(c,'NON !',0,60,300,'#FFFFFF',40); c.restore(); flash(c,v,.13)
def s9(c,t,d):
    te=at(8,'tombe')+.05; tr=at(8,'et')-.1; cam(c,1.0+.05*t/d,540,950); decor(c,'mer')
    if t<tr:
        q=max(0,t-te); y=lerp(760,1000,ease(q/.35))+420*ease((q-.45)/.9); a=0 if q<=0 else 14*math.sin(q*5)*min(1,q*3)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-100,-100,W+100,1180 if q>.2 else 2000)); c.translate(540,y); c.rotate(a-5*max(0,.3-t)); rr(c,-330,120,660,70,10,'#8A5A3A',9); rr(c,-300,-250,600,372,8,'#2A1D3A',9); [svg(c,f'M {dd*300} -250 L {dd*120} -250 Q {dd*140} -40 {dd*250} 122 L {dd*300} 122 Z','#C8303A',8) for dd in(-1,1)]; rr(c,-330,-300,660,90,16,'#FFD35C',9); text(c,'LE SPECTACLE',0,-234,62,'#C8303A',mx=600); P(c,-90,118,.42,t,ombre=False,mouth='o',wide=1.25,brow=1,L=(-226,-330),R=(226,-330)); G(c,100,118,.40,t,ombre=False,mouth='o',wide=1.25,brow=1,L=(-206,-330),R=(206,-330)); c.restore()
        if q>.2: c.drawRect(skia.Rect.MakeLTRB(-10,1180,W+10,H),grad(880,H,['#4F9AD0','#1E4F86']))
        vagues(c,t,1190,6)
        if q>.25: gouttes(c,q,540,1170,14,300); [ov(c,540,1185,(q-.25)*k,(q-.25)*k*.16,fill('#FFFFFF',0),7,'#FFFFFF') for k in(300,460)]
        T_(c,'PLOUF !' if q>.25 else 'LE SPECTACLE...',345,(t-(te+.25 if q>.25 else .08))/.2,150 if q>.25 else 104,'#8FE0FF' if q>.25 else '#FFFFFF')
    else:
        v=t-tr; rayons(c,540,900,t,'#FFF3C9',46); u=ease(v/.7); y=1400+240*(1-u)+16*math.sin(t*3); N(c,540,y,1.35,t,jambes=False,ombre=False,mouth='smallo' if t<at(8,'seule')-.1 else 'smile',wide=1.15,brow=1,look=(.4*math.sin(t*2),-.1),L=(-190,-130),R=(196,-130),tilt=5*math.sin(t*2.4))
        c.save(); c.translate(540,y-80); ov(c,0,0,300,86,'#FFFFFF',9); [c.drawArc(skia.Rect.MakeLTRB(-260,-62,260,62),a,34,False,line('#E6322E',44)) for a in(10,70,130)]; c.drawOval(skia.Rect.MakeLTRB(-300,-86,300,86),line(OUT,9)); c.restore()
        c.drawRect(skia.Rect.MakeLTRB(-10,1400,W+10,H),grad(1300,H,['#3E86C0','#1E4F86'])); vagues(c,t,1406,5); [pose_(c,x,1330+12*math.sin(t*3+x),lambda:rr(c,-60,-14,120,28,6,'#8A5A3A',7),12*math.sin(t*2+x)) for x in(130,960)]
        T_(c,'UNE SEULE CHANSON',345,(t-at(8,"qu'une")+.1)/.2,98)
def s10(c,t,d):
    te=at(9,'elle')-.1; tf=at(9,'fin')-.1
    if t<te: decor(c,'nuit'); cam(c,1.0+.1*t,540,950); rayons(c,540,900,t,'#FFE14D',50); gars(c,540,1410,1.65,t,mouth='talk',wide=1.25,brow=1,L=(-150,-230),R=(150,-230)); T_(c,'LE PLUS FOU ?',345,t/.2,126); return
    cam(c,1.0+.05*(t-te),540,950); decor(c,'nuit'); v=t-te; e=t>tf
    c.drawCircle(700,1000,420,radial(700,1000,420,'#C9A0FF',150)); N(c,250,1410,1.12,t,look=(.8,-.1),mouth='o' if e else 'smallo',wide=1.2,brow=1,R=(220,-260+14*math.sin(t*5)),L=(-150,-240))
    poly(c,[(560,1400),(860,1400),(810,1270),(610,1270)],'#8A5A3A',9); ov(c,710,1040,250,250,grad(790,1290,['#E8DCFF','#8A6AD8']),10); c.save(); p=skia.Path(); p.addCircle(710,1040,244); c.clipPath(p,True)
    for i in range(6): a=t*1.4+i; ov(c,710+math.cos(a)*150,1100+math.sin(a*1.3)*90,110,60,fill('#FFFFFF',60),0)
    c.restore(); c.drawArc(skia.Rect.MakeLTRB(500,830,920,1250),200,50,False,line('#FFFFFF',18,210))
    y=1980+min(9,int(9*ease((t-te-.2)/max(.1,tf-te)))); q=1+.25*max(0,1-(t-tf)/.18) if e else 1; c.save(); c.translate(710,1040); c.scale(q,q); text(c,f'{y}' if y<1989 else '1989 ?',0,50,140 if y<1989 else 124,'#FFFFFF' if not e else '#FFE14D',20,'#3A2A72',mx=430); c.restore()
    T_(c,"QU'EST-CE QUI NOUS ATTEND ?" if not e else 'FIN 1989 ?',345,(t-(tf if e else te))/.2,74 if not e else 140,'#FFFFFF' if not e else '#FFE14D')
def s11(c,t,d):
    tm=at(10,'le')-.1; tb=at(10,'tombe')-.12; decor(c,'berlin')
    if t<tm: c.save(); cam(c,1.0+.05*t,540,950)
    else: c.save(); cam(c,1.06+(.02*math.sin(t*60) if tb<t<tb+.4 else 0),540,950)
    if t>tb: feux(c,t-tb+.05,((240,560,170,0,'#FFE14D'),(820,520,180,.25,'#FF9DB5'),(540,640,150,.6,'#8FE0FF'))); rayons(c,540,1000,t,'#FFE9A8',60)
    if t>tb: [fetard(c,x,1180,.6,t,i) for i,x in enumerate((160,400,680,920))]
    COL=('#FF7F9C','#FFD35C','#4FB4F0','#8FCB7A','#A77BE8','#FF9838')
    for i in range(6):
        q=max(0,t-tb-abs(i-2.5)*.07) if t>tb else 0; x=i*184-12
        c.save(); c.translate(x+92,1400); 
        if q>0: f=ease(q/.5); c.scale(1,max(.05,1-f*.94)); c.skew((i-2.5)*.18*f,0)
        rr(c,-92,-620,184,620,4,'#C4C2CC',8); rr(c,-96,-650,192,46,22,'#D9D7E0',8); c.save(); c.clipRect(skia.Rect.MakeXYWH(-88,-600,176,596))
        k=COL[i]
        if i%3==0: coeur(c,0,-330,1.4,k); c.drawLine(-70,-160,70,-200,line(COL[(i+2)%6],22))
        if i%3==1: note(c,-14,-270,1.5,k,1); ov(c,0,-150,46,46,COL[(i+3)%6],6)
        if i%3==2: poly(c,[(0+80*math.sin(z*math.pi/5)*(1 if z%2==0 else .45),-350-80*math.cos(z*math.pi/5)*(1 if z%2==0 else .45)) for z in range(10)],k,6); svg(c,'M -80 -160 Q -40 -220 0 -160 Q 40 -100 80 -160',None,18,COL[(i+1)%6])
        if t>tm: u=ease((t-tm)/max(.1,tb-tm)); [c.drawLine(a,b,lerp(a,e_,u),lerp(b,f_,u),line(OUT,8)) for a,b,e_,f_ in((-60,-600,10,-460),(10,-460,-40,-340),(-40,-340,40,-200),(10,-460,80,-400))]
        c.restore(); c.restore()
    if t>tb:
        for i in range(16): q=(t-tb); x=(i*71)%1080; c.save(); c.translate(x+(x-540)*q*.5,1180-500*q+900*q*q+(i%4)*40); c.rotate(q*400+i*50); rr(c,-20,-16,40,32,6,'#C4C2CC',5); c.restore()
    if t<tb: N(c,540,1420,.95,t,look=(0,-.7),mouth='smallo' if t<tm else 'o',wide=1.25,brow=1,L=(-170,-160),R=(176,-160))
    else: N(c,540,1410-60*hop(t),1.05,t,mouth='grin',ferme=True,L=(-190,-330),R=(196,-330)); 
    if t>tb: confetti(c,t,40)
    c.restore()
    if t<tm: T_(c,'9 ANS PLUS TARD...',345,(t-.08)/.2,102,'#FFFFFF')
    elif t<tb: T_(c,'LE MUR DE BERLIN',345,(t-tm)/.2,106)
    else: T_(c,'IL TOMBE !',345,(t-tb)/.18,150); c.save(); flash(c,t-tb,.18); c.restore()
def papa(c,x,y,s,t):
    a=9*sw(t); g(c,x,y,s,t,top='#FFFFFF',bas='#33466F',cravate=None,gilet='#8A62B8',hair='cotes',hc='#7A4B2E',barbe='moustache',bc='#7A4B2E',mouth='grin',rouge=.32,tilt=a,look=(.4*math.sin(t*3),-.2),blink=False,L=(-206,-270+20*math.sin(t*8)),R=(206,-250),objR=lambda c:verre(c,0,34,.62,1,14*math.sin(t*7)))
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(a); svg(c,'M -138 -400 Q -120 -520 30 -560 Q 150 -570 196 -440 Q 130 -500 96 -470 Q 136 -430 138 -400 Z','#E6322E',8); rr(c,-152,-424,304,54,27,'#FFFFFF',8); ov(c,196,-432,32,32,'#FFFFFF',7); c.restore()
def s12(c,t,d):
    tp=at(11,'papa')-.12
    if t<tp:
        cam(c,1.0+.10*t,540,900); decor(c,'scene_'); rayons(c,540,800,t,'#FFE14D',60); u=ease((t-(tp-.42))/.42); N(c,790,1410,1.0,t,mouth='grin',look=(-.4,-.5),L=(-250,-360),R=(190,-140)); gars(c,270,1410,1.0,t,look=(.4,-.6),mouth='smallo',wide=1.3,brow=1,L=(-104,-250),R=(104,-250)); pochette(c,540,650,1+.02*math.sin(t*20),-3,0 if t<tp-.42 else u*.999,t); T_(c,'LE PREMIER TITRE ?',345,(t-.05)/.2,100,'#FFFFFF'); return
    v=t-tp; cam(c,1.0+.04*v+.01*hop(t),540,960); decor(c,'salon_fen'); neige_f(c,t); sapin_n(c,900,1200,.95,t)
    rr(c,130,1180,560,56,14,'#E6483D',9); [rr(c,x,1236,36,170,8,'#8A5A3A',8) for x in(170,614)]; papa(c,410,1182,1.05,t); g(c,800,1415,1.02,t,top='#FFD35C',jupe='#E9A23B',hair='couettes',hc='#7A4B2E',cils=True,look=(-.8,-.6),mouth='o' if math.sin(t*12)>0 else 'flat',brow=-1,L=(-96,-130),R=(96,-130),blink=False)
    T_(c,'« PAPA, NE TE SAOULE\nPAS À NOËL ! »',310,v/.2,84,mx=1000); flash(c,v,.15)
def neige_f(c,t):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(150,530,930,890)); [c.drawCircle(150+(i*173+30*math.sin(t+i))%780,530+(i*97+t*(80+i%5*20))%370,5+i%3*2,fill('#FFFFFF',230)) for i in range(34)]; c.restore()
def sapin_n(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-26,-60,52,80,6,'#7A4F38',7); [poly(c,[(-190+q*44,-50-q*130),(190-q*44,-50-q*130),(0,-300-q*130)],['#2F7A4A','#3A8D59','#46A068'][q],7) for q in range(3)]
    for i,(a,b) in enumerate(((-110,-80),(0,-100),(110,-80),(-60,-210),(64,-216),(0,-300),(-24,-400),(30,-440))): ov(c,a,b,17,17,['#E6322E','#FFD35C','#4FB4F0'][(i+int(t*4))%3],5)
    poly(c,[(44*math.sin(z*math.pi/5)*(1 if z%2==0 else .45),-570-44*math.cos(z*math.pi/5)*(1 if z%2==0 else .45)) for z in range(10)],'#FFE14D',6); c.restore()
def s13(c,t,d):
    tm=at(12,'même')-.1; to=at(12,'on')-.15; te=at(12,"d'esp")-.1; u=ease((t-to)/1.0); cam(c,1.0+.05*t/d,540,950); decor(c,'apres'); pluie(c,t,150,530,930,912,int(34*(1-u))+1)
    if u>0:
        r=1500*u; c.save(); p=skia.Path(); p.addCircle(540,720,r); c.clipPath(p,True); decor(c,'fete'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#FFC98A',90)); rr(c,144,524,792,392,6,grad(524,916,['#7FC9F2','#FFE3A8']),5); ov(c,540,lerp(960,740,ease((t-to)/1.6)),110,110,'#FFF3A8',0); [nuage(c,x,y,s,'#FFFFFF',5) for x,y,s in((250,610,.4),(830,630,.36))]; c.drawRoundRect(skia.Rect.MakeXYWH(144,524,792,392),6,6,line(OUT,6)); rayons(c,540,740,t,'#FFF3C9',70); c.restore(); c.drawCircle(540,720,r,line('#FFF3C9',18,int(255*(1-u))))
    k=u>.35; N(c,500,1410,1.35,t,h='#FF6F91' if k else '#B9889A',h2='#E4486F' if k else '#93687A',look=(.1,-.6) if u>0 else(.1,.2),mouth='grin' if k else('smile' if t<tm else 'flat'),brow=1,wide=1.1,L=(-190,-300) if k else(-170,-100),R=(196,-300) if k else(176,-100))
    if t>te: coeurs(c,t,500,900,7,380,330)
    if t<tm: T_(c,'SON VRAI MESSAGE',345,(t-.1)/.2,102,'#FFFFFF')
    elif t<to: T_(c,'MÊME UN MATIN GRIS...',345,(t-tm)/.2,88,'#DCE8F4')
    else: T_(c,'ON PEUT ESPÉRER',345,(t-to-.1)/.2,112)
def s14(c,t,d):
    te=at(13,'en')-.1; tq=at(13,'2027')-.1; cam(c,1.0+.04*t/d+.008*hop(t),540,960); monde_fete(c,t); rayons(c,540,800,t,'#FFFFFF',30)
    gars(c,290,1410,1.05,t,mouth='talk' if t<d-1.5 else 'grin',look=(.1,-.1),wide=1.1,L=(-140,-250),R=(140,-270 if t>te else -200)); N(c,790,1410,1.15,t,mouth='grin',look=(-.2,-.1),L=(-180,-250),R=(190,-320+20*math.sin(t*10)),tilt=4*sw(t))
    k=pop((t-tq)/.25)
    if k and t<te:
        for i,ch in enumerate('2027'): x=210+i*220; yy=620+24*math.sin(t*4+i); c.drawLine(x,yy+110,540,1080,line('#FFFFFF',4)); c.save(); c.translate(x,yy); c.scale(k,k); ov(c,0,0,100,116,['#FFE14D','#FF9DB5','#8FE0FF','#B6F09A'][i],8); ov(c,-40,-56,15,26,fill('#FFFFFF',210),0); text(c,ch,0,46,130,'#3B2A2E'); c.restore()
    if t>=te:
        q=pop((t-te)/.25); c.save(); c.translate(540,610); c.scale(q,q); c.rotate(-2+1.5*math.sin(t*4)); poly(c,[(-60,120),(-190,225),(60,120)],'#FFFFFF',10); rr(c,-380,-150,760,290,60,'#FFFFFF',10); poly(c,[(-58,130),(56,130),(50,142),(-50,142)],'#FFFFFF',0) ; 
        rr(c,-300,-86,600,160,20,'#F1EDF6',6); text(c,'_ _ _ _ _' ,0,30,90,'#8A62B8'); 
        if int(t*2.5)%2: c.drawLine(-240,-50,-240,44,line('#E6322E',9))
        c.restore()
    confetti(c,t,44); T_(c,'TON VŒU POUR 2027 ?' if t<te else 'EN UN SEUL MOT !',345,(t-(.1 if t<te else te))/.2,94 if t<te else 112,'#FFE14D' if t<te else '#FFFFFF')
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
def dessine(c,i,t):
    G0[0]=ST[i]; c.clear(0xFF000000); c.save(); SC[i](c,t,SD[i]); c.restore()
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
        l=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N_)
        with Pool(os.cpu_count()) as p: print(p.map(rendu,l,chunksize=1))
