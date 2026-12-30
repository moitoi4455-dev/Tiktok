"""« Le ver d'oreille » : pourquoi une chanson reste coincee dans la tete, et comment la faire taire.
Usage : python3 ver.py <voix> <travail> image|video [scenes]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from commun import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="LA MUSIQUE EXPLIQUÉE"; TP=1.09
# (coupe de tete en s, "mot debut_ms|..." mesures sur la voix brute, pause ajoutee (a, duree))
B=[(.11,"Tu 200|as 300|un 400|ver 500|dans 800|l'oreille... 1000|et 1750|il 1850|chante_! 2000"),
(.04,"C'est 100|le 300|vrai 400|surnom 600|des 1000|chansons 1100|coincées 1500|dans 1900|ta 2100|tête_: 2200|des 2700|vers 2900|d'oreille. 3100"),
(.11,"9 130|personnes 400|sur 800|10 1000|en 1200|attrapent. 1300|Et 2180|il 2350|rejoue 2500|toujours 2800|le 3200|même 3300|petit 3600|bout_: 3900|15 4300|à 4500|30 4600|secondes, 4900|en 5650|boucle. 5800"),
(.10,"Mais 100|pourquoi 300|cette 700|chanson-là, 800|et 1700|pas 1800|une 2000|autre_? 2100"),
(.08,"Des 200|chercheurs 300|ont 800|interrogé 1000|3000 1400|personnes. 2000|Les 2750|pires 3000|sont 3200|rapides, 3400|faciles 4180|à 4550|retenir, 4650|avec 5500|une 5700|petite 5800|surprise 6200|dedans. 6600"),
(.05,"Et 100|si 200|on 400|coupe 500|le 700|son_? 800|Des 1470|savants 1750|ont 2200|essayé, 2300|en 3100|plein 3200|milieu 3500|d'une 3800|chanson 4000|connue. 4300",(1.25,.75)),
(.05,"Dans 60|le 200|cerveau, 300|la 1000|zone 1200|qui 1500|écoute 1700|a 2000|continué... 2100|toute 3010|seule_! 3200"),
(.05,"Alors, 60|comment 830|le 1000|faire 1200|taire_? 1400|Un 2110|sudoku 2200|très 2700|difficile_? 2900|Raté_: 3990|ton 4300|esprit 4500|décroche, 4900|et 5680|le 5800|ver 5900|revient. 6100"),
(.05,"Écouter 60|la 400|chanson 500|jusqu'au 800|bout_? 1200|Beaucoup 1870|le 2150|conseillent, 2250|mais 3100|ce 3300|n'est 3400|pas 3500|prouvé. 3600"),
(.11,"Car 150|le 300|ver 400|a 700|un 800|complice, 900|bien 1660|caché_: 1900|ta 2240|bouche_! 2350",(2.23,.45)),
(.05,"Quand 60|tu 200|chantes 300|dans 600|ta 700|tête, 800|ton 1600|cerveau 1800|fait 2200|presque 2400|comme 2800|si 2900|tu 3100|chantais 3200|pour 3600|de 3720|vrai. 3800"),
(.05,"En 60|2015, 200|des 1300|Anglais 1600|testent 1900|donc 2300|une 2600|arme 2800|ridicule, 3000|sur 3910|98 4100|volontaires. 4800"),
(.05,"Un 60|chewing-gum_! 200|Ils 1190|mâchent, 1400|et 2050|la 2200|chanson 2300|revient 2600|un 3000|tiers 3100|de 3400|moins. 3500"),
(.04,"La 60|bouche 160|est 400|occupée... 500|le 1715|ver 1850|a 2150|perdu 2250|son 2500|micro. 2700"),
(.11,"Et 140|toi, 250|c'est 860|quoi, 1100|la 1600|chanson 1800|coincée 2200|dans 2600|ta 2700|tête_? 2800")]
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N=len(B); CD=[clipdur(i) for i in range(N)]
DEB=[.05]+[.15]*(N-1); QUE=[.28]*(N-1)+[1.35]
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N)]; ST=[sum(SD[:i]) for i in range(N+1)]
def cale(i):
    ld,s=B[i][:2]; pa=B[i][2] if len(B[i])>2 else None; ws=[z.rsplit(' ',1) for z in s.split('|')]; f=lambda b:DEB[i]+max(0,(b/1000-ld)/TP)+(pa[1] if pa and b/1000>pa[0] else 0); d=[f(float(b)) for a,b in ws]; r=[]
    for j in range(len(ws)):
        e=d[j+1] if j+1<len(ws) else DEB[i]+CD[i]+.25
        if pa and float(ws[j][1])/1000<pa[0] and j+1<len(ws) and float(ws[j+1][1])/1000>pa[0]: e=DEB[i]+(pa[0]-ld)/TP+.1
        r.append([d[j],e,ws[j][0].replace('_',' ')])
    return r
MO=[cale(i) for i in range(N)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]
def pause(i): p=B[i][2]; a=DEB[i]+(p[0]-B[i][0])/TP; return a,a+p[1]
BPM=124
def beat(t): return abs(math.sin(math.pi*t*BPM/60))
# ------------------------------------------------------------------ le ver (personnage invente)
R1,R2='#FF7FA8','#FFB3C9'
def microm(c,x,y,s,a=0):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); poly(c,[(-13,10),(13,10),(8,84),(-8,84)],'#4A4E5C',6); ov(c,0,-12,30,30,'#D7DCE4',6); [c.drawLine(-24,q,24,q,line(OUT,3)) for q in(-22,-11,0)]; rr(c,-24,8,48,13,5,'#FFD35C',5); c.restore()
def ver(c,x,y,s,t,dx=0,h=250,mouth='talk',look=(0,0),mic=True,cas=True,wide=1.0,brow=0,amp=26,n=11,rot=0,sad=False,bras_=True,R=None,L=None):
    """base en (x,y), tete en (x+dx*s, y-h*s)"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); P=[]
    for i in range(n):
        u=i/(n-1); P.append((dx*ease(u)+amp*math.sin(u*5+t*6)*u*(1-u)*2.4,-h*u))
    for a,b in P: ov(c,a,b,50,42,OUT,0)
    for i,(a,b) in enumerate(P): ov(c,a,b,44,36,R1 if i%2 else R2,0)
    X,Y=P[-1]; Y-=34; w_=5*math.sin(t*6)
    if bras_:
        ax,ay=P[-3]
        for d,H in((-1,L or(-78,20+8*math.sin(t*8))),)+(() if mic and not R else((1,R or(80,20-8*math.sin(t*8))),)):
            p=skia.Path(); p.moveTo(ax+d*36,ay); p.quadTo(ax+d*78,ay+22,X+H[0],Y+H[1]+34); c.drawPath(p,line(OUT,22)); c.drawPath(p,line(R1,12))
            ov(c,X+H[0],Y+H[1]+34,15,15,R2,5)
    c.translate(X,Y); c.rotate(w_)
    ov(c,0,0,86,78,R2,7)
    for d in(-1,1):
        c.drawOval(skia.Rect.MakeLTRB(d*58-16,14,d*58+16,34),fill('#FF5C7A',150)); ex,ey=d*33,-14; r=30*wide; ov(c,ex,ey,r*.95,r*1.08,'#FFFFFF',5); px,py=ex+look[0]*9,ey+look[1]*9; ov(c,px,py,17,19,'#2B1A1F',0); ov(c,px-6,py-7,6,6,'#FFFFFF',0)
        if brow: c.drawLine(ex-d*18,ey-40+(8 if brow<0 else -6),ex+d*18,ey-40+(-6 if brow<0 else 6),line('#8E3A5C',8))
    c.save(); c.translate(0,38); c.scale(.82,.82); bouche(c,mouth,t,0); c.restore()
    if cas:
        c.drawArc(skia.Rect.MakeLTRB(-92,-100,92,84),190,160,False,line(OUT,22)); c.drawArc(skia.Rect.MakeLTRB(-92,-100,92,84),190,160,False,line('#FFD35C',12)); [rr(c,d*90-17,-34,34,62,15,'#8E5AD0',6) for d in(-1,1)]
    if mic and not R:
        z=5*math.sin(t*8); p=skia.Path(); BX,BY=P[-3][0]-X+34,P[-3][1]-Y; p.moveTo(BX,BY); p.quadTo(max(BX+40,104),BY+16,78,96+z); c.drawPath(p,line(OUT,22)); c.drawPath(p,line(R1,12)); microm(c,48,58+z,.72,-34); ov(c,76,92+z,15,15,R2,5)
    c.restore()
