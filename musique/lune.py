"""« Au clair de la lune » : le plus vieux chant enregistre du monde, dessine sur du papier en 1860.
Usage : python3 lune.py <voix> <travail> image|video [scenes]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from outils import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="L'HISTOIRE D'UNE CHANSON"; TP=1.09
# (coupe de tete en s, "mot debut_ms|..." mesures sur la voix brute, pause ajoutee (a, duree))
B=[(.10,"Tu 200|connais 300|par 500|cœur 800|le 1000|plus 1100|vieux 1300|chant 1600|enregistré 2000|du 2500|monde_! 2600"),
(.06,"Et 100|pendant 200|148 500|ans, 1300|personne 1800|n'a 2200|pu 2300|l'écouter. 2500"),
(.10,"France, 200|1860. 830|Édouard, 2300|un 3140|typographe, 3300|rêve 4220|d'une 4600|machine 4700|qui 5200|écrit 5400|les 5700|sons. 5900"),
(.09,"Il 100|copie 200|notre 500|oreille_: 800|un 1200|grand 1300|cornet, 1600|une 2270|membrane, 2400|et 3360|une 3500|pointe 3600|toute 4100|fine. 4300"),
(.06,"La 100|pointe 200|gratte 700|un 1000|papier 1100|noirci 1400|à 1900|la 2000|fumée. 2100|Chaque 2660|son 3000|devient 3200|une 3500|vague_! 3600"),
(.06,"Un 100|jour 200|d'avril, 400|quelqu'un 1300|chante 1600|dans 2000|le 2100|cornet_: 2200|«_Au 2690|clair 2800|de 3100|la 3200|lune_» 3300"),
(.07,"Mais 100|comment 200|on 500|réécoute_? 600|On 1330|ne 1400|peut 1500|pas_! 1700|Sa 2300|machine 2400|sait 2800|écrire, 3000|pas 3690|rejouer. 3800"),
(.07,"17 200|ans 500|plus 600|tard, 800|Edison 1500|enregistre 2000|et 2560|rejoue 2640|une 3000|voix. 3100|C'est 3870|lui 4100|qui 4300|devient 4400|célèbre. 4700"),
(.08,"2008. 140|Des 1400|chercheurs 1500|retrouvent 2000|la 2400|feuille, 2500|et 3240|un 3360|ordinateur 3480|suit 4100|chaque 4400|vague. 4700"),
(.04,"Et 100|là, 300|le 720|papier 800|chante_! 1200|Une 1940|voix 2100|aiguë_: 2300|une 2700|femme_? 2800|Un 3410|enfant_? 3600",(1.83,1.4)),
(.10,"Mais 200|il 300|y 400|a 470|une 520|erreur_: 600|la 1040|voix 1200|passe 1400|deux 1800|fois 2000|trop 2200|vite_! 2400"),
(.06,"L'indice 100|était 700|sur 900|la 1000|feuille. 1100|À 1820|côté 2000|de 2200|la 2300|voix, 2400|Édouard 2960|avait 3400|enregistré 3600|un 4200|diapason, 4300|qui 5210|donne 5300|la 5560|bonne 5640|vitesse. 5900"),
(.13,"On 200|ralentit... 300|et 1160|c'est 1300|un 1500|homme_! 1700|Presque 2380|sûrement... 2600|Édouard 3410|lui-même. 3800",(1.02,1.7)),
(.06,"Lui 100|ne 300|s'est 400|jamais 600|entendu. 900|Nous, 1980|si. 2520"),
(.06,"Et 100|toi, 200|tu 820|chanterais 900|quoi 1300|pour 1500|les 1600|gens 1800|du 2000|futur_? 2100")]
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N=len(B); CD=[clipdur(i) for i in range(N)]
DEB=[.05]+[.15]*(N-1); QUE=[.28]*(N-1)+[1.25]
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
# ------------------------------------------------------------------ personnages (inventes)
def edouard(c,x,y,s,t,**k): g(c,x,y,s,t,**{**dict(top='#FFF3DC',gilet='#3F7466',bas='#6A5648',cravate='#C8433F',hair='frange',hc='#C4653F',lun='#8A5A3A',barbe='moustache',bc='#C4653F',pieds='#4A3328',ph=1),**k})
def edison(c,x,y,s,t,**k): g(c,x,y,s,t,**{**dict(top='#3A4A7A',bas='#28375A',cravate='#FFD35C',hair='raide',hc='#4A3328',pieds='#2B2A38',ph=2),**k})
def cherch(c,x,y,s,t,i=0,**k): g(c,x,y,s,t,**{**(dict(top='#FFFFFF',bas='#33466F',cravate='#4C8FC9',hair='court',hc='#2B2430',lun='#2B2A38') if i==0 else dict(top='#FFFFFF',jupe='#7A5A8C',hair='chignon',hc='#7A4B2E',cils=True,cravate='#FF9DB5')),**dict(ph=i*1.4),**k})
def gars(c,x,y,s,t,**k): perso(c,x,y,s,'garcon',t,**{**dict(blink=False),**k})
def ombre_de(c,f,h='#120C22',a=1.0):
    """dessine f en silhouette"""
    p=skia.Paint(ColorFilter=skia.ColorFilters.Blend(col(h,int(255*a)),skia.BlendMode.kSrcIn if a>=1 else skia.BlendMode.kSrcATop)); c.saveLayer(None,p); f(c); c.restore()
# ------------------------------------------------------------------ objets
def onde(c,x0,x1,y,amp,t,k=.09,h='#FFF6E0',w=6,u=1,reg=False,sd=0):
    p=skia.Path(); x=x0; f=True; X1=lerp(x0,x1,u)
    while x<=X1:
        e=1 if reg else .22+.78*abs(math.sin((x+sd*37)*.0105)*math.sin((x-sd*19)*.0043+1.1)); v=y+amp*e*math.sin(x*k+t*7+sd)
        p.moveTo(x,v) if f else p.lineTo(x,v); f=False; x+=4
    if not f: c.drawPath(p,line(h,w))
    return X1
def feuille(c,w,h,t,n=5,k=.09,amp=1,lum=0,u=9,dia=None,visage=None,anim=1):
    """la feuille noircie a la fumee, centree en (0,0) ; dia : intensite de la 2e trace (diapason)"""
    if lum: c.drawCircle(0,0,w*.95,radial(0,0,w*.95,'#FFE9A8',int(170*lum)))
    rr(c,-w/2,-h/2,w,h,14,'#E9D3A2',7); random.seed(5); q=16
    rr(c,-w/2+q,-h/2+q,w-2*q,h-2*q,22,grad(-h/2,h/2,['#4A3A38','#2A2026']),0)
    for i in range(9): c.drawCircle(random.uniform(-w*.42,w*.42),random.uniform(-h*.42,h*.42),random.uniform(20,60),fill('#5E4B46',46))
    st=(h-90)/n
    for i in range(n):
        if visage and i in visage[1]: continue
        y=-h/2+45+st*(i+.5); uu=max(0,min(1,u-i))
        if uu>0:
            if dia is not None: onde(c,-w/2+44,w/2-44,y-st*.18,st*.24*amp,t*anim,k,u=uu,sd=i); onde(c,-w/2+44,w/2-44,y+st*.28,st*.10,t*anim,.16,'#FFD35C' if dia>0 else '#D8C9B0',5+3*dia,uu,True)
            else: onde(c,-w/2+44,w/2-44,y,st*.36*amp,t*anim,k,u=uu,sd=i)
    if visage:
        o=visage[0]; Y=visage[2] if len(visage)>2 else 0
        for d in(-1,1): ov(c,d*w*.17,Y-52,46,50,'#FFFFFF',6); ov(c,d*w*.17,Y-48,25,28,'#2B1A1F',0); ov(c,d*w*.17-9,Y-60,9,9,'#FFFFFF',0); ov(c,d*w*.30,Y+14,26,15,fill('#FF8E93',190),0)
        ov(c,0,Y+44,34+10*o,10+34*o,'#8E2F3C',6)
def phono(c,x,y,s,t,u=9,tourne=1,hi=None,table=True,casse=0):
    """la machine : cornet, membrane, pointe, cylindre noirci ; hi : piece mise en valeur"""
    c.save(); c.translate(x,y); c.scale(s,s)
    if table:
        rr(c,-330,-150,740,34,8,'#A87048',7); [rr(c,q,-116,32,116,5,'#8A5A3A',6) for q in(-300,350)]
    rr(c,-190,-230,26,84,5,'#8A5A3A',6); rr(c,-10,-250,26,104,5,'#8A5A3A',6)
    if hi==0: c.drawCircle(-150,-330,330,radial(-150,-330,330,'#FFE14D',190))
    svg(c,'M -290 -520 Q -60 -400 40 -386 L 40 -296 Q -60 -280 -290 -160 Z',grad(-520,-160,['#F3C96A','#C98F3A']),8)
    for q in(-200,-90): c.drawLine(q,-470+(q+200)*.42,q,-212-(q+200)*.42,line('#8A5A2A',6))
    ov(c,-290,-340,58,180,'#5A3A2E',9); ov(c,-290,-340,40,148,'#3A2430',0); ov(c,-290,-340,58,180,fill('#FFFFFF',0),9,'#E9B24A')
    if hi==1: c.drawCircle(52,-341,170,radial(52,-341,170,'#FFFFFF',240))
    m=5*math.sin(t*34) if tourne else 0; ov(c,52+m,-341,17,60,'#FFE3D2',7)
    # cylindre
    X0,X1,Y0,Y1=150,370,-330,-196
    if hi==2: c.drawCircle(130,-318,170,radial(130,-318,170,'#8FE0FF',240))
    rr(c,X0-24,-280,22,136,5,'#8A5A3A',6); rr(c,X1+4,-280,22,136,5,'#8A5A3A',6)
    rr(c,X0,Y0,X1-X0,Y1-Y0,16,grad(Y0,Y1,['#5A4842','#2A2026']),7); c.save(); c.clipRect(skia.Rect.MakeLTRB(X0+6,Y0+6,X1-6,Y1-6))
    for i in range(3): onde(c,X0+10,X1-10,Y0+30+i*38,12,t*(1.6 if tourne else 0),.13,w=5,u=max(0,min(1,u-i)),sd=i)
    c.restore(); a=t*6*tourne; c.drawLine(X1+26,-262,X1+26+52*math.cos(a),-262+52*math.sin(a),line(OUT,16)); ov(c,X1+26+52*math.cos(a),-262+52*math.sin(a),15,15,'#C8433F',5)
    c.drawLine(64+m,-341,172+m,-318,line(OUT,13)); c.drawLine(64+m,-341,172+m,-318,line('#FFFFFF',6))
    c.restore()
def oreille(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    svg(c,'M 20 -210 C 170 -220 190 -40 120 60 C 80 120 90 190 10 200 C -70 205 -80 120 -60 60 C -110 0 -130 -200 20 -210 Z',SKIN,9)
    svg(c,'M -30 -80 C -20 -160 110 -170 100 -50 C 95 20 40 30 40 90 C 40 130 0 140 -14 110',None,12,'#D9967A'); svg(c,'M 10 -60 C 50 -90 70 -30 30 0 C 0 20 -20 10 -24 -10',None,11,'#D9967A'); c.restore()
def diapason(c,x,y,s,t,v=1):
    c.save(); c.translate(x,y); c.scale(s,s); q=7*math.sin(t*50)*v
    for d in(-1,1):
        for i in range(3): r=80+i*46+(t*60)%46; c.drawArc(skia.Rect.MakeLTRB(-r+d*40,-190-r*.7,r+d*40,-190+r*.7),(-28 if d>0 else 152),56,False,line('#FFD35C',9,int(200*v*(1-i*.28))))
    p=parse(f'M {-48-q} -270 L -48 -90 Q -48 -30 0 -30 Q 48 -30 48 -90 L {48+q} -270'); c.drawPath(p,line(OUT,44)); c.drawPath(p,line('#C9D2E0',28)); c.drawLine(0,-28,0,110,line(OUT,42)); c.drawLine(0,-28,0,110,line('#C9D2E0',26)); ov(c,0,120,30,30,'#C9D2E0',8); c.restore()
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
def toile(c,x,y,r,d):
    for a in(4,28,52,76): q=math.radians(a); c.drawLine(x,y,x+d*r*math.cos(q),y+r*math.sin(q),line('#FFFFFF',4,120))
    for k in(.35,.62,.9): p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(x+d*r*k*math.cos(math.radians(a)),y+r*k*math.sin(math.radians(a))) for i,a in enumerate((4,28,52,76))]; c.drawPath(p,line('#FFFFFF',4,120))
def lune_(c,x,y,r,visage=True,t=0):
    c.drawCircle(x,y,r*2.4,radial(x,y,r*2.4,'#FFF3B0',130)); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r)); q=skia.Path(); q.addOval(skia.Rect.MakeLTRB(x-r*.30,y-r*1.12,x+r*1.5,y+r*.72)); m=skia.Op(p,q,skia.kDifference_PathOp); c.drawPath(m,fill('#FFE88A')); c.drawPath(m,line(OUT,7))
    if visage: svg(c,f'M {x-r*.62} {y+r*.02} Q {x-r*.52} {y+r*.14} {x-r*.42} {y+r*.02}',None,7); svg(c,f'M {x-r*.52} {y+r*.44} Q {x-r*.30} {y+r*.64} {x-r*.10} {y+r*.56}',None,7)
# ------------------------------------------------------------------ decors
def toits(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1300,['#141A4A','#4A3F8C','#A0659C'])); etoiles(c,130,17,1000); random.seed(9); x=-40
    for y0,k in((1010,'#3A3576'),(1130,'#2A2858')):
        x=-40
        while x<W:
            w=random.uniform(150,240); h=random.uniform(0,130); poly(c,[(x,y0-h+90),(x+w*.16,y0-h),(x+w*.84,y0-h),(x+w,y0-h+90),(x+w,1400),(x,1400)],k,6); rr(c,x+w*.62,y0-h-56,34,60,4,'#C8604A',5)
            for q in(.24,.56): rr(c,x+w*q,y0-h+112,34,48,6,'#FFE28A',4)
            x+=w-6
    c.drawRect(skia.Rect.MakeLTRB(0,1250,W,H),grad(1250,H,['#5A6A9C','#2F3764'])); c.drawLine(0,1250,W,1250,line(OUT,7)); [c.drawLine(540+(x-540)*.8,1250,540+(x-540)*1.7,H,line('#2F3764',6,150)) for x in range(-300,1400,110)]
def archives(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1240,['#2E2A4A','#5A4A5C'])); random.seed(31)
    for X in(-30,760):
        rr(c,X,250,350,1010,8,'#5A3A2E',7)
        for j in range(6):
            y=390+j*160; rr(c,X+14,y-126,322,126,4,'#3A2628',4); x=X+24
            while x<X+300: w=random.uniform(26,54); h=random.uniform(70,112); rr(c,x,y-h,min(w,X+330-x),h,4,random.choice(['#8E3A48','#C99A3A','#4A5A8C','#D8C39A','#3F7466']),4); x+=w+3
            rr(c,X+6,y,338,18,3,'#8A5A3A',5)
    rr(c,410,300,260,330,130,'#5A3A2E',7); c.save(); p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(430,320,220,290),110,110); c.clipPath(p,True); c.drawRect(skia.Rect.MakeWH(W,H),grad(320,610,['#1A2358','#6C5B94'])); lune_(c,560,440,46,False); c.restore(); c.drawLine(540,322,540,612,line('#5A3A2E',12))
    planches(c,1240,'#8A5A4A','#4A3038'); c.drawCircle(540,900,620,radial(540,900,620,'#FFD98A',80)); toile(c,0,0,330,1); toile(c,W,0,300,-1)
def atelier_(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#F3D3A0','#D9A06A']))
    rr(c,60,430,330,470,14,'#FFFFFF',7); rr(c,82,452,286,426,6,grad(452,878,['#8ED0F2','#FDEBC8']),5)
    for x,h,k in((86,150,'#8E97AE'),(160,220,'#A7AFC4'),(240,130,'#8E97AE'),(300,190,'#A7AFC4')): rr(c,x,876-h,66,h,3,k,4); poly(c,[(x-6,876-h),(x+33,846-h),(x+72,876-h)],'#6A7288',4)
    c.drawLine(225,452,225,878,line('#FFFFFF',13)); c.drawLine(82,660,368,660,line('#FFFFFF',13))
    rr(c,650,430,370,470,10,'#8A5A3A',7); random.seed(2); L='ABCDEFGHIJKLMNOPQRSTUVWX'
    for j in range(5):
        for i in range(4): rr(c,668+i*86,450+j*88,76,76,6,'#E9C9A0',5); text(c,L[j*4+i],706+i*86,507+j*88,50,'#5A3A2E')
    c.drawLine(440,250,640,250,line(OUT,7)); [(c.drawLine(q,250,q,262,line(OUT,5)),rr(c,q-38,258,76,104,4,'#FFFDF8',5),[c.drawLine(q-24,284+z*18,q+24,284+z*18,line('#8E8B99',4)) for z in range(4)]) for q in(490,590)]
    rr(c,-20,1060,1120,130,0,'#A86F4A',6); planches(c,1190,'#B37B4E','#7A4F38'); c.drawCircle(540,700,700,radial(540,700,700,'#FFF0C0',90))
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
moteur.DEC.update(scene_=scene_,toits=toits,archives=archives,atelier_=atelier_,labo=labo,noir=noir)
C4=('#FFE14D','#FF9DB5','#8FE0FF','#B6F09A')
def sepia(c,f):
    p=skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.42,.44,.14,0,.06, .36,.42,.12,0,.02, .26,.32,.12,0,.0, 0,0,0,1,0])); c.saveLayer(None,p); f(c); c.restore()
def pose_(c,x,y,f,a=0,k=1): c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); f(); c.restore()
# ------------------------------------------------------------------ scenes
def s1(c,t,d):
    cam(c,1.0+.06*t/d,540,900); decor(c,'toits'); lune_(c,150,560,92,True,t)
    k=1+.025*math.sin(t*9); pose_(c,590,840,lambda:feuille(c,700,560,t,4,.075,lum=.8,anim=1.4),-3+1.5*math.sin(t*3),k)
    notes(c,t+1.4,590,840,9,470,440,1.05,.55,C4)
    gars(c,250,1405,1.0,t,look=(.7,-.5),mouth='o' if t>.25 else 'grin',wide=1.25,brow=1,L=(-140,-300+14*math.sin(t*9)),R=(150,-300-14*math.sin(t*9)))
def t1(c,t): titre(c,'1860' if t>at(0,'vieux')-.1 else 'TU LA CONNAIS !',330 if t<at(0,'vieux')-.1 else 390,1 if t<at(0,'vieux')-.1 else (t-at(0,'vieux')+.1)/.25,112 if t<at(0,'vieux')-.1 else 190)
def s2(c,t,d):
    tp=at(1,'personne')-.1; cam(c,1.0+.07*t/d,540,960); decor(c,'archives')
    if t<tp:
        u=ease(t/(tp-.35)); an=int(round(148*u)); pose_(c,540,900,lambda:feuille(c,430,340,0,3,.09,anim=0),2)
        for i in range(12): q=(t*.6+i/12)%1; c.drawCircle(330+i*38,760+q*330,5+i%3*2,fill('#E9D3A2',int(200*(1-q))))
        text(c,str(an),540,650,230,'#FFE14D',26); titre(c,'ANS DE SILENCE',330,(t-.05)/.25,106,'#FFFFFF')
        gars(c,190,1405,.86,t,look=(.7,-.4),mouth='smallo',R=(110,-160))
    else:
        v=t-tp; pose_(c,700,960,lambda:feuille(c,470,560,0,4,.09,anim=0),4)
        gars(c,330,1405,1.2,t,look=(.9,-.1),mouth='flat',brow=1,R=(170,-330),L=(-150,-330),tilt=5,sueur=True)
        c.save(); k=pop((v-.35)/.25); c.translate(840,600); c.scale(k,k); ov(c,0,0,120,120,'#FFFFFF',9); oreille(c,0,0,.42); c.restore(); croix(c,765,680,915,520,(v-.6)/.2,22)
        titre(c,'CHUT... RIEN !',360,(v-.1)/.25,116,'#FFFFFF'); flash(c,v,.15)
def s3(c,t,d):
    t2=at(2,'Édouard')-.12; tr=at(2,'rêve')-.1; decor_='atelier_'
    if t<t2:
        cam(c,1.0+.10*t/t2,540,860); decor(c,'collines'); c.drawRect(skia.Rect.MakeLTRB(0,1080,W,H),grad(1080,H,['#E8D3AE','#C9A97C'])); c.drawLine(0,1080,W,1080,line(OUT,6)); random.seed(4)
        for i in range(5): x=i*220-20; h=[330,420,360,440,340][i]; rr(c,x,1110-h,212,h,4,['#F7E2C0','#E9C9A0','#F3D9C0','#EFE3CB','#F7E2C0'][i]); poly(c,[(x-10,1110-h),(x+30,1030-h),(x+182,1030-h),(x+222,1110-h)],'#6A7288'); [rr(c,x+26+q*62,1140-h+z*100,40,62,5,'#8FC1E8',4) for q in range(3) for z in range(2)]
        x=lerp(-260,700,t/t2); [ (ov(c,x+q,1270,62,62,'#8A5A3A',8),[c.drawLine(x+q,1270,x+q+58*math.cos(t*8+a),1270+58*math.sin(t*8+a),line(OUT,6)) for a in(0,1.05,2.1,3.14,4.2,5.25)]) for q in(-120,130)]; svg(c,f'M {x-190} 1080 L {x+190} 1080 Q {x+200} 1230 {x+120} 1240 L {x-120} 1240 Q {x-200} 1230 {x-190} 1080 Z','#8E3A48',8); rr(c,x-150,1000,300,86,18,'#5A2432',7); rr(c,x-60,1104,120,70,10,'#FFE9B0',6)
        titre(c,'FRANCE',360,(t-.05)/.25,120,'#FFFFFF'); titre(c,'1860',560,(t-at(2,'1860'))/.25,230); return
    v=t-t2; cam(c,1.0+.05*v,540,980); decor(c,'atelier_')
    if t<tr:
        rr(c,560,1130,470,290,10,'#8A5A3A',8); rr(c,530,1100,530,44,8,'#A87048',7); [ (rr(c,590+i*92,1034-(abs(math.sin(t*9+i))*22 if i==int(t*6)%5 else 0),74,70,6,'#C9D2E0',6),text(c,'SONS!'[i],627+i*92,1088-(abs(math.sin(t*9+i))*22 if i==int(t*6)%5 else 0),50,'#2B2A38')) for i in range(5)]
        edouard(c,330,1405,1.2,t,look=(.7,.3),mouth='grin',R=(170,-250+30*math.sin(t*9)),L=(-110,-140),blink=False)
        bulle(c,'ÉDOUARD',330,770,(v-.08)/.25,72,(330,850)); titre(c,'TYPOGRAPHE',390,(t-at(2,'typo')+.05)/.25,124)
    else:
        w=t-tr; edouard(c,300,1405,1.2,t,look=(.6,-.8),mouth='o' if w>.6 else 'smile',wide=1.12,brow=1,L=(-120,-120),R=(100,-250),blink=False)
        for x,y,r in((470,900,20),(520,840,32)): ov(c,x,y,r,r*.85,'#FFFFFF',6)
        k=pop(w/.3); c.save(); c.translate(660,660); c.scale(k,k)
        for x,y,r in((-250,20,120),(-130,-90,140),(60,-110,150),(230,-50,140),(280,60,110),(100,120,140),(-110,120,140)): ov(c,x,y,r,r*.85,'#FFFFFF',9)
        ov(c,20,10,290,150,'#FFFFFF',0); note(c,-250,40,1.0,'#C8433F',0,8*math.sin(t*6)); c.drawLine(-170,10,-60,10,line(OUT,12)); poly(c,[(-66,-20),(-20,10),(-66,40)],OUT,0); rr(c,10,-90,270,200,10,'#3A2C2E',7); [onde(c,30,262,-50+i*58,18,t,.12,u=max(0,min(1,(w-.4)*2.2-i*.6)),sd=i) for i in range(3)]; c.restore()
        titre(c,'ÉCRIRE LES SONS',350,(t-at(2,'écrit')+.15)/.25,104)
    flash(c,v,.18)
def s4(c,t,d):
    t1_=at(3,'un')-.1; tm=at(3,'une')-.1; tp=at(3,'et')-.05
    if t<t1_:
        cam(c,1.0+.08*t/t1_,540,900); decor(c,'noir'); oreille(c,560,870,1.6*max(.01,pop(t/.3)))
        for i in range(3): q=(t*1.6+i/3)%1; r=60+180*q; c.drawArc(skia.Rect.MakeLTRB(170-r,870-r,170+r,870+r),-40,80,False,line('#FFE14D',14,int(255*(1-q))))
        note(c,130,900,1.3,'#FF9DB5',1,8*math.sin(t*8)); titre(c,'COPIER L\'OREILLE',340,(t-.05)/.25,106); return
    hi=0 if t<tm else(1 if t<tp else 2); v=t-(t1_,tm,tp)[hi]; z=ease(v/.4); fx,fy=((430,900),(640,890),(720,900))[hi]
    cam(c,1.0+[.10,.42,.52][hi]*z,lerp(540,fx,z),lerp(960,fy,z)); decor(c,'atelier_'); phono(c,520,1400,1.24,t,9,1,hi)
    titre(c,('1. LE CORNET','2. LA MEMBRANE','3. LA POINTE')[hi],350,v/.25,112); flash(c,v,.14)
def s5(c,t,d):
    t2=at(4,'Chaque')-.1; ts=at(4,'noirci')-.1
    if t<t2:
        cam(c,1.0+.10*t/t2,540,900); decor(c,'atelier_'); rr(c,130,560,820,520,40,grad(560,1080,['#5A4842','#2A2026'] if t>ts else ['#FFFDF8','#E9D3A2']),10)
        if t>ts: c.drawRect(skia.Rect.MakeLTRB(0,0,W,H),fill('#2A2026',int(60*min(1,(t-ts)*2))))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(136,566,944,1074)); u=(t/t2)*2.6
        for i in range(4): onde(c,170,910,630+i*122,40,t*.6,.07,'#FFF6E0' if t>ts else '#C9B48A',9,max(0,min(1,u-i*.55)),sd=i)
        c.restore(); i=min(3,int(u/.55)) if u<2.6 else 3; px=170+740*max(0,min(1,u-i*.55)); py=630+i*122+18*math.sin(t*30); poly(c,[(px,py),(px+130,py-190),(px+176,py-160)],'#FFFFFF',9); c.drawLine(px+150,py-176,px+420,py-520,line(OUT,34)); c.drawLine(px+150,py-176,px+420,py-520,line('#C98F3A',20))
        # lampe et fumee
        rr(c,120,1290,150,90,14,'#C98F3A',7); svg(c,'M 160 1290 Q 140 1190 195 1130 Q 250 1190 230 1290 Z','#FFE9B0',6); svg(c,f'M 176 1284 Q 168 1230 {195+6*math.sin(t*12)} 1196 Q 222 1230 214 1284 Z','#FFA22C',4)
        for i in range(9): q=(t*.7+i/9)%1; c.drawCircle(200+(120+i*16)*q+30*math.sin(t*3+i),1130-420*q,24+64*q,fill('#2A2026',int(150*(1-q))))
        titre(c,'GRATT... GRATT...' if t<ts else 'PAPIER + FUMÉE',340,(t-(.05 if t<ts else ts))/.25,104,'#FFFFFF' if t<ts else '#FFE14D'); return
    v=t-t2; cam(c,1.0+.05*v,540,960); decor(c,'noir'); tw=at(4,'vague')-.1
    for i,(h,n_) in enumerate((('#FF9DB5',0),('#8FE0FF',1),('#FFE14D',0))):
        y=640+i*210; q=pop((v-i*.18)/.25); note(c,170,y+30,1.15*q+.01,h,n_,10*math.sin(t*7+i)); c.drawLine(270,y,350,y,line('#FFFFFF',12)) if q>.5 else None
        onde(c,390,990,y,[36,64,92][i],t,[.12,.08,.05][i],h,13,ease((v-.15-i*.18)/.45),sd=i*2)
    titre(c,'UN SON = UNE VAGUE',360,(v-.05)/.25,96); flash(c,v,.15)
def silh(c,x,y,s,t,a=1.0,chante=True,lumiere=0):
    f=lambda c:edouard(c,x,y,s,t,look=(.8,0),mouth='talk' if chante else 'grin',L=(-126,-120+10*math.sin(t*5)),R=(134,-150-10*math.sin(t*5)),ombre=False,blink=False)
    if a>=1: ombre_de(c,f)
    else:
        f(c)
        if a>0: ombre_de(c,f,a=a)
def s6(c,t,d):
    tq=at(5,'quelqu')-.1; ta=at(5,'«')-.1
    if t<tq:
        cam(c,1.0+.09*t/tq,540,900); decor(c,'atelier_'); c.save(); c.translate(540,860); c.rotate(2*math.sin(t*5)); rr(c,-280,-250,560,560,22,'#FFFDF8',9); rr(c,-280,-250,560,150,22,'#C8433F',9); [ov(c,q,-250,20,38,'#8E97AE',6) for q in(-170,0,170)]; text(c,'AVRIL',0,-140,104,'#FFFFFF'); text(c,'9',0,232,330*max(.02,pop((t-.15)/.25)),'#3B2A2E'); c.restore(); titre(c,'1860',340,1,120); return
    v=t-tq; cam(c,1.0+.06*v,540,960); decor(c,'noir'); c.drawCircle(250,1000,480,radial(250,1000,480,'#FFD98A',150)); phono(c,690,1400,1.02,t,(v*1.5),1); silh(c,205,1400,1.12,t)
    for i in range(5): q=(t*.9+i/5)%1; note(c,lerp(270,420,q),lerp(980,1050,q)-60*math.sin(math.pi*q),.75*(1-q*.4),C4[i%4],i%2,10*math.sin(t*5+i))
    k=pop((v-.25)/.25); text(c,'?',205,800,200*k+1,'#FFE14D',24*k)
    if t>ta: lune_(c,790,600,110*pop((t-ta)/.3)+1,True); titre(c,'AU CLAIR DE LA LUNE',350,(t-ta)/.25,92)
    else: titre(c,'MAIS QUI ?',350,(v-.1)/.25,120,'#FFFFFF')
    flash(c,v,.15)
def s7(c,t,d):
    to=at(6,'On')-.08; ts=at(6,'Sa')-.1; tp=at(6,'pas',1)-.08
    if t<ts:
        e=t>to; q=8*math.sin(t*46)*max(0,1-(t-to)*3) if e else 0; c.translate(q,0); cam(c,1.0+.07*t/ts,540,980); decor(c,'atelier_'); pose_(c,800,930,lambda:feuille(c,400,460,0,4,.09,anim=0),5)
        edouard(c,400,1405,1.3,t,look=(.8,0) if not e else(0,.1),mouth='smallo' if not e else 'sad',wide=1.1,brow=1,R=(200,-330) if not e else(130,-120),L=(-110,-120),tilt=8 if not e else 0,sueur=e,blink=False)
        if not e: [text(c,'?',x,y+14*math.sin(t*6+x),150,'#FFE14D',22) for x,y in((130,720),(560,640))]
        titre(c,'ON RÉÉCOUTE ?' if not e else 'IMPOSSIBLE !',360,(t-(to if e else .1))/.25,116,'#FF7F5C' if e else '#FFFFFF'); flash(c,t-to,.15) if e else None; return
    v=t-ts; cam(c,1.0+.05*v,540,960); decor(c,'noir'); phono(c,560,1405,1.02,t,(v*1.6))
    for x,s_,u,ok in((280,'ÉCRIRE',(t-at(6,'écrire')+.1)/.25,1),(800,'REJOUER',(t-tp)/.25,0)):
        k=pop(u); c.save(); c.translate(x,640); c.scale(k,k); rr(c,-220,-120,440,240,34,'#FFFFFF',9); text(c,s_,0,-24,74,'#3B2A2E'); 
        if ok: c.drawPath(parse('M -54 50 L -14 86 L 62 14'),line('#4CA64C',26))
        else: c.drawLine(-46,14,46,92,line('#E6322E',26)); c.drawLine(46,14,-46,92,line('#E6322E',26))
        c.restore()
    titre(c,'SA MACHINE',360,(v-.05)/.25,110); flash(c,v,.15)
def phonographe(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-190,-90,380,90,10,'#8A5A3A',8); rr(c,-120,-190,240,84,14,'#D7DCE4',7); [c.drawLine(q,-186,q+14,-110,line('#8E97AE',4)) for q in range(-100,110,22)]; a=t*8; c.drawLine(140,-148,140+50*math.cos(a),-148+50*math.sin(a),line(OUT,14)); ov(c,140+50*math.cos(a),-148+50*math.sin(a),14,14,'#C8433F',5)
    k=1+.04*math.sin(t*18); c.scale(k,k); svg(c,'M -14 -190 Q -20 -270 -110 -390 L 150 -390 Q 40 -270 24 -190 Z','#E9B24A',8); ov(c,20,-392,132,36,'#8A5A2A',8); c.restore()
def s8(c,t,d):
    te=at(7,'Edison')-.12; tc=at(7,'C')-.12
    if t<te:
        u=ease(t/(te-.2)); cam(c,1.05,540,960); decor(c,'toits'); an=int(round(lerp(1860,1877,u))); c.save(); c.translate(540,850); rr(c,-330,-230,660,470,26,'#FFFDF8',9); rr(c,-330,-230,660,110,26,'#4C8FC9',9); [ov(c,q,-230,20,36,'#8E97AE',6) for q in(-200,0,200)]; text(c,str(an),0,118,196,'#3B2A2E'); c.restore()
        for i in range(4): q=(t*2.2+i/4)%1; c.save(); c.translate(540+500*q*(1 if i%2 else -1),1000+300*q*q); c.rotate(200*q*(1 if i%2 else -1)); rr(c,-70,-50,140,100,8,fill('#FFFDF8',int(255*(1-q))),4); c.restore()
        titre(c,'17 ANS PLUS TARD',360,(t-.05)/.25,100,'#FFFFFF'); return
    if t<tc:
        v=t-te; cam(c,1.0+.06*v,540,980); decor(c,'scene_'); tr=at(7,'rejoue')-.1; rr(c,560,1200,440,210,10,'#6E4634',8); phonographe(c,780,1200,1.1,t); edison(c,310,1405,1.22,t,look=(.7,.1),mouth='talk' if t<tr else 'grin',R=(170,-260),L=(-120,-160) if t<tr else(-150,-340),wide=1.1,blink=False)
        if t>tr: notes(c,t,800,760,7,220,300,.9,.8,C4)
        titre(c,'EDISON',350,v/.25,150) if t<tr else titre(c,'ÇA REJOUE !',350,(t-tr)/.25,124); flash(c,v,.15); return
    v=t-tc; cam(c,1.0+.05*v,540,980); decor(c,'scene_'); poly(c,[(560,120),(860,120),(1060,1450),(440,1450)],fill('#FFF3C9',90),0); confetti(c,t,40)
    edison(c,740,1400,1.12,t,mouth='grin',L=(-140,-340+14*math.sin(t*9)),R=(140,-340-14*math.sin(t*9)),blink=False)
    c.drawRect(skia.Rect.MakeLTRB(-20,0,400,1920),fill('#120C22',120)); edouard(c,190,1400,.9,t,look=(.7,-.2),mouth='sad',brow=1,R=(60,-170),L=(-60,-170),blink=False); pose_(c,190,1255,lambda:feuille(c,180,150,0,2,.12,anim=0)); titre(c,'LA STAR !',350,(v-.05)/.25,140); flash(c,v,.2)
def s9(c,t,d):
    td=at(8,'Des')-.12; te=at(8,'et')-.1
    if t<td:
        cam(c,1.0+.09*t/td,540,960); decor(c,'archives'); titre(c,'2008',420,(t-.05)/.25,240); u=ease((t-.4)/.6); rr(c,240,900,600,420,12,'#8A5A3A',9); rr(c,270,lerp(960,1010,u),540,250,10,'#A87048',8); ov(c,540,lerp(1090,1140,u),34,26,'#E9C46A',6)
        if u>.05: pose_(c,540,lerp(960,850,u),lambda:feuille(c,440,220,0,2,.09,anim=0,lum=u)); rr(c,270,lerp(960,1010,u),540,250,10,'#A87048',8); ov(c,540,lerp(1090,1140,u),34,26,'#E9C46A',6)
        return
    if t<te:
        v=t-td; cam(c,1.0+.06*v,540,980); decor(c,'archives'); pose_(c,540,960,lambda:feuille(c,420,330,0,3,.09,anim=0,lum=.8),2*math.sin(t*4),pop(v/.3)); cherch(c,200,1405,1.08,t,0,look=(.7,-.1),mouth='o',wide=1.2,brow=1,R=(130,-330),blink=False); cherch(c,880,1405,1.08,t,1,look=(-.7,-.1),mouth='grin',wide=1.15,L=(-130,-330),blink=False); titre(c,'RETROUVÉE !',360,(t-at(8,'retr')+.1)/.25,124); flash(c,v,.15); return
    v=t-te; cam(c,1.0+.06*v,540,960); decor(c,'labo'); ecran(c,540,790,900,600); u=ease(v/(d-te-.2))
    for i in range(3):
        y=640+i*150; onde(c,130,950,y,52,0,.06,'#5A7A9C',6,1,sd=i); x=onde(c,130,950,y,52,0,.06,'#6CFFB0',11,max(0,min(1,u*3-i)),sd=i)
        if 0<u*3-i<1: c.drawLine(x,y-74,x,y+74,line('#FF4A6A',9)); c.drawCircle(x,y,60,radial(x,y,60,'#FF4A6A',200))
    cherch(c,190,1420,.76,t,0,look=(.5,-.7),mouth='smallo',wide=1.15,R=(120,-280),blink=False); cherch(c,900,1420,.76,t,1,look=(-.5,-.7),mouth='o',wide=1.15,blink=False); titre(c,f'LECTURE {int(u*100)} %',360,v/.2,104,'#B6F09A'); flash(c,v,.15)
def s10(c,t,d):
    tc=at(9,'chante')-.1; p0,p1=pause(9); tv=at(9,'Une')-.1; tf=at(9,'une',1)-.05; te=at(9,'Un',2)-.05
    sing=tc<t; o=abs(math.sin(t*15)) if sing and t<tv else(.3+.3*math.sin(t*8) if sing else .05)
    if t<tv:
        cam(c,1.0+.09*t/tv,540,900); decor(c,'labo'); sh=1+(.03*math.sin(t*30) if sing else 0); pose_(c,540,880,lambda:feuille(c,740,640,t,5,.13 if sing else .09,lum=.6 if sing else 0,visage=(o,(1,2,3),10),anim=2.2 if sing else 0),(4*math.sin(t*14) if sing else 0),sh)
        if sing: notes(c,t,540,640,11,520,300,1.0,.95,C4)
        cherch(c,150,1420,.74,t,0,look=(.6,-.7),mouth='o',wide=1.25,brow=1,L=(-120,-300),R=(120,-300),blink=False); cherch(c,930,1420,.74,t,1,look=(-.6,-.7),mouth='o',wide=1.25,brow=1,L=(-120,-300),R=(120,-300),blink=False)
        titre(c,'ÇA CHANTE !',350,(t-tc)/.22,140); flash(c,t-tc,.2); return
    v=t-tv; cam(c,1.0+.05*v,540,960); decor(c,'noir')
    for x,u,f,s_ in((300,t-tf,lambda c:g(c,300,1300,1.05,t,top='#fff',jupe='#ffffff',hair='long',mouth='talk',ombre=False,blink=False),'FEMME ?'),(790,t-te,lambda c:g(c,790,1300,.78,t,top='#fff',jupe='#ffffff',hair='couettes',mouth='talk',ombre=False,blink=False),'ENFANT ?')):
        k=pop(u/.25)
        if k>0: c.drawCircle(x,1040,300,radial(x,1040,300,'#FFD98A',int(170*min(1,k)))); c.save(); c.translate(x,1300); c.scale(k,k); c.translate(-x,-1300); ombre_de(c,f); c.restore(); text(c,s_,x,690,78*k+1,'#FFE14D',20*k)
    if t<tf: pose_(c,540,930,lambda:feuille(c,560,440,t,3,.14,lum=.5,visage=(o,(0,1,2),0),anim=2),3*math.sin(t*12))
    titre(c,'UNE VOIX AIGUË',400,v/.22,112,'#FFFFFF'); t<tf and notes(c,t,540,720,6,380,230,.7,.8); flash(c,v,.15)
def s11(c,t,d):
    tl=at(10,'la')-.1; t2=at(10,'deux')-.1
    if t<tl:
        cam(c,1.0+.09*t/tl,540,960); decor(c,'labo'); q=pop(t/.2); poly(c,[(540,520),(860,1080),(220,1080)],'#FFD35C',14); text(c,'!',540,1030,380,'#3B2A2E'); gars(c,190,1415,.86,t,look=(.6,-.5),mouth='o',wide=1.25,brow=1,L=(-130,-320),R=(130,-320)); cherch(c,890,1415,.86,t,1,look=(-.6,-.4),mouth='o',wide=1.25,brow=1,L=(-130,-300),R=(130,-300),blink=False); titre(c,'ERREUR !',380,t/.2,160,'#FF7F5C'); return
    v=t-tl; q=9*math.sin(t*52) if t>t2 else 0; c.translate(q,0); cam(c,1.0+.06*v,540,960); decor(c,'labo')
    for i in range(12): y=520+i*70; x=(i*311-t*2600)%1500-300; c.drawLine(x,y,x+240,y,line('#FFFFFF',9,170))
    pose_(c,640,800,lambda:feuille(c,620,480,t,4,.17,visage=(abs(math.sin(t*22)),(1,2),6),anim=4),6*math.sin(t*24)); compteur(c,270,1150,200,lerp(1.2,2,ease(v/.5)),t); gars(c,820,1410,.92,t,look=(-.5,-.5),mouth='o',wide=1.3,brow=1,L=(-140,-330),R=(140,-330),sueur=True)
    titre(c,'2 × TROP VITE !' if t>t2 else 'ÉCOUTE BIEN...',360,(t-(t2 if t>t2 else tl))/.2,118,'#FF7F5C' if t>t2 else '#FFFFFF'); flash(c,v,.15)
def s12(c,t,d):
    ta=at(11,'À')-.1; te=at(11,'Édouard')-.1; td=at(11,'diapason')-.1; tq=at(11,'qui')-.1
    if t<te:
        z=ease((t-ta)/.6); cam(c,1.0+.55*z,lerp(540,520,z),lerp(960,900,z)); decor(c,'noir'); pose_(c,540,900,lambda:feuille(c,860,800,0,4,.07,dia=ease((t-ta-.4)/.4),anim=0,lum=.3))
        mx=lerp(760,640,z)+(150*math.sin(t*3)*(1-z)); my=lerp(1000,870,z)+60*math.sin(t*2.4)*(1-z)
        if t<ta+.5: loupe(c,mx,my,150,-35)
        titre(c,'UN INDICE...' if t<ta else 'UNE 2e LIGNE !',340,(t-(.05 if t<ta else ta+.45))/.22,120)
        return
    if t<tq:
        v=t-te; cam(c,1.0+.05*v,540,970); decor(c,'atelier_'); phono(c,420,1400,.86,t,9); edouard(c,900,1405,1.0,t,look=(-.6,-.2),mouth='grin' if t>td else 'smile',L=(-150,-250),R=(110,-140),blink=False); diapason(c,600,lerp(600,800,ease((t-td+.5)/.5)) if t<td+.1 else 800,1.0 if t>td-.5 else .01,t,1)
        titre(c,'LE DIAPASON' if t>td else 'IL AVAIT TOUT PRÉVU',360,(t-(td if t>td else te))/.22,118 if t>td else 88); flash(c,v,.15); return
    v=t-tq; cam(c,1.0+.05*v,540,960); decor(c,'noir'); diapason(c,300,880,1.5,t,1); onde(c,470,1010,820,46,t*.6,.085,'#FFD35C',13,1,True); [c.drawLine(508+i*74,740,508+i*74,900,line('#FFFFFF',5,150)) for i in range(7)]; text(c,'TIC TIC TIC TIC',740,690,56,'#FFFFFF',14); gars(c,840,1410,.80,t,look=(-.5,-.6),mouth='grin',wide=1.1,L=(-120,-280)); titre(c,'LA BONNE VITESSE',360,v/.22,104,'#B6F09A'); flash(c,v,.15)
def s13(c,t,d):
    p0,p1=pause(12); th=at(12,'et')-.08; tp=at(12,'Presque')-.1; te=at(12,'Édouard')-.12
    if t<th:
        u=ease((t-.15)/.8); vv=lerp(2,1,u); cam(c,1.0+.07*t/th,540,900); decor(c,'labo'); pose_(c,540,800,lambda:feuille(c,760,560,t,4,lerp(.16,.055,u),visage=(abs(math.sin(t*lerp(20,5.5,u))),(1,2),6),anim=lerp(3,.6,u),lum=.5*u),lerp(6,2,u)*math.sin(t*lerp(22,4,u))); compteur(c,540,1230,165,vv,t)
        if u>.6: notes(c,t,540,590,6,480,230,1.1,.35,C4)
        gars(c,170,1410,.78,t,look=(.6,-.4),mouth='smallo' if u<1 else 'o',wide=1.15,R=(110,-250)); cherch(c,915,1410,.78,t,1,look=(-.6,-.4),mouth='smallo',wide=1.15,blink=False)
        titre(c,'ON RALENTIT...',360,(t-.1)/.22,112,'#8FE0FF'); return
    v=t-th; a=1.0 if t<te else 1-ease((t-te)/.35); cam(c,1.0+.10*ease(v/(d-th)),500,980); decor(c,'noir'); 
    if t>=te: c.save(); al=int(255*ease((t-te)/.35)); c.saveLayer(None,skia.Paint(Alphaf=al/255)); decor(c,'atelier_'); c.restore(); c.restore()
    c.drawCircle(320,1000,560,radial(320,1000,560,'#FFD98A',170)); phono(c,780,1400,.92,t,9); silh(c,320,1400,1.36,t,a,t<te or t>te+1)
    notes(c,t,330,760,6,250,300,.9,.4,C4)
    if t<tp: titre(c,'UN HOMME !',360,v/.22,150)
    elif t<te: titre(c,'MAIS QUI ?',360,(t-tp)/.22,130,'#FFFFFF')
    else: titre(c,'ÉDOUARD !',360,(t-te)/.22,160); flash(c,t-te,.3)
    if t<tp: flash(c,v,.2)
def s14(c,t,d):
    tn=at(13,'Nous')-.12; e=t>tn; decor(c,'noir')
    c.save(); u=ease((t-tn)/.3); X=lerp(1080,540,u); c.clipRect(skia.Rect.MakeLTRB(0,0,X,H))
    def pas(c):
        c.save(); c.translate(lerp(0,-210,u),0); decor(c,'atelier_'); edouard(c,480,1405,1.15,t,look=(.7,-.1),mouth='flat' if not e else 'smile',R=(lerp(180,70,u),lerp(-300,-120,u)),L=(lerp(-110,-70,u),-120),tilt=6*(1-u),brow=1,blink=False); pose_(c,lerp(805,480,u),lerp(980,1265,u),lambda:feuille(c,250,250,0,3,.1,anim=0),4,lerp(1,.68,u)); c.restore()
    sepia(c,pas); c.restore()
    if e:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(X,0,W,H)); c.translate(lerp(540,0,u),0); c.save(); c.translate(270,0); decor(c,'toits'); c.restore(); lune_(c,900,620,86); notes(c,t,810,1000,8,220,480,.8,.5,C4); gars(c,810,1405,1.12,t,mouth='grin',look=(0,-.2),L=(-150,-320),R=(150,-320),tilt=4*math.sin(t*6)); c.save(); c.translate(810,1405); c.rotate(4*math.sin(t*6)); c.translate(-810,-1405); casque(c,810,1405,1.12); c.restore(); c.restore(); c.drawLine(X,0,X,H,line('#FFFFFF',14))
        titre(c,'LUI : JAMAIS',400,1,64,'#FFFFFF',270,-2,460); titre(c,'NOUS : OUI !',400,(t-at(13,'si')+.1)/.25,64,'#FFE14D',812,2,460)
    else: titre(c,'IL N\'A RIEN ENTENDU',360,(t-.1)/.25,92,'#FFFFFF')
def s15(c,t,d):
    tq=at(14,'quoi')-.1; cam(c,1.0+.05*t/d,540,980); decor(c,'toits'); lune_(c,170,600,100); u=(t*.55)
    pose_(c,760,790,lambda:feuille(c,520,400,t,3,.08,lum=.5,u=u*3,anim=1),3+1.5*math.sin(t*3)); phono(c,730,1405,.82,t,u*3)
    gars(c,250,1405,1.14,t,look=(.6 if t<1 or t>2.6 else 0,0),mouth='smile' if t<tq else 'talk' if t<d-1.1 else 'grin',R=(140,-260+12*math.sin(t*7)),L=(-140,-280-12*math.sin(t*7)))
    for i in range(6): q=(t*.8+i/6)%1; note(c,lerp(425,530,q),lerp(1100,1070,q)-60*math.sin(math.pi*q),.7*(1-q*.4),C4[i%4],i%2,10*math.sin(t*5+i))
    titre(c,'ET TOI ?' if t<tq else 'TU CHANTES QUOI ?',360,(t-(.05 if t<tq else tq))/.25,150 if t<tq else 100)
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