# ------------------------------------------------------------------ objets
def rayons(c,x,y,t,h='#FFFFFF',a=46,n=14,r=1700):
    for i in range(n): q=i*2*math.pi/n+t*.35; poly(c,[(x,y),(x+r*math.cos(q),y+r*math.sin(q)),(x+r*math.cos(q+math.pi/n),y+r*math.sin(q+math.pi/n))],fill(h,a),0)
def platine(c,x,y,r,t,v=1):
    rr(c,x-r*1.35,y-r*.98,r*2.9,r*1.96,30,'#8E5AD0',9); ov(c,x,y,r*.86,r*.86,'#2B2430',7)
    for k in(.72,.58,.44): c.drawCircle(x,y,r*k,line('#5A4E66',4))
    ov(c,x,y,r*.28,r*.28,'#FFD35C',5); a=t*4*v; ov(c,x+r*.17*math.cos(a),y+r*.17*math.sin(a),r*.05,r*.05,'#C8433F',0); [c.drawArc(skia.Rect.MakeLTRB(x-r*.65,y-r*.65,x+r*.65,y+r*.65),math.degrees(a)+z,34,False,line('#FFFFFF',r*.05,150)) for z in(0,180)]
    ov(c,x+r*1.18,y-r*.66,r*.15,r*.15,'#D7DCE4',5); p=skia.Path(); p.moveTo(x+r*1.18,y-r*.66); p.lineTo(x+r*1.1,y+r*.2); p.lineTo(x+r*.6,y+r*.42); c.drawPath(p,line(OUT,22)); c.drawPath(p,line('#D7DCE4',11))
def fleche_boucle(c,x,y,r,t,h='#FFE14D',w=26):
    a=t*150
    for z in(0,180):
        rc=skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r); 
        for k,hh in((w+14,OUT),(w,h)): c.drawArc(rc,a+z,138,False,line(hh,k))
        q=math.radians(a+z+146); c.save(); c.translate(x+r*math.cos(q),y+r*math.sin(q)); c.rotate(math.degrees(q)+90); poly(c,[(-26,-42),(48,0),(-26,42)],h,7); c.restore()
def chrono(c,x,y,r,v,t):
    rr(c,x-r*.14,y-r*1.32,r*.28,r*.3,8,'#C8433F',8); ov(c,x,y,r*1.08,r*1.08,'#D7DCE4',9); ov(c,x,y,r*.92,r*.92,'#FFFFFF',6)
    p=skia.Path(); p.moveTo(x,y); p.arcTo(skia.Rect.MakeLTRB(x-r*.92,y-r*.92,x+r*.92,y+r*.92),0,180,False); p.close(); c.drawPath(p,fill('#FFE14D',210))
    for i in range(12): a=i*math.pi/6; c.drawLine(x+math.sin(a)*r*.76,y-math.cos(a)*r*.76,x+math.sin(a)*r*.88,y-math.cos(a)*r*.88,line(OUT,r*.04))
    text(c,'15',x+r*.55,y+r*.10,r*.26,'#3B2A2E'); text(c,'30',x,y+r*.70,r*.26,'#3B2A2E'); a=math.radians(v*6); c.drawLine(x,y,x+math.sin(a)*r*.7,y-math.cos(a)*r*.7,line('#C8433F',r*.07)); ov(c,x,y,r*.09,r*.09,OUT,0)
def pince(c,x,y,t,ferme,prise=None):
    c.drawLine(x,250,x,y-60,line(OUT,20)); c.drawLine(x,250,x,y-60,line('#D7DCE4',10)); rr(c,x-60,y-80,120,60,16,'#C8433F',7)
    if prise: prise()
    for d in(-1,1): o=lerp(100,58,ferme); p=skia.Path(); p.moveTo(x+d*36,y-24); p.lineTo(x+d*o,y+46); p.lineTo(x+d*(o-42),y+118); c.drawPath(p,line(OUT,26)); c.drawPath(p,line('#D7DCE4',14))
def cerveau(c,x,y,s,t,zone=0,h='#FFA9BE'):
    """cerveau de profil ; zone : lumiere sur la zone qui ecoute"""
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,20,120,60,150,28,'#F2899F',8); ov(c,150,130,92,62,'#F2899F',8)
    B_=((-180,-20,110),(-120,-120,115),(-10,-165,120),(110,-130,115),(185,-40,105),(140,50,100),(-120,70,105),(10,60,130),(30,-50,150))
    for a,b,r in B_: ov(c,a,b,r+7,r*.86+7,OUT,0)
    for a,b,r in B_: ov(c,a,b,r,r*.86,h,0)
    for d in('M -230 -40 Q -170 -80 -150 -20 Q -130 40 -80 0','M -140 -170 Q -90 -200 -70 -140 Q -50 -80 0 -120','M 20 -230 Q 70 -220 60 -160 Q 60 -110 120 -120','M 170 -120 Q 210 -80 160 -50 Q 120 -20 190 20','M -190 90 Q -130 60 -110 110','M 60 90 Q 110 60 150 90'): svg(c,d,None,9,'#D9688A')
    if zone:
        k=zone*(1+.10*math.sin(t*14)); c.drawCircle(-10,40,190*k+1,radial(-10,40,190*k+1,'#FFF36B',230)); ov(c,-10,40,92,50,'#FFE14D',7); note(c,-14,64,.62,'#C8433F',1)
    c.restore()
def onde_trou(c,y,t,x0,x1,a,b,fant,h='#6CFFB0'):
    """onde avec un silence entre a et b ; fant : avancee de la suite chantee par le cerveau"""
    onde(c,x0,a,y,70,t,.055,h,13); onde(c,b,x1,y,70,t,.055,h,13); c.drawLine(a,y,b,y,line('#FF4A6A',8,200))
    if fant>0:
        p=skia.Path(); x=a; f=True
        while x<=lerp(a,b,fant): v=y+70*(.22+.78*abs(math.sin(x*.0105)*math.sin(x*.0043+1.1)))*math.sin(x*.055+t*7)*1.3; (p.moveTo if f else p.lineTo)(x,v); f=False; x+=4
        pt=line('#FFE14D',14); pt.setPathEffect(skia.DashPathEffect.Make([26,22],0)); c.drawPath(p,pt)
def bouton(c,x,y,s,u,h='#E6322E'):
    c.save(); c.translate(x,y); c.scale(s,s); ov(c,0,60,210,90,'#5A6078',9); q=lerp(-60,14,u); rr(c,-150,q,300,70,0,'#A8221F',0); c.drawLine(-150,q,-150,60,line(OUT,8)); c.drawLine(150,q,150,60,line(OUT,8)); ov(c,0,62,150,60,'#A8221F',0); ov(c,0,q,150,60,h,9); c.restore()
def hp_barre(c,x,y,s,u):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-90,-40),(-40,-40),(30,-100),(30,100),(-40,40),(-90,40)],'#FFFFFF',9); 
    if u<=0: [c.drawArc(skia.Rect.MakeLTRB(-r,-r,r,r),-38,76,False,line('#FFFFFF',14)) for r in(80,120)]
    c.restore()
    if u>0: croix(c,x-120*s,y+110*s,x+120*s,y-110*s,u,26*s)
def grande_bouche(c,x,y,s,o,t,gum=0):
    """grande bouche (dents, langue) ; o ouverture 0-1"""
    c.save(); c.translate(x,y); c.scale(s,s); hh=lerp(30,210,o); p=skia.Path(); p.moveTo(-300,0); p.cubicTo(-150,-hh*1.1-40,150,-hh*1.1-40,300,0); p.cubicTo(170,hh*1.4+30,-170,hh*1.4+30,-300,0); p.close()
    c.drawPath(p,line(OUT,96)); c.drawPath(p,line('#E8506A',78)); c.drawPath(p,fill('#6E1F30')); c.save(); c.clipPath(p,True)
    ov(c,0,hh*1.05+30,190,120,'#FF8E9E',7); c.drawLine(0,hh*.7,0,hh*1.4+30,line('#D9688A',7))
    [rr(c,-220+i*74,-hh*1.1-70+abs(i-2.5)*14,72,110+hh*.12,16,'#FFFFFF',6) for i in range(6)]
    if gum: ov(c,30*math.sin(t*9),hh*.35,120,56,'#FF8FD0',8); ov(c,30*math.sin(t*9)-34,hh*.35-18,26,10,'#FFFFFF',0)
    c.restore(); c.drawPath(p,line(OUT,7)); c.restore()
def gum(c,x,y,s,a=0):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); rr(c,-190,-62,380,124,16,'#D7DCE4',9); [poly(c,[(d*190,-62),(d*216,-40),(d*190,-20),(d*216,2),(d*190,24),(d*216,44),(d*190,62)],'#D7DCE4',7) for d in(-1,1)]; rr(c,-130,-62,260,124,4,'#FF5CA8',8); text(c,'MENTHE',0,17,46,'#FFFFFF',10); c.restore()
def bulle_gum(c,x,y,r):
    ov(c,x,y,r,r,fill('#FF8FD0',225),7); c.drawArc(skia.Rect.MakeLTRB(x-r*.68,y-r*.68,x+r*.68,y+r*.68),195,60,False,line('#FFFFFF',r*.09+2,220))
def sudoku(c,x,y,w,t):
    rr(c,x-w/2,y-w/2,w,w,10,'#FFFDF8',10); random.seed(11); k=w/9
    for i in range(1,9): z=9 if i%3==0 else 4; c.drawLine(x-w/2+i*k,y-w/2,x-w/2+i*k,y+w/2,line(OUT,z)); c.drawLine(x-w/2,y-w/2+i*k,x+w/2,y-w/2+i*k,line(OUT,z))
    for i in range(9):
        for j in range(9):
            if random.random()<.32: text(c,str(random.randint(1,9)),x-w/2+(i+.5)*k,y-w/2+(j+.78)*k,k*.72,'#3B2A2E')
            elif random.random()<.10: text(c,'?',x-w/2+(i+.5)*k,y-w/2+(j+.78)*k,k*.72,'#E6322E')
def carte(c,x,y,s,t,u=1):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-400,-270,800,540,40,'#FFFDF8',10); c.save(); p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(-396,-266,792,532),38,38); c.clipPath(p,True); c.drawRect(skia.Rect.MakeXYWH(-400,-270,800,110),fill('#8E5AD0')); c.restore(); text(c,'CARTE DE CHANTEUR',0,-190,56,'#FFFFFF')
    rr(c,-360,-130,300,360,20,'#BFE3F5',7); c.save(); c.clipRect(skia.Rect.MakeXYWH(-356,-126,292,352)); ver(c,-210,300,1.18,t,0,210,'grin',mic=False,bras_=False); c.restore()
    text(c,'NOM',-20,-84,38,'#8E8B99',align=1); text(c,'VER',-20,2,86,'#3B2A2E',align=1); text(c,"D'OREILLE",-20,84,62,'#3B2A2E',align=1); text(c,'ADRESSE',-20,150,38,'#8E8B99',align=1); text(c,'TA TÊTE',-20,214,62,'#C8433F',align=1); c.restore()
# ------------------------------------------------------------------ decors
def chambre(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#7C6BD0','#C79BE0']))
    for y in range(80,1100,150):
        for x in range((y//150%2)*90+30,W,180): c.drawCircle(x,y,10,fill('#FFFFFF',60))
    rr(c,60,440,300,330,20,'#FFFFFF',8); rr(c,82,462,256,286,8,grad(462,748,['#1D2450','#6C5B94']),5); c.drawLine(210,462,210,748,line('#FFFFFF',12)); ov(c,276,530,32,32,'#FFF3C9',0)
    for d,x in((1,40),(-1,380)): svg(c,f'M {x} 420 L {x+d*90} 420 Q {x+d*50} 620 {x-d*6} 800 Z','#FFB25C',7)
    rr(c,20,400,380,24,12,'#8A5A3A',6)
    # affiche notes, guitare, etagere
    rr(c,770,430,240,300,8,'#FFE14D',7); note(c,880,640,1.7,'#C8433F',1,-6); rr(c,740,800,320,22,6,'#8A5A3A',6)
    for x,h,k in((760,86,'#E98B7B'),(806,110,'#8FC1E8'),(852,74,'#8FCB8A'),(898,100,'#FFD35C')): rr(c,x,800-h,40,h,5,k,5)
    rr(c,956,726,84,74,10,'#4A4E5C',5); ov(c,998,763,24,24,'#8A8896',4)
    rr(c,-20,1090,1120,110,0,'#5A4A9C'); planches(c,1200,'#D8A878','#A06F4C'); ov(c,540,1450,520,120,'#4C8FC9'); ov(c,540,1450,440,94,'#8FC1E8',5)
    # lit
    rr(c,-60,960,330,250,26,'#FFFFFF',8); rr(c,-60,1040,350,190,26,'#E6483D',8); ov(c,60,960,110,46,'#FFFDF8',6)
def tete(c):
    """l'interieur de la tete : petite salle de concert rose"""
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1250,['#B8487A','#FF9DB5'])); random.seed(5)
    for i in range(34):
        x=(i%6)*200+random.uniform(-40,60); y=(i//6)*200+random.uniform(20,90); svg(c,f'M {x-90} {y} Q {x-50} {y-80} {x} {y-10} Q {x+40} {y+60} {x+100} {y-20}',None,26,'#D9688A'); svg(c,f'M {x-90} {y-8} Q {x-50} {y-88} {x} {y-18} Q {x+40} {y+52} {x+100} {y-28}',None,8,'#FFC4D4')
    c.drawCircle(540,800,640,radial(540,800,640,'#FFF0C0',150))
    for x in(130,950): rr(c,x-100,820,200,400,18,'#4A4E5C',8); ov(c,x,1090,74,74,'#2B2A38',7); ov(c,x,1090,30,30,'#8A8896',5); ov(c,x,920,46,46,'#2B2A38',6); ov(c,x,920,17,17,'#8A8896',4)
    for x in range(20,W,104): c.drawLine(x,250,x+52,286,line(OUT,5)); ov(c,x+52,306,20,24,['#FFE14D','#8FE0FF','#B6F09A'][x//104%3],5)
    planches(c,1210,'#C8604A','#8E3A48'); c.drawLine(0,1210,W,1210,line(OUT,7))
def machine(c):
    """la machine a pince"""
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#2B1F5C','#7A3F8C','#3A2060'])); random.seed(3)
    for i in range(60): c.drawCircle(random.uniform(0,W),random.uniform(0,1300),random.uniform(3,9),fill(random.choice(['#FFE14D','#8FE0FF','#FF9DB5']),110))
    rr(c,70,230,940,1160,40,'#E6483D',10); rr(c,120,300,840,860,20,grad(300,1160,['#BFE9FA','#8FC1E8']),9)
    rr(c,40,196,1000,116,30,'#3A2060',9)
    rr(c,170,1200,300,130,16,'#3A2060',8); rr(c,560,1210,360,110,16,'#FFD35C',8); ov(c,840,1262,34,34,'#C8433F',6); c.drawLine(650,1262,650,1190,line(OUT,16)); ov(c,650,1180,30,30,'#4C8FC9',7)
def foule(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#8FE0FF','#FFF1D6'])); [rr(c,i*190-30,480-(i*97)%170,176,900,6,['#C9A0DC','#8FC1E8','#FF9DB5','#8FCB8A','#FFD35C','#C9A0DC'][i],7) for i in range(6)]
    for i in range(6):
        for j in range(3): rr(c,i*190+4,560+j*130,40,66,5,'#FFFFFF',5); rr(c,i*190+72,560+j*130,40,66,5,'#FFFFFF',5)
    c.drawRect(skia.Rect.MakeLTRB(0,900,W,H),grad(900,H,['#B7B4C8','#7A7894'])); c.drawLine(0,900,W,900,line(OUT,7))
def gris(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#0E1E38','#1B3A5C','#0E1E38'])); [c.drawLine(x,0,x,H,line('#2A5278',3,110)) for x in range(0,W,90)]; [c.drawLine(0,y,W,y,line('#2A5278',3,110)) for y in range(0,H,90)]
moteur.DEC.update(chambre=chambre,tete=tete,machine=machine,foule=foule,gris=gris)
def grosplan(c,t,s,x,y,look=(0,0),mouth='o',wide=1.2,brow=1,**k): gars(c,x,y,s,t,look=look,mouth=mouth,wide=wide,brow=brow,**k)
def mini(c,i,x,y,s,t,**k):
    P_=(dict(top='#E98B7B',hair='court',hc='#4A3328'),dict(top='#8E5AD0',hair='couettes',hc='#C4653F',jupe='#5A3A8C',cils=True),dict(top='#4C8FC9',hair='frange',hc='#2B2430'),dict(top='#FFD35C',hair='chignon',hc='#B9B7C2',jupe='#C8433F',lun='#5A3A2E'),dict(top='#5E9B4C',hair='raide',hc='#8A5A3A'),dict(top='#FF9DB5',hair='long',hc='#3A2A2C',jupe='#7A5A8C',cils=True),dict(top='#3F7466',hair='cotes',hc='#F4F1EC',barbe='moustache',bc='#F4F1EC',lun='#4A4E5C'),dict(top='#FFFFFF',raye='#C8433F',hair='boucles',hc='#5A3622'),dict(top='#33466F',hair='court',hc='#C4653F'),dict(top='#F6A623',hair='boucles',hc='#2B2430',jupe='#4B5A7A',cils=True))
    g(c,x,y,s,t,**{**P_[i%10],**dict(ph=i*.7),**k})
# ------------------------------------------------------------------ scenes
def s1(c,t,d):
    te=at(0,'et')-.05; e=t>te; cam(c,1.0+.05*t/d+(.03*beat(t) if e else 0),600,900); decor(c,'chambre'); rayons(c,760,900,t,'#FFE14D',50)
    grosplan(c,t,2.05,322,1610,look=(.75,.1),mouth='o' if e else 'smallo',wide=1.22,L=(-150,-120))
    ov(c,628,994,28,38,'#8E3A48',6); ver(c,652,990,1.22,t,190,215,'talk' if e else 'grin',look=(-.4,.1) if not e else(0,0),wide=1.1,rot=8)
    if e: notes(c,t+1.2,800,600,9,300,260,1.0,.8,C4)
def t1(c,t):
    te=at(0,'il')-.1
    if t<te: titre(c,'UN VER ?!',330,1,150)
    else: titre(c,'IL CHANTE !',330,(t-te)/.2,150,'#FFFFFF')
def s2(c,t,d):
    t2=at(1,'des',1)-.12; tc=at(1,'coincées')-.1
    if t<t2:
        cam(c,1.0+.07*t/t2,540,960); decor(c,'chambre'); gars(c,540,1405,1.35,t,mouth='sad' if t>tc else 'flat',wide=1.1,brow=1,look=(.5*math.sin(t*5),-.5),L=(-150,-330),R=(150,-330),tilt=3*math.sin(t*6))
        for i in range(8):
            a=t*2.6+i*math.pi/4; y=850+60*math.sin(a); 
            if math.sin(a)>-.2: note(c,540+370*math.cos(a),y,1.05,C4[i%4],i%2,10*math.sin(t*6+i))
        titre(c,'COINCÉE !' if t>tc else 'ENCORE ELLE...',350,(t-(tc if t>tc else .05))/.22,124,'#FFE14D' if t>tc else '#FFFFFF'); return
    v=t-t2; decor(c,'tete'); rayons(c,540,850,t,'#FFFFFF',40); pose_(c,540,850,lambda:carte(c,0,0,1.14,t),-3+1.5*math.sin(t*4),pop(v/.28)); notes(c,t,540,560,6,460,170,.9,.6,C4); flash(c,v,.15)
def s3(c,t,d):
    tr=at(2,'Et')-.1; tk=at(2,'15')-.1; tb=at(2,'en',1)-.1
    if t<tr:
        cam(c,1.0+.05*t/tr,540,900); decor(c,'foule'); 
        for i in range(10):
            r=i//5; x=130+(i%5)*205; y=985+r*400; k=t>.15+i*.09; last=i==7
            mini(c,i,x,y,.70,t,look=(.5 if not last else 0,0),mouth='smallo' if not last else 'smile',wide=1.15 if not last else 1,brow=0 if last else 1,blink=last)
            if k and not last: ver(c,x+10,y-316,.56*pop((t-.15-i*.09)/.2)+.01,t+i*.4,10,95,'talk',mic=False,bras_=False,amp=14)
        k=pop((t-.15)/.25); titre(c,'9 SUR 10',400,(t-.1)/.25,170); return
    if t<tk:
        v=t-tr; cam(c,1.0+.06*v,540,940); decor(c,'tete'); platine(c,470,1010,250,t,1.6); fleche_boucle(c,470,1010,330,t); ver(c,850,1330,1.3,t,-30,250,'talk',look=(-.5,.2)); notes(c,t,470,760,7,380,240,.9,.7,C4); titre(c,'LE MÊME BOUT !',390,(t-at(2,'même')+.1)/.22,110); flash(c,v,.15); return
    v=t-tk; cam(c,1.0+.06*v,540,900); decor(c,'tete'); q=(v*1.3)%1 if t>tb else min(1,v/(tb-tk-.1)); chrono(c,540,930,310,lerp(0,30,ease(q)),t)
    if t>tb: fleche_boucle(c,540,930,420,t)
    ver(c,130,1420,.95,t,30,230,'talk',look=(.6,-.4),mic=False); ver(c,950,1420,.95,t+1,-30,230,'talk',look=(-.6,-.4),mic=False)
    titre(c,'EN BOUCLE !' if t>tb else '15 À 30 SECONDES',400,(t-(tb if t>tb else tk))/.22,130 if t>tb else 96); flash(c,v,.15)
def s4(c,t,d):
    tq=at(3,'et')-.1; cam(c,1.0+.05*t/d,540,900); decor(c,'machine'); random.seed(4); T1=at(3,'cette')
    c.save(); c.clipRect(skia.Rect.MakeXYWH(125,305,830,850))
    for i in range(24): x=190+(i%8)*100+random.uniform(-16,16); y=1150-(i//8)*82+random.uniform(-10,10); note(c,x,y,.92,['#FFFFFF','#8FE0FF','#B6F09A','#FFB25C','#C9A0DC'][i%5],i%2,random.uniform(-40,40))
    u=ease(t/T1); up=ease((t-T1-.15)/.6); y=lerp(lerp(470,870,u),600,up); x=540+(8*math.sin(t*9) if up>0 else 40*math.sin(t*4)*(1-u)); on=lambda:(c.drawCircle(x,y+90,150,radial(x,y+90,150,'#FFE14D',230)),note(c,x-10,y+150,1.5,'#FF4A8A',1,6*math.sin(t*7)))
    if t<T1+.15: note(c,530,1000,1.5,'#FF4A8A',1)
    c.translate(0,0); c.drawLine(120,340,960,340,line(OUT,14)); pince(c,x,y,t,ease((t-T1)/.15),on if t>=T1+.15 else None); c.restore()
    ver(c,300,1440,.92,t,20,190,'grin',look=(.4,-.9),mic=False); gars(c,820,1440,.86,t,look=(-.5,-.7),mouth='o',wide=1.2,brow=1,L=(-130,-300))
    if t>tq: [text(c,'?',a,b+14*math.sin(t*7+a),150,'#FFFFFF',24) for a,b in((240,640),(840,640))]
    titre(c,'POURQUOI ELLE ?',292,(t-.1)/.22,96,rot=0)
def s5(c,t,d):
    tp=at(4,'Les')-.1; tr=at(4,'rapides')-.1; tf=at(4,'faciles')-.1; ts=at(4,'avec')-.1
    if t<tp:
        u=ease((t-.3)/(at(4,'personnes')-.2)); cam(c,1.0+.05*t/tp,540,900); decor(c,'foule'); random.seed(6)
        for i in range(24):
            r=i//6; x=80+(i%6)*185+(r%2)*60; y=1000+r*88; 
            if u*24>i: mini(c,i*3+r,x,y,.44+.05*r,t,mouth='talk' if (i+int(t*5))%3==0 else 'smile')
        cherch(c,190,1420,.98,t,0,look=(.5,-.2),mouth='talk',R=(120,-190),blink=False); cherch(c,890,1420,.98,t,1,look=(-.5,-.2),mouth='smile',L=(-120,-190),blink=False)
        text(c,f'{int(3000*u)}',540,620,240,'#FFE14D',28); titre(c,'PERSONNES',350,(t-.1)/.22,100,'#FFFFFF'); return
    if t<tr:
        v=t-tp; cam(c,1.0+.1*v,540,900); decor(c,'scene_'); [ver(c,x,1390,1.1 if x!=540 else 1.5,t+x,0,230,'talk',look=((540-x)/500,0)) for x in(200,880,540)]; titre(c,'LES PIRES !',350,v/.2,140,'#FF7F5C'); flash(c,v,.15); return
    k=0 if t<tf else(1 if t<ts else 2); v=t-(tr,tf,ts)[k]; cam(c,1.0+.05*v,540,960); decor(c,('scene_','chambre','tete')[k])
    if k==0:
        for i in range(14): y=560+i*62; x=(i*311-t*3000)%1600-300; c.drawLine(x,y,x+300,y,line('#FFFFFF',9,170))
        x=540+30*math.sin(t*9); c.save(); c.translate(x,1010-abs(math.sin(t*15))*50); c.rotate(12); note(c,0,120,3.6,'#FF4A8A',0,0,3); [ov(c,q,-10+66,17,20,'#FFFFFF',5) for q in(-8,28)]; [ov(c,q+5,60,8,10,'#2B1A1F',0) for q in(-8,28)]; c.restore()
        for q in(0,1.57): a=t*15+q; c.drawLine(x,1150,x+90*math.cos(a),1220+50*math.sin(a),line(OUT,20)); ov(c,x+90*math.cos(a),1230+50*math.sin(a),34,20,'#FFFFFF',6)
        titre(c,'1. RAPIDES',350,v/.2,140)
    elif k==1:
        rr(c,110,560,860,560,30,'#FFFDF8',10); [c.drawLine(150,660+i*90,930,660+i*90,line('#8E8B99',6)) for i in range(5)]
        L_=((200,980),(310,890),(420,790),(530,700),(640,740),(750,850),(860,960)); u=v*7
        for i,(a,b) in enumerate(L_):
            q=pop(u-i); 
            if q>0: note(c,a-14,b+20-(18*beat(t+i*.1)),1.05*q,['#FF4A8A','#4C8FC9','#5E9B4C','#F6A623'][i%4],0)
        gars(c,850,1420,.82,t,look=(-.4,-.6),mouth='grin',R=(140,-300+20*math.sin(t*9)),L=(-140,-300-20*math.sin(t*9))); ver(c,190,1430,.9,t,20,170,'talk',look=(.4,-.6)); titre(c,'2. FACILES',350,v/.2,140)
    else:
        tz=at(4,'surprise')-.1; o=pop((t-tz)/.25); rayons(c,540,1050,t,'#FFE14D',70 if o>0 else 0); rr(c,300,1020,480,380,14,'#4C8FC9',10); rr(c,500,1020,80,380,0,'#FFE14D',7)
        if o>0:
            y=lerp(1000,760,o); note(c,530,y+70,2.7*o,'#FF4A8A',1,14*math.sin(t*10)); confetti(c,t,34); pose_(c,870,980,lambda:rr(c,-250,-40,500,80,12,'#6FA8DC',9),58)
        else: pose_(c,540,1000-10*abs(math.sin(t*20)),lambda:rr(c,-260,-40,520,80,12,'#6FA8DC',9),3*math.sin(t*26))
        gars(c,140,1420,.74,t,look=(.6,-.4),mouth='o',wide=1.3 if o>0 else 1.1,brow=1); titre(c,'3. SURPRISE !' if o>0 else '3. ET...',350,(t-tz)/.2 if o>0 else v/.2,130)
    flash(c,v,.13)
def s6(c,t,d):
    tc=at(5,'son')+.02; p0,p1=pause(5); ts=at(5,'Des')-.12; tm=at(5,'en')-.1
    if t<ts:
        u=ease((t-tc)/.12); e=t>tc; cam(c,1.0+.06*t,540,1000); decor(c,'chambre'); 
        if e: c.drawRect(skia.Rect.MakeWH(W,H),fill('#1A1030',int(120*u)))
        hp_barre(c,820,800,1.5,(t-tc)/.15 if e else 0); 
        if not e: notes(c,t,820,700,6,200,250,.9,.8,C4)
        bouton(c,540,1290,1.25,u); gars(c,250,1405,1.1,t,look=(.7,.3) if not e else(.6,-.3),mouth='grin' if not e else 'smallo',wide=1.0 if not e else 1.2,R=(210,-190) if not e else(214,-120),L=(-120,-200))
        titre(c,'CHUT...' if e else 'ON COUPE ?',350,(t-(tc if e else .08))/.2,150,'#8FE0FF' if e else '#FFFFFF'); return
    v=t-ts
    if t<tm:
        cam(c,1.0+.05*v,540,960); decor(c,'labo'); rr(c,330,700,520,560,240,'#FFFFFF',10); ov(c,590,960,190,190,'#8FA3B8',9); ov(c,590,960,150,150,'#2B3A50',6); mini(c,2,590,1180,.66,t,mouth='smile',ombre=False); c.save(); c.translate(590,1180); c.scale(.66,.66); chapeau(c,'casque_audio','#FF5C7A','#FF5C7A'); c.restore(); rr(c,300,1150,580,70,20,'#C9D2E0',8)
        cherch(c,170,1420,.95,t,0,look=(.6,-.3),mouth='talk',R=(130,-260),blink=False); cherch(c,930,1420,.95,t,1,look=(-.6,-.3),mouth='smile',L=(-120,-230),blink=False); titre(c,'2005 : LE TEST',350,v/.2,116)
    else:
        w=t-tm; decor(c,'gris'); onde_trou(c,860,t,40,1040,430,690,0); q=pop((w-.35)/.25); rr(c,410,680,300,360,20,fill('#FF4A6A',50),6,'#FF4A6A') if q>0 else None; text(c,'SILENCE',560,650,70*q+1,'#FF7F9C',14); hp_barre(c,560,1180,.9*max(q,.01),(w-.45)/.2); titre(c,'EN PLEIN MILIEU',350,w/.2,106,'#FFFFFF'); flash(c,w,.13)
    flash(c,v,.13)
def s7(c,t,d):
    tz=at(6,'la')-.1; tc=at(6,'continué')-.1; tt=at(6,'toute')-.1
    decor(c,'gris'); z=0 if t<tz else pop((t-tz)/.3); cam(c,1.0+.10*ease(t/d),540,820)
    if t>tc: rayons(c,530,790,t,'#FFE14D',36)
    cerveau(c,540,740,1.35 if t>.25 else 1.35*pop(t/.25)+.01,t,z*(1 if t<tc else 1.25)); onde_trou(c,1210,t,40,1040,340,740,0 if t<tc else ease((t-tc)/.7))
    if t>tt: ver(c,900,1120,.95,t,10,210,'talk',look=(-.5,-.2)); notes(c,t,560,560,8,430,220,1.0,.8,C4)
    titre(c,('DANS LE CERVEAU...' if t<tz else 'ZONE DE L\'ÉCOUTE') if t<tt else 'TOUTE SEULE !',330,(t-(.05 if t<tz else tz if t<tt else tt))/.2,96 if t<tt else 132,'#FFFFFF' if t<tt else '#FFE14D')
def s8(c,t,d):
    tu=at(7,'Un')-.1; tr=at(7,'Raté')-.08; tv=at(7,'et')-.05
    if t<tu:
        cam(c,1.0+.08*t/tu,540,960); decor(c,'chambre'); gars(c,430,1405,1.35,t,look=(.9,-.2),mouth='grin' if t<.4 else 'flat',wide=1.05,brow=-1,R=(220,-330+20*math.sin(t*20)),L=(-110,-140),sueur=True); ver(c,860,1010,1.15,t,-20,170,'talk',look=(-.6,.2)); rr(c,700,1000,330,420,18,'#8A5A3A',9); [rr(c,726,1030+q*125,278,104,10,'#A87048',6) for q in range(3)]; [ov(c,865,1082+q*125,14,14,'#FFD35C',5) for q in range(3)]; notes(c,t,870,760,5,170,240,.8,.8,C4); titre(c,'TAIS-TOI !',350,(t-at(7,'comment')+.1)/.22,150); return
    if t<tr:
        v=t-tu; cam(c,1.0+.06*v,540,900); decor(c,'chambre'); pose_(c,600,820,lambda:sudoku(c,0,0,660,t),3,pop(v/.25)); gars(c,250,1410,1.05,t,look=(.5,-.6),mouth='flat',brow=-1,wide=1.05,sueur=True,R=(150,-200+10*math.sin(t*12)),L=(-90,-250)); titre(c,'SUDOKU ENFER',350,v/.22,118,'#FFFFFF'); flash(c,v,.13); return
    v=t-tr; cam(c,1.0+.04*v,540,900); decor(c,'chambre'); pose_(c,600,820,lambda:sudoku(c,0,0,660,t),3+3*math.sin(t*20)*max(0,1-v*2))
    dors=t<tv; gars(c,250,1410,1.05,t,look=(.2,-.9) if dors else(.9,-.5),mouth='smallo' if dors else 'o',wide=1.0 if dors else 1.3,brow=1,blink=dors,tilt=-8 if dors else 0)
    if dors: [text(c,'z',150-i*26+8*math.sin(t*4+i),850-i*62,54+i*14,'#FFFFFF',14) for i in range(3)]
    else: q=pop((t-tv)/.25); ov(c,640,980,170*q,60*q,'#2B1A1F',8); ver(c,640,980,1.45*max(q,.01),t,10,215,'talk',look=(-.5,.3)); notes(c,t,640,560,8,360,190,.9,.8,C4)
    titre(c,'RATÉ !' if dors else 'IL REVIENT !',385 if dors else 350,(t-(tr if dors else tv))/.2,160 if dors else 136,'#FF7F5C'); flash(c,v,.15)
def s9(c,t,d):
    tb=at(8,'Beaucoup')-.1; tm=at(8,'mais')-.1; cam(c,1.0+.06*t/d,540,940); decor(c,'salon'); rr(c,120,1000,840,330,60,'#4C8FC9',10); rr(c,60,1100,170,290,50,'#3B7DB8',9); rr(c,850,1100,170,290,50,'#3B7DB8',9); rr(c,210,1190,660,170,30,'#8FC1E8',8)
    gars(c,470,1385,1.15,t,look=(.5,.1) if t<tm else(.3,-.6),mouth='smile' if t<tm else 'flat',blink=t<tm and t>.5 and t<tb,brow=0 if t<tm else 1); casque(c,470,1385,1.15); ver(c,760,1200,.9,t,0,190,'talk' if t>tm else 'grin',look=(-.4,0),brow=-1 if t>tm else 0)
    u=min(1,t/(tb-.05)); rr(c,120,560,840,150,40,'#2B2A38',9); rr(c,170,645,740,26,13,'#5A6078',0); rr(c,170,645,max(26,740*u),26,13,'#FF4A8A',0); ov(c,170+740*u,658,24,24,'#FFFFFF',6); text(c,'▶',200,628,44,'#FFFFFF'); text(c,'FIN',890,628,40,'#FFE14D')
    if t<tb: titre(c,"JUSQU'AU BOUT ?",300,(t-.08)/.22,104,'#FFFFFF')
    elif t<tm: titre(c,'LE CONSEIL CLASSIQUE',300,(t-tb)/.22,82)
    else:
        q=(t-tm); k=1+1.6*max(0,1-q/.16); c.save(); c.translate(540,640); c.rotate(-9); c.scale(k,k); rr(c,-400,-105,800,210,24,fill('#FFFDF8',240),16,0xFFE6322E); text(c,'PAS PROUVÉ',0,36,100,'#E6322E'); c.restore(); flash(c,q-.12,.15)
def s10(c,t,d):
    tb=at(9,'bien')-.1; p0,p1=pause(9); tr=p1-.06
    if t<tb:
        cam(c,1.0+.08*t,540,960); decor(c,'noir'); poly(c,[(470,-20),(610,-20),(900,1450),(180,1450)],fill('#FFF3C9',90),0); ver(c,540,1390,1.75,t,0,270,'grin',look=(.8*math.sin(t*3),0),brow=-1); titre(c,'UN COMPLICE ?',350,(t-at(9,'complice')+.1)/.22,118); return
    if t<tr:
        v=t-tb; cam(c,1.0+.12*v,540,900); decor(c,'noir'); q=6*math.sin(t*24)
        for i in range(10): x=150+i*80; svg(c,f'M {x} 520 Q {x+22+q} 800 {x} 1290 L {x+80} 1290 Q {x+102+q} 800 {x+80} 520 Z','#B5303A' if i%2 else '#8E1F2A',6)
        rr(c,110,480,860,56,20,'#FFD35C',8); [ov(c,540+k*70,1330,10,10,'#FFFFFF',0) for k in(-1,0,1) if t>p0]; text(c,'?',540,1020,380,'#FFE14D',34); gars(c,120,1440,.72,t,look=(.6,-.4),mouth='smallo',wide=1.2,brow=1); ver(c,960,1440,.8,t,-10,180,'grin',look=(-.6,-.5),brow=-1); titre(c,'DERRIÈRE...',350,v/.22,110,'#FFFFFF'); flash(c,v,.13); return
    v=t-tr; cam(c,1.0+.05*v+.05*max(0,1-v*4),540,900); decor(c,'noir'); rayons(c,540,880,t,'#FFE14D',90)
    for d_ in(-1,1): u=ease(v/.3); [svg(c,f'M {540+d_*(lerp(0,420,u)+i*lerp(80,26,u))} 480 L {540+d_*(lerp(0,420,u)+(i+1)*lerp(80,26,u))} 480 L {540+d_*(lerp(0,420,u)+(i+1)*lerp(80,26,u))} 1290 L {540+d_*(lerp(0,420,u)+i*lerp(80,26,u))} 1290 Z','#B5303A' if i%2 else '#8E1F2A',5) for i in range(5)]
    grande_bouche(c,540,880,1.05*pop(v/.3)+.01,.35+.65*abs(math.sin(t*9)),t); notes(c,t,540,700,8,460,280,1.1,.8,C4); titre(c,'TA BOUCHE !',350,v/.2,150); flash(c,v,.25)
def s11(c,t,d):
    tt=at(10,'ton')-.1; tv=at(10,'comme')-.1
    if t<tt:
        cam(c,1.0+.05*t,540,960); decor(c,'chambre'); gars(c,330,1405,1.35,t,look=(.4,-.5),mouth='smile',L=(-100,-110),R=(100,-110)); [ov(c,x,y,r,r*.85,'#FFFFFF',7) for x,y,r in((520,860,20),(575,800,32))]
        for x,y,r in((640,650,120),(760,560,130),(890,640,110),(800,740,130),(680,730,110)): ov(c,x,y,r,r*.85,'#FFFFFF',9)
        ov(c,770,655,190,130,'#FFFFFF',0); ver(c,770,760,.72,t,0,170,'talk'); titre(c,'BOUCHE FERMÉE',360,(t-.1)/.22,104,'#FFFFFF'); return
    v=t-tt; e=t>tv; cam(c,1.0+.05*v,540,960); decor(c,'gris'); X,Y,S=540,1690,2.0
    if e: notes(c,t,540,1000,8,470,480,1.0,.7,C4)
    gars(c,X,Y,S,t,look=(0,-.6 if not e else 0),mouth='talk' if e else 'smallo',wide=1.1,brow=1,ombre=False); cerveau(c,X,Y-520*S,.92,t,1)
    for d_ in(-1,1):
        p=skia.Path(); p.moveTo(X+d_*190,Y-500*S); p.cubicTo(X+d_*450,Y-460*S,X+d_*430,Y-215*S,X+d_*70,Y-226*S); c.drawPath(p,line(OUT,26)); c.drawPath(p,line('#8FE0FF',14)); m=skia.PathMeasure(p,False); L=m.getLength()
        for i in range(5): q=((t*1.2+i/5)%1)*L; pt=m.getPosTan(q)[0] if not hasattr(m.getPosTan(q),'x') else m.getPosTan(q); c.drawCircle(pt.x(),pt.y(),34,radial(pt.x(),pt.y(),34,'#FFE14D',255)); c.drawCircle(pt.x(),pt.y(),13,fill('#FFFFFF'))
    titre(c,'PRESQUE COMME EN VRAI' if e else 'LE CERVEAU SE PRÉPARE',330,(t-(tv if e else tt))/.2,78,'#FFE14D' if e else '#FFFFFF'); flash(c,v,.15)
def s12(c,t,d):
    td=at(11,'des')-.1; ta=at(11,'arme')-.15; ts=at(11,'sur')-.1
    if t<td: cam(c,1.0+.08*t/td,540,900); decor(c,'labo'); rayons(c,540,850,t,'#FFFFFF',70); pose_(c,540,880,lambda:(rr(c,-380,-200,760,400,30,'#FFFDF8',11),rr(c,-380,-200,760,90,30,'#C8433F',10),text(c,'2015',0,140,260,'#3B2A2E')),-3,pop((t-.05)/.25)); return
    if t<ta: v=t-td; cam(c,1.0+.05*v,540,960); decor(c,'labo'); [cherch(c,x,1405,1.2,t,i,look=(.4-.8*i,.1),mouth='talk' if i==0 else 'grin',L=(-110,-240) if i else None,R=(110,-240) if not i else None,blink=False) for i,x in((0,290),(1,790))]; [c.drawLine(540,1110,540,1110,line(OUT,1))]; note(c,530,900,1.6,'#FF4A8A',1,8*math.sin(t*6)); titre(c,'DES ANGLAIS TESTENT',350,v/.22,84,'#FFFFFF'); flash(c,v,.13); return
    if t<ts:
        v=t-ta; cam(c,1.0+.07*v,540,960); decor(c,'noir'); poly(c,[(460,-20),(620,-20),(960,1300),(120,1300)],fill('#FFF3C9',110),0); rr(c,300,1140,480,260,14,'#8A5A3A',10); ov(c,540,1140,330,54,'#D7DCE4',9); k=1+.02*math.sin(t*22); pose_(c,540,1130,lambda:(svg(c,'M -270 0 Q -270 -290 0 -290 Q 270 -290 270 0 Z',grad(-290,0,['#FFFFFF','#A7AFC4']),10),ov(c,0,-306,34,28,'#FFD35C',8),text(c,'TOP SECRET',0,-90,70,'#C8433F')),2*math.sin(t*22),k); [ov(c,540+d_*q,1130-160,8,8,'#FFFFFF',0) for d_ in(-1,1) for q in(330,370)]
        gars(c,130,1430,.75,t,look=(.7,-.2),mouth='o',wide=1.3,brow=1); ver(c,950,1430,.85,t,-10,190,'sad',look=(-.7,-.3),wide=1.2,brow=1); titre(c,"L'ARME RIDICULE",350,v/.22,108); flash(c,v,.13); return
    v=t-ts; cam(c,1.0+.05*v,540,900); decor(c,'labo'); random.seed(3)
    for i in range(20): r=i//5; x=110+(i%5)*215+(r%2)*0; y=1010+r*105; mini(c,i*7+r,x,y,.50,t,look=(0,-.2),mouth='smile') if v*18>i else None
    text(c,str(int(98*ease(v/.6))),540,690,270,'#FFE14D',30); titre(c,'VOLONTAIRES',350,v/.22,104,'#FFFFFF'); flash(c,v,.13)
def s13(c,t,d):
    ti=at(12,'Ils')-.1; tr=at(12,'et')-.05; tt=at(12,'un',1)-.1
    if t<ti: cam(c,1.0+.05*t,540,900); decor(c,'scene_'); rayons(c,540,860,t,'#FFE14D',100); q=pop(t/.28); gum(c,540,870+14*math.sin(t*6),2.0*q+.01,-10+4*math.sin(t*5)); confetti(c,t,40); titre(c,'UN CHEWING-GUM !',350,(t-.05)/.2,102); flash(c,t,.25); return
    if t<tr:
        v=t-ti; cam(c,1.0+.08*v,540,1000); decor(c,'labo')
        for i,x in enumerate((200,540,880)):
            mini(c,(1,8,5)[i],x,1405,1.12,t,look=(0,0),mouth=('flat','o')[int(t*6+i)%2],wide=1.0); ov(c,x+(20 if int(t*6+i)%2 else -20)+30,1405-262*1.12+30,26,20,'#FF8FD0',5) if int(t*6+i)%2 else None
        [text(c,'MIAM' if i%2 else 'MÂCHE',x,870-20*beat(t+i*.2),58,'#FFFFFF',14) for i,x in enumerate((200,540,880))]; titre(c,'ILS MÂCHENT...',350,v/.22,114,'#FFFFFF'); flash(c,v,.13); return
    v=t-tr; u=ease((t-tt)/.4); cam(c,1.0+.04*v,540,940); decor(c,'gris')
    if u>0: rr(c,660,710,240,180*u,20,fill('#FFFFFF',30),6,0xFFFFFFFF); c.drawLine(540,730,540,860,line('#FFE14D',18)); poly(c,[(500,840),(580,840),(540,900)],'#FFE14D',6)
    for x,h,k,l in((300,540,'#FF4A8A','SANS'),(780,lerp(540,360,u),'#B6F09A','AVEC')): rr(c,x-120,1250-h,240,h,20,k,9); text(c,l,x,1335,64,'#FFFFFF',14); ver(c,x,1250-h+8,.95,t+x,0,150,'talk' if x<400 else('talk' if u<.5 else 'sad'),mic=x<400,wide=1 if x<400 else 1.15,brow=0 if x<400 else u)
    titre(c,'UN TIERS DE MOINS' if t>tt else 'LA CHANSON REVIENT...',350,(t-(tt if t>tt else tr))/.2,100 if t>tt else 84,'#FFE14D' if t>tt else '#FFFFFF'); flash(c,v,.13)
def s14(c,t,d):
    tl=at(13,'le')-.12; 
    if t<tl: cam(c,1.0+.05*t,540,880); decor(c,'noir'); rayons(c,540,860,t,'#FF8FD0',60); grande_bouche(c,540,880,1.15,.25+.35*abs(math.sin(t*8)),t,1); titre(c,'OCCUPÉE !',375,(t-at(13,'occupée')+.1)/.22,150); return
    v=t-tl; tp=at(13,'perdu')-.1; u=ease((t-tp)/.5); cam(c,1.0+.05*v,540,960); decor(c,'tete'); ver(c,330,1390,1.75,t,0,270,'talk' if t<tp else 'sad',look=(.8,-.3*u),wide=1.0+.2*u,brow=1 if u else 0,mic=t<tp,L=(-90,-40) if u else None,R=(110,-60) if t>=tp else None,cas=True)
    if t>=tp: x=lerp(520,800,u); y=lerp(830,760,u)+14*math.sin(t*5); bulle_gum(c,x,y,60+130*u); microm(c,x,y-34,1.5,18+10*math.sin(t*4)); [note(c,600+i*70,960+i*20+260*((t-tp)*(.8+.2*i)%1),.8,'#8E8B99',i%2,60*(t-tp)) for i in range(3)]
    titre(c,'PLUS DE MICRO !' if t>=tp else 'ET LE VER ?',350,(t-(tp if t>=tp else tl))/.2,112,'#FFE14D' if t>=tp else '#FFFFFF'); flash(c,v,.15)
def s15(c,t,d):
    tq=at(14,'la')-.1; tf=d-1.2; decor(c,'chambre'); cam(c,1.0+.04*t/d,540,900); f=t>tf; r=lerp(20,120,ease(t/1.0)) if not f else 0
    X,Y,S=470,1500,1.75
    gars(c,X,Y,S,t,look=(0,0) if t<tq else(.9,0) if f else(.2,0),mouth='o' if f else 'smallo',wide=1.25 if f else 1.05,brow=1 if t>tq else 0,L=(-140,-250+10*math.sin(t*6)))
    if t>tq: k=pop((t-tq)/.25); ov(c,X+138*S+6,Y-300*S,26*k,34*k,'#8E3A48',6); ver(c,X+138*S+18,Y-300*S,1.12*k+.01,t,120,190,'talk' if not f else 'grin',look=(-.3,0),rot=8)
    if r: bulle_gum(c,X,Y-236*S+r*.55,r)
    elif t<tf+.25: [c.drawLine(X+90*math.cos(a),Y-300+90*math.sin(a),X+190*math.cos(a),Y-300+190*math.sin(a),line('#FF8FD0',16)) for a in np.arange(0,6.28,.785)]
    if t>tq: notes(c,t,820,700,7,230,320,.95,.7,C4)
    titre(c,'ET TOI ?' if t<tq else 'TA CHANSON ?',330,(t-(.05 if t<tq else tq))/.22,150 if t<tq else 124)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15]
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
