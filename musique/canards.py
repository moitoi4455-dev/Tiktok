"""« La danse des canards » : d'ou vient-elle, et quel geste n'est pas un canard ?
Usage : python3 canards.py <voix> <travail> image|video [scenes]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from commun import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="L'HISTOIRE D'UNE CHANSON"; TP=1.09
B=[(.03,"Dans 100|la 300|danse 400|des 700|canards, 800|un 1700|geste 1900|n'imite 2200|pas 2500|un 2700|canard_! 2800"),
(.03,"Le 100|bec, 200|les 870|ailes, 1100|la 1820|queue... 1920|Cherche 3070|bien, 3400|la 4090|réponse 4200|est 4550|à 4620|la 4700|fin. 4800"),
(.12,"Tout 150|commence 300|en 700|Suisse, 800|dans 1500|les 1600|années 1800|cinquante. 2000|Werner 3070|joue 3600|de 3800|l'accordéon 3900|pour 4400|les 4500|skieurs. 4600"),
(.03,"Il 100|invente 400|un 600|petit 700|air, 900|sans 1400|paroles, 1700|et 2430|même 2520|sans 2700|titre_! 2900"),
(.03,"Il 100|pense 300|à 550|la 610|démarche 700|des 1000|canards. 1100|Et 2060|dans 2200|la 2300|salle, 2400|tout 3210|le 3300|monde 3400|se 3600|dandine_! 3700"),
(.03,"Mais 100|comment 200|un 500|air 600|de 800|montagne 900|a 1400|fini 1500|dans 1800|tous 2000|nos 2200|mariages_? 2300"),
(.03,"Un 100|producteur 200|belge, 800|en 1470|vacances 1600|à 2000|Davos, 2100|l'entend... 2860|et 3900|en 4000|fait 4100|un 4300|disque, 4400|au 5180|synthétiseur. 5300"),
(.10,"Werner 200|écoute 500|le 800|résultat. 900|Catastrophe : 1700|il 2500|trouve 2600|ça 2900|nul_! 3100"),
(.09,"Trop 130|tard_! 400|On 1000|ajoute 1200|des 1500|paroles 1600|en 1900|français, 2000|et 2700|c'est 2800|la 3000|folie : 3100|trois 3650|millions 3900|et 4130|demi 4250|de 4500|disques 4700|vendus 5100|en 5500|France. 5600"),
(.03,"Un 100|seul 200|45 500|tours 1000|a 1200|fait 1300|mieux : 1500|Petit 1900|Papa 2200|Noël_! 2400"),
(.10,"En 200|Amérique, 300|une 1000|fête 1100|cherche 1400|un 1640|costume 1740|de 2100|canard. 2200|Introuvable_! 2900|On 3880|lui 4000|prête... 4100|un 4800|poulet. 4900"),
(.12,"C'est 200|sans 300|doute 500|pour 700|ça 800|que 1000|là-bas, 1100|on 1800|l'appelle 1900|la 2200|danse 2400|du 2750|poulet_! 2880"),
(.05,"Et 100|ce 200|fameux 400|geste_? 700|Quand 1465|tu 1700|plies 1800|les 2100|genoux... 2200|tu 2780|imites 3100|un 3500|skieur_! 3600"),
(.03,"Alors, 100|au 830|réveillon, 920|tu 1760|la 1880|danses... 2000|ou 2740|tu 2950|te 3050|caches 3130|sous 3400|la 3500|table_? 3600")]
PAUSE={12:[(1.39,.6),(2.71,.3)]}
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N=len(B); CD=[clipdur(i) for i in range(N)]
DEB=[.05]+[.15]*(N-1); QUE=[.28]*(N-1)+[1.6]
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N)]; ST=[sum(SD[:i]) for i in range(N+1)]
def cale(i):
    ld,s=B[i][:2]; ws=[z.rsplit(' ',1) for z in s.split('|')]; d=[DEB[i]+max(0,(float(b)/1000-ld)/TP)+sum(l for p,l in PAUSE.get(i,[]) if float(b)/1000>p) for a,b in ws]
    r=[[d[j],d[j+1] if j+1<len(ws) else DEB[i]+CD[i]+.25,ws[j][0].replace('_',' ')] for j in range(len(ws))]
    for q in r: q[1]=min(q[1],q[0]+1.1)
    return r
MO=[cale(i) for i in range(N)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]
BT=.46   # un temps de polka
G0=[0.]
def bt(t): return (t+G0[0])/BT
def sw(t): return math.sin(math.pi*bt(t))      # balancement gauche/droite
def hop(t): return abs(math.sin(math.pi*bt(t)))
def rayons(c,x,y,t,h='#FFFFFF',a=46,n=14,r=1700):
    for i in range(n): q=i*2*math.pi/n+t*.35; poly(c,[(x,y),(x+r*math.cos(q),y+r*math.sin(q)),(x+r*math.cos(q+math.pi/n),y+r*math.sin(q+math.pi/n))],fill(h,a),0)
T_=titre
# ------------------------------------------------------------------ personnages inventes
def D(c,x,y,s,t,h='#FFD84A',h2='#EFAE2A',ail=None,pli=0,bec=.15,look=(0,0),wide=1.0,brow=0,tilt=0,ski=False,noeud='#FF5C7A',poulet=False,dos=False,ombre=True,ferme=False,bonnet=None,larmes=False,lun=False,marche=0,sx=1):
    """un canard rond (pieds en x,y), ail = ouverture des deux ailes en degres"""
    a0=ail if isinstance(ail,tuple) else((ail,ail) if ail is not None else(14+6*math.sin(t*4),)*2)
    c.save(); c.translate(x,y); c.scale(s*sx,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-120,-16,120,24),fill('#20131C',60))
    if ski:
        for d in(-1,1): poly(c,[(d*52-15,-70),(d*52+15,-70),(d*84+24,70),(d*92+4,104),(d*84-24,70)],'#E6483D',7); c.drawLine(d*54,-50,d*82,64,line('#FFFFFF',7))
    dy=62*pli; OR='#FF9838'
    for d in(-1,1):
        up=max(0,math.sin(t*marche)*d)*26 if marche else 0; p=skia.Path(); p.moveTo(d*44,-96+dy); p.quadTo(d*(46+64*pli),-54+dy*.5,d*50,-16-up); c.drawPath(p,line(OUT,30)); c.drawPath(p,line(OR,18))
        svg(c,f'M {d*50-34} {2-up} Q {d*50-26} {-26-up} {d*50} {-28-up} Q {d*50+26} {-26-up} {d*50+34} {2-up} Q {d*50+18} {-8-up} {d*50+12} {6-up} Q {d*50} {-6-up} {d*50-12} {6-up} Q {d*50-18} {-8-up} {d*50-34} {2-up} Z',OR,5)
    c.translate(0,dy); c.rotate(tilt)
    if not dos: svg(c,'M 74 -150 Q 130 -160 156 -214 Q 168 -160 150 -130 Q 176 -140 182 -150 Q 168 -92 96 -92 Z',h2,6)
    ov(c,0,-154,110,94,h,7)
    if dos:
        c.save(); c.translate(0,-132); c.rotate(26*math.sin(t*15)); c.scale(1.15,1.15); svg(c,'M -56 20 Q -70 -40 -40 -84 Q -30 -56 -20 -56 Q -14 -90 0 -112 Q 14 -90 20 -56 Q 30 -56 40 -84 Q 70 -40 56 20 Q 0 50 -56 20 Z','#FFF6D2',7); c.restore()
    else: ov(c,0,-136,70,62,'#FFF6D2' if not poulet else '#FFFFFF',0)
    for d,a in((-1,a0[0]),(1,a0[1])):
        c.save(); c.translate(d*92,-196); c.rotate(-d*a); c.scale(d,1); svg(c,'M -26 -6 Q 0 -34 28 -4 Q 56 60 26 128 Q 14 118 8 108 Q 0 122 -8 126 Q -14 112 -16 100 Q -26 108 -32 108 Q -40 40 -26 -6 Z',h2,6); c.restore()
    if noeud and not dos: svg(c,'M 0 -232 L -46 -256 L -46 -206 Z',noeud,5); svg(c,'M 0 -232 L 46 -256 L 46 -206 Z',noeud,5); ov(c,0,-232,12,12,noeud,5)
    if poulet: svg(c,'M -58 -426 Q -76 -500 -34 -486 Q -22 -532 6 -494 Q 40 -520 42 -474 Q 78 -470 56 -420 Z','#E6322E',6)
    elif not bonnet: svg(c,'M -24 -430 Q -44 -476 -18 -486 Q -12 -466 -4 -462 Q -4 -496 18 -500 Q 16 -474 22 -462 Q 36 -474 48 -470 Q 40 -440 24 -430 Z',h,6)
    ov(c,0,-338,128,112,h,7)
    if not dos:
        c.save(); c.translate(look[0]*16,look[1]*9)
        for d in(-1,1):
            c.drawOval(skia.Rect.MakeLTRB(d*92-22,-316,d*92+22,-290),fill('#FF7F8A',170)); ex,ey=d*50,-362; r=44*wide
            if ferme: svg(c,f'M {ex-28} {ey+6} Q {ex} {ey-22} {ex+28} {ey+6}',None,8); continue
            ov(c,ex,ey,r*.93,r,'#FFFFFF',5); px,py=ex+look[0]*13,ey+look[1]*13; ov(c,px,py,25,27,'#2B1A1F',0); ov(c,px-8,py-10,9,9,'#FFFFFF',0); ov(c,px+8,py+8,5,5,'#FFFFFF',0)
            if brow: c.drawLine(ex-d*24,ey-58+(10 if brow<0 else -8),ex+d*26,ey-58+(-8 if brow<0 else 8),line(OUT,9))
            if larmes: q=(t*.9+d*.2)%1; svg(c,f'M {d*72} {-326+q*70} Q {d*72+13} {-304+q*70} {d*72} {-298+q*70} Q {d*72-13} {-304+q*70} {d*72} {-326+q*70} Z','#8FD3F4',4)
        if lun: rr(c,-112,-402,224,84,40,fill('#2B3A66',235),8); c.drawLine(-70,-384,-30,-384,line('#FFFFFF',9,200)); c.drawLine(40,-384,60,-384,line('#FFFFFF',9,200))
        k=1 if not poulet else .62; O='#FF9838' if not poulet else '#FFC23A'; g_=64*bec
        if bec>.05: svg(c,f'M {-50*k} -304 Q 0 {-250+g_*1.25} {50*k} -304 Z',O,6); svg(c,f'M {-38*k} -304 Q 0 {-272+g_} {38*k} -304 Z','#8E2F3C',0)
        svg(c,f'M {-72*k} -304 Q {-40*k} -326 0 -330 Q {40*k} -326 {72*k} -304 Q {40*k} -274 0 -274 Q {-40*k} -274 {-72*k} -304 Z' if not poulet else 'M -40 -312 Q 0 -340 40 -312 L 0 -262 Z',O,6)
        if not poulet: ov(c,-14,-314,4,5,OUT,0); ov(c,14,-314,4,5,OUT,0)
        else: ov(c,0,-246,16,24,'#E6322E',5)
        c.restore()
    if bonnet: c.save(); c.translate(0,-58); c.scale(.90,.90); chapeau(c,'bonnet',*bonnet); c.restore()
    c.restore()
def Dg(c,x,y,s,t,k,**kw):
    """un des quatre gestes : 0 bec, 1 ailes, 2 queue, 3 genoux"""
    if k==0: D(c,x,y,s,t,bec=.1+1.7*max(0,math.sin(t*16+1.2)),ail=30,**kw)
    if k==1: D(c,x,y-10*hop(t)*s,s,t,ail=70+42*math.sin(t*17),bec=.4,**kw)
    if k==2: D(c,x,y,s,t,dos=True,tilt=10*math.sin(t*7.5),ail=40,**kw)
    if k==3: D(c,x,y,s,t,pli=.5-.5*math.cos(t*2*math.pi/(2*BT)*1.0),ail=(46,46),bec=.35,**kw)
def acc(c,x,y,s,t,v=1):
    """accordeon devant le musicien (pieds en x,y)"""
    w=88+30*math.sin(math.pi*bt(t))*v; c.save(); c.translate(x,y); c.scale(s,s); c.translate(0,-128)
    n=9
    for i in range(n): a=-w+i*2*w/n; poly(c,[(a,-52+(i%2)*8),(a+2*w/n,-52+((i+1)%2)*8),(a+2*w/n,54-((i+1)%2)*8),(a,54-(i%2)*8)],['#E6483D','#FFF3C9'][i%2],4)
    for d in(-1,1):
        X=d*(w+24); rr(c,X-28,-62,56,126,10,'#7E1F2A',6)
        if d>0: [rr(c,X-20,-50+j*15,40,12,2,'#FFFFFF',3) for j in range(7)]
        else: [ov(c,X-9+18*(j%2),-42+(j//2)*22,6,6,'#FFD35C',3) for j in range(8)]
        ov(c,X+d*24,10,22,21,SKIN,5)
    c.restore(); return w
def werner(c,x,y,s,t,jeu=True,**k):
    w=88+30*math.sin(math.pi*bt(t)); kw=dict(top='#FFFFFF',bas='#6A5648',hair='court',hc='#D9A441',hat='mou',hatc=('#4F8A5B','#C8433F'),gilet='#C8433F',mouth='grin',blink=False)
    if jeu: kw.update(L=(-w-44,-118),R=(w+44,-118),tilt=4*sw(t))
    g(c,x,y,s,t,**{**kw,**k})
    if jeu: c.save(); c.translate(x,y); c.rotate(4*sw(t)); acc(c,0,0,s,t); c.restore()
SK=(dict(top='#4C8FC9',hat='bonnet',hatc=('#4C8FC9','#FFFFFF'),echarpe='#FFD35C',bas='#33466F'),dict(top='#FF7F9C',hat='bonnet',hatc=('#FF7F9C','#FFFFFF'),echarpe='#8FE0FF',bas='#5A3A5E',hair='long',hc='#7A4B2E',cils=True),dict(top='#8FCB7A',hat='bonnet',hatc=('#5E9B4C','#FFE14D'),echarpe='#E6483D',bas='#4A4E5C'),dict(top='#C9A0DC',hat='bonnet',hatc=('#8A62B8','#FFFFFF'),echarpe='#FFFFFF',bas='#33466F',hair='couettes',hc='#C98A3F',cils=True))
def pose_d(t,k,ph=0):
    """bras et balancement d'un danseur humain selon le geste"""
    s=math.sin(t*15+ph)
    if k==0: return dict(L=(-104+8*s,-262),R=(104-8*s,-262),mouth='o' if s>0 else 'smallo')
    if k==1: return dict(L=(-150,-170-46*s),R=(150,-170-46*s),mouth='grin')
    if k==2: return dict(L=(-120,-120),R=(120,-120),tilt=11*math.sin(math.pi*bt(t)*2+ph),mouth='grin')
    return dict(L=(-130,-130),R=(130,-130),mouth='grin')
def danseur(c,x,y,s,t,k,ph=0,qui=None,**kw):
    p=pose_d(t,k,ph); q=(.5-.5*math.cos(math.pi*bt(t)))*.2 if k==3 else 0; c.save(); c.translate(x,y); c.scale(1+q*.3,1-q)
    if qui=='gars': gars(c,0,0,s,t,**{**p,**kw})
    else: g(c,0,0,s,t,**{**dict(blink=False),**kw,**p})
    c.restore()
def vinyle(c,x,y,r,t,h='#E6483D',v=1):
    ov(c,x,y,r,r,'#2B2A38',max(5,r*.04)); [c.drawCircle(x,y,r*k,line('#5A6078',max(1.5,r*.012))) for k in(.9,.8,.7,.6,.5)]; a=t*200*v
    [c.drawArc(skia.Rect.MakeLTRB(x-r*.84,y-r*.84,x+r*.84,y+r*.84),a+z,28,False,line('#FFFFFF',r*.12,70)) for z in(0,180)]; ov(c,x,y,r*.38,r*.38,h,max(3,r*.03)); c.save(); c.translate(x,y); c.rotate(a); note(c,-r*.05,r*.10,r/330,'#FFFFFF',0,0,4); c.restore(); ov(c,x,y,r*.05,r*.05,'#FFFFFF',2)
# ------------------------------------------------------------------ decors
def pics(c,y,h1='#8FA9CF',h2='#6F8BB8'):
    for pts,hh in(([(-160,y),(150,y-520),(470,y)],h2),([(620,y),(930,y-560),(1260,y)],h2),([(180,y),(540,y-690),(900,y)],h1)):
        poly(c,pts,hh,7); (a,b),(m,n_),(e,f)=pts; q=.34
        L=(lerp(m,a,q),lerp(n_,b,q)); R=(lerp(m,e,q),lerp(n_,f,q)); w=R[0]-L[0]; poly(c,[(m,n_),R,(R[0]-w*.18,R[1]-34),(R[0]-w*.32,R[1]+34),(R[0]-w*.5,R[1]-20),(R[0]-w*.68,R[1]+40),(R[0]-w*.84,R[1]-26),L],'#FFFFFF',6)
def sapin(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-14,-40,28,50,4,'#7A4F38',5)
    for q in range(3): poly(c,[(-96+q*20,-30-q*74),(96-q*20,-30-q*74),(0,-170-q*74)],['#2F6A5A','#3A7D69','#469078'][q],5); poly(c,[(-46+q*10,-104-q*74),(46-q*10,-104-q*74),(0,-170-q*74)],'#FFFFFF',0)
    c.restore()
def chalet(c,x,y,s,nuit=False):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-190,-210,380,210,4,'#A8663D',7); [c.drawLine(-190,-210+q*42,190,-210+q*42,line('#7A4A2B',4)) for q in range(1,5)]; poly(c,[(-250,-200),(0,-380),(250,-200),(226,-176),(0,-336),(-226,-176)],'#FFFFFF',7); poly(c,[(-190,-210),(0,-338),(190,-210)],'#8E5232',6)
    rr(c,-34,-120,68,120,8,'#5A3A2E',6); [rr(c,q-32,-150,64,62,6,'#FFE28A',6) for q in(-116,116)]; [c.drawLine(q,-150,q,-88,line(OUT,5)) for q in(-116,116)]; svg(c,'M 0 -250 C -30 -276 -14 -296 0 -280 C 14 -296 30 -276 0 -250 Z','#FFE28A',5); c.restore()
def neigesol(c,y0=1120):
    c.drawRect(skia.Rect.MakeLTRB(0,y0,W,H),grad(y0,H,['#FFFFFF','#BFD3EE'])); c.drawLine(0,y0,W,y0,line(OUT,6)); [ov(c,x,y,r,r*.2,'#DCE8F8',0) for x,y,r in((200,1290,170),(840,1360,210),(420,1650,260),(960,1760,200),(90,1560,120))]
def alpes(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1100,['#5FB4EA','#DDF2FB'])); ov(c,880,330,84,84,'#FFF3A8',0); [ov(c,x,y,r,r*.5,fill('#FFFFFF',230),0) for x,y,r in((150,470,80),(240,450,90),(800,560,70))]
    pics(c,1000); svg(c,'M -20 1010 Q 260 880 560 980 Q 840 880 1100 990 L 1100 1200 L -20 1200 Z','#EAF3FC',6); [sapin(c,x,y,s) for x,y,s in((60,1090,.9),(330,1050,.6),(700,1060,.65),(1010,1100,1.0))]; neigesol(c)
def piste(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1100,['#5FB4EA','#DDF2FB'])); pics(c,980); c.drawRect(skia.Rect.MakeLTRB(0,940,W,H),grad(940,H,['#FFFFFF','#BFD3EE'])); c.drawLine(0,940,W,940,line(OUT,6)); [sapin(c,x,y,s) for x,y,s in((70,1000,.8),(1000,1000,.8),(30,1230,1.2),(1060,1240,1.2))]
def auberge(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#8A5232','#C98A52'])); [c.drawLine(0,y,W,y,line('#6E3F2C',5,150)) for y in range(60,1200,96)]
    rr(c,-20,205,1120,56,6,'#5A3A2E',6); [rr(c,x,-20,56,236,6,'#5A3A2E',6) for x in(100,512,924)]
    for x in(70,740): 
        rr(c,x,420,270,300,14,'#FFF6E6',7); c.save(); c.clipRect(skia.Rect.MakeXYWH(x+20,440,230,260)); c.drawRect(skia.Rect.MakeXYWH(x,420,270,300),grad(440,700,['#1B2354','#6A6FB0'])); poly(c,[(x+10,720),(x+120,520),(x+250,720)],'#9FB4DC',5); poly(c,[(x+120,520),(x+156,586),(x+120,572),(x+86,584)],'#FFFFFF',0); random.seed(x); [c.drawCircle(random.uniform(x+24,x+246),random.uniform(446,560),3,fill('#FFFFFF')) for _ in range(16)]; c.restore(); c.drawLine(x+135,440,x+135,700,line('#FFF6E6',12)); [svg(c,f'M {x-6+q*282} 410 L {x-6+q*282+(70 if q==0 else -70)} 410 Q {x-6+q*282+(56 if q==0 else -56)} 560 {x-6+q*282} 640 Z','#D9473F',6) for q in(0,1)]
    for d in(-1,1): c.save(); c.translate(540,560); c.rotate(d*24); rr(c,-15,-170,30,330,14,'#4C8FC9',6); c.restore()
    rr(c,-20,960,1120,250,0,'#7A4A2E',7); [rr(c,q,986,150,196,8,'#8E5A38',5) for q in range(14,1080,178)]; planches(c,1205,'#B5703F','#6E3F2C'); c.drawCircle(540,760,700,radial(540,760,700,'#FFD98A',90))
def etang(c):
    alpes(c); ov(c,540,1330,620,190,'#FFFFFF',7); ov(c,540,1330,580,164,grad(1160,1500,['#BFE6F7','#7FC0E4']),6); [svg(c,f'M {x} {y} Q {x+40} {y-12} {x+80} {y}',None,6,'#FFFFFF') for x,y in((180,1290),(420,1400),(700,1260),(800,1390),(300,1230))]
def salle(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1150,['#FFE3EC','#F9C9D6'])); [c.drawLine(x,0,x,1100,line('#FFFFFF',16,90)) for x in range(20,W,100)]
    for i in range(6): x=i*216; svg(c,f'M {x-20} 200 Q {x+98} 330 {x+216} 200',None,34,OUT); svg(c,f'M {x-20} 200 Q {x+98} 330 {x+216} 200',None,24,'#FFFFFF'); ov(c,x,210,36,36,'#FF9DB5',5)
    for x,h in((90,'#FF9DB5'),(170,'#FFFFFF'),(920,'#FFFFFF'),(1000,'#FF9DB5')): c.drawLine(x,620,540+(x-540)*.96,1000,line(OUT,4)); ov(c,x,560,54,66,h,6); ov(c,x-18,538,10,16,'#FFFFFF',0)
    rr(c,-20,1060,1120,60,0,'#FFFFFF',6); planches(c,1115,'#D8A878','#A06F4C')
def studio(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#3A2A66','#7A3F86'])); 
    for i in range(9):
        for j in range(7): rr(c,i*124-20,250+j*124,112,112,18,'#4A3680' if (i+j)%2 else '#53408E',4)
    for x in(80,820): rr(c,x,430,180,320,14,'#2B2A38',7); ov(c,x+90,540,58,58,'#5A6078',6); ov(c,x+90,540,24,24,'#2B2A38',4); ov(c,x+90,670,40,40,'#5A6078',6)
    planches(c,1205,'#6A4A8A','#3A2A5C'); c.drawCircle(540,760,640,radial(540,760,640,'#FF9DE0',90))
def fete_us(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1100,['#4FA8E0','#FFF0CF'])); [ov(c,x,y,r,r*.55,fill('#FFFFFF',230),0) for x,y,r in((130,560,70),(220,540,90),(860,600,90))]
    for d in(0,1):
        svg(c,f'M {d*540} 300 Q {d*540+270} 440 {d*540+540} 300',None,6); [poly(c,[(d*540+540*u-24,300+4*70*u*(1-u)),(d*540+540*u+24,300+4*70*u*(1-u)),(d*540+540*u,354+4*70*u*(1-u))],['#E6483D','#FFFFFF','#4C8FC9'][i%3],4) for i in range(9) for u in(i/8,)]
    for x,k in((170,'#E6483D'),(910,'#4C8FC9')):
        poly(c,[(x-220,1100),(x+220,1100),(x+200,820),(x-200,820)],'#FFFFFF',7); [poly(c,[(x-220+q*88,1100),(x-176+q*88,1100),(x-160+q*80,820),(x-200+q*80,820)],k,0) for q in range(5)]; poly(c,[(x-240,830),(x+240,830),(x,610)],k,7); c.drawLine(x,610,x,540,line(OUT,8)); poly(c,[(x,540),(x+70,558),(x,580)],'#FFE14D',5)
    c.drawRect(skia.Rect.MakeLTRB(0,1090,W,H),grad(1090,H,['#A9D27F','#6FA652'])); c.drawLine(0,1090,W,1090,line(OUT,6)); random.seed(6)
    for i in range(40): x=random.uniform(0,W); y=random.uniform(1130,1880); c.drawLine(x,y,x+8,y-22,line('#5E9B4C',6))
def reveillon(c):
    moteur.DEC['salon_fen'](c); random.seed(2)
    for i in range(16): x=random.uniform(30,1050); y=random.uniform(250,470); c.drawLine(x,190,x,y,line('#FFFFFF',3,160)); poly(c,[(x,y-22),(x+7,y-7),(x+22,y),(x+7,y+7),(x,y+22),(x-7,y+7),(x-22,y),(x-7,y-7)],['#FFD35C','#FFFFFF','#FF9DB5'][i%3],4)
moteur.DEC.update(alpes=alpes,piste=piste,auberge=auberge,etang=etang,salle=salle,studio=studio,fete_us=fete_us,reveillon=reveillon)
def neige(c,t,n=50):
    for i in range(n): x=(i*173+30*math.sin(t+i))%W; y=(i*211+t*(130+i%5*30))%1900; c.drawCircle(x,y,5+i%4*2,fill('#FFFFFF',230))
def fondc(c,a,b): c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,[a,b]))
# ------------------------------------------------------------------ scenes
CP=('#4FB4F0','#FF7F9C','#8FCB7A','#A77BE8')
def s1(c,t,d):
    fondc(c,'#FFE08A','#FF9F5A'); rayons(c,540,900,t,'#FFFFFF',70); ti=at(0,'un')-.1; tn=at(0,"n'imite")-.1
    for k in range(4):
        x=56+(k%2)*492; y=470+(k//2)*476; sh=6*math.sin(t*40+k) if t>tn else 0; c.save(); c.translate(x+sh,y); rr(c,0,0,476,460,40,'#FFFFFF',9); rr(c,16,16,444,428,28,CP[k],6); c.clipRect(skia.Rect.MakeXYWH(16,16,444,428)); c.drawCircle(238,240,230,radial(238,240,230,'#FFFFFF',130)); Dg(c,238,420,.80,t+.3+k*.1,k,wide=1.05); c.restore()
    if t>ti:
        k=int((t-ti)/.17)%4 if t<at(0,'canard',1) else -1
        if k>=0: rr(c,56+(k%2)*492,470+(k//2)*476,476,460,40,None or fill('#FFFFFF',0),0); c.drawRoundRect(skia.Rect.MakeXYWH(56+(k%2)*492,470+(k//2)*476,476,460),40,40,line('#E6322E',26))
    q=pop((t-tn)/.25) if t>tn else .72+.05*math.sin(t*9); c.save(); c.translate(540,936); c.scale(q,q); c.rotate(6*math.sin(t*8)); ov(c,0,0,118,118,'#E6322E',12); ov(c,0,0,102,102,'#FFFFFF',0); text(c,'?',0,66,190,'#E6322E',10,'#3B2A2E'); c.restore()
def t1(c,t): T_(c,"UN DE CES GESTES\nN'EST PAS UN CANARD !",292,1,76,rot=-1.5,mx=1010)
def s2(c,t,d):
    ta=at(1,'les')-.08; tq=at(1,'la')-.08; tc=at(1,'cherche')-.12; tr=at(1,'la',1)-.08
    if t<tc:
        k=0 if t<ta else(1 if t<tq else 2); v=t-(0,ta,tq)[k]; fondc(c,('#8FD8FF','#FFB3C6','#C6F0A8')[k],CP[k]); rayons(c,540,900,t,'#FFFFFF',80); Dg(c,540,1395,2.05-.15*pop(v/.2)+.02*v,t,k,wide=1.05); T_(c,('LE BEC','LES AILES','LA QUEUE')[k],360,v/.16+.2,150); return flash(c,v,.1)
    v=t-tc
    if t<tr: decor(c,'noir'); cam(c,1.0+.06*v,540,900); rayons(c,540,860,t,'#FFE14D',50); X=560+60*math.sin(v*4); gars(c,540,1400,1.75,t,look=(.2*math.sin(v*4),0),mouth='smallo',wide=1.25,brow=1,L=(-130,-120),R=(150,-250)); loupe(c,X+90,850,150,-30); T_(c,'CHERCHE BIEN !',360,v/.18,116); return
    v=t-tr; decor(c,'noir'); rayons(c,540,860,t,'#FF9DB5',60); cam(c,1.0+.05*v,540,900); pose_(c,540,860,lambda:(rr(c,-270,-180,540,360,26,'#FFF3C9',10),poly(c,[(-268,-164),(0,40),(268,-164)],'#FFE08A',9),ov(c,0,30,64,64,'#E6322E',8),text(c,'?',0,62,86,'#FFFFFF')),4*math.sin(t*8),pop(v/.25)); D(c,230,1400,.8,t,look=(.6,-.6),bec=.6,wide=1.15); D(c,850,1400,.8,t,look=(-.6,-.6),bec=.3,wide=1.15,h='#FFFFFF',h2='#D7DCE4'); T_(c,'RÉPONSE À LA FIN',360,v/.18,104,'#FFFFFF')
def s3(c,t,d):
    tw=at(2,'werner')-.12; td=at(2,'dans')-.1; ts=at(2,'pour')-.1
    if t<tw:
        cam(c,1.14-.12*ease(t/2),540,850); decor(c,'alpes'); chalet(c,560,1130,.95); u=(t*.42)%1.3; X=lerp(-150,1250,u); D(c,X,1330+60*u,.72,t,ski=True,pli=.55,ail=62,bonnet=('#E6483D','#FFFFFF'),tilt=8,look=(.5,.2),bec=.4); neige(c,t); T_(c,'EN SUISSE',350,(t-at(2,'suisse')+.35)/.2,130,'#FFFFFF')
        if t>td: T_(c,'ANNÉES 50',500,(t-td)/.2,120)
        return
    v=t-tw; cam(c,1.0+.05*v,540,950); decor(c,'auberge'); rayons(c,540,800,t,'#FFE9A8',36); notes(c,t,540,900,9,480,420,.95,.7); werner(c,540,1230,1.35,t)
    if t>ts-.5: [danseur(c,x,1420,.72*pop((t-ts+.5-i*.08)/.25)+.01,t,2,i,look=((540-x)/500,-.5),**SK[i]) for i,x in enumerate((105,325,765,985))]
    T_(c,'WERNER, ACCORDÉONISTE',340,v/.2,78); flash(c,v,.13)
def s4(c,t,d):
    tp=at(3,'sans')-.1; tt=at(3,'et')-.05; cam(c,1.0+.05*t/d,540,950); decor(c,'auberge')
    if t<tp:
        werner(c,540,1400,1.7,t,look=(0,-.5)); k=pop((t-at(3,'petit')+.1)/.25)
        if k: note(c,850,700+14*math.sin(t*6),2.3*k,'#FFE14D',1,8*math.sin(t*5)); note(c,240,740-14*math.sin(t*6),2.0*k,'#FF9DB5',0,-8*math.sin(t*5))
        T_(c,'UN PETIT AIR',350,(t-at(3,'un'))/.2,120); return
    v=t-tp; werner(c,185,1400,.85,t,look=(.7,-.4),mouth='smile'); pose_(c,665,800,lambda:(rr(c,-330,-370,660,760,18,'#FFFDF8',10),text(c,'TITRE :',-290,-270,56,'#5A6078',align=1),(text(c,'???',130,-256,110,'#E6322E') if t>tt else None),c.drawLine(-290,-225,290,-225,line('#C9C4BC',5)),[[c.drawLine(-290,-150+j*150+q*20,290,-150+j*150+q*20,line('#8E8B99',4)) for q in range(5)] for j in range(3)],[note(c,-240+i*96,-90+j*150-(i*37+j*20)%50,.62,OUT,i%2,0,3) for j in range(3) for i in range(6)],text(c,'PAROLES : 0',-70,340,66,'#E6322E')),2+1.5*math.sin(t*4),.9*pop(v/.25)); D(c,920,1410,.66,t,look=(-.6,-.5),bec=.5,wide=1.15)
    T_(c,'SANS TITRE !' if t>tt else 'SANS PAROLES',340,(t-(tt if t>tt else tp))/.2,124,'#FFE14D' if t>tt else '#FFFFFF')
def s5(c,t,d):
    te=at(4,'et')-.1; tt=at(4,'tout')-.1
    if t<te:
        cam(c,1.0+.05*t,540,950); decor(c,'etang')
        for i in range(5): X=1180-i*230-t*150; D(c,X,1395+(i%2)*40,.84 if i==0 else .64,t,h=['#FFD84A','#FFFFFF'][i%2],h2=['#EFAE2A','#D7DCE4'][i%2],marche=11,tilt=11*math.sin(t*11+i*.7),look=(-.7,.1),bec=.3,ail=30)
        werner(c,200,1120,.72,t,jeu=False,look=(.7,.5),mouth='o',L=(-60,-150),R=(66,-206)); u=pop((t-at(4,'pense'))/.25)
        if u: [ov(c,x,y,r*u,r*u,'#FFFFFF',5) for x,y,r in((300,820,16),(344,776,24))]; pose_(c,560,640,lambda:([ov(c,x,y,rx,ry,'#FFFFFF',14) for x,y,rx,ry in((-120,10,130,100),(110,10,150,110),(0,-50,150,110))],[ov(c,x,y,rx-3,ry-3,'#FFFFFF',0) for x,y,rx,ry in((-120,10,130,100),(110,10,150,110),(0,-50,150,110))],note(c,-140,46,1.2,'#FFD84A',1),text(c,'+',0,36,90,OUT),D(c,120,72,.33,t,tilt=10*math.sin(t*9),ombre=False)),0,u)
        neige(c,t,30); T_(c,'LA DÉMARCHE DU CANARD',350,(t-at(4,'démarche')+.1)/.2,78,'#FFFFFF'); return
    v=t-te; cam(c,1.0+.05*v+.012*hop(t),540,960); decor(c,'auberge'); rayons(c,540,800,t,'#FFE9A8',46); notes(c,t,540,860,8,480,380,.9,.7); werner(c,540,1090,.86,t); k=2 if t>tt else 1
    [danseur(c,x,y,s,t,k,i*.0,look=(0,-.1),**SK[i]) for i,(x,y,s) in enumerate(((170,1230,.86),(910,1230,.86),(330,1400,1.05),(750,1400,1.05)))]; T_(c,'TOUT LE MONDE' if t<at(4,'se')-.05 else 'SE DANDINE !',340,(t-(te if t<at(4,'se')-.05 else at(4,'se')-.05))/.2,118); flash(c,v,.13)
def maries(c,x,y,s,t,k=2):
    danseur(c,x-125*s,y,s,t,k,0,top='#2F3A5C',bas='#2B2A38',cravate='#FFFFFF',gilet='#2F3A5C',hc='#3A2A2C',pieds='#2B2A38'); danseur(c,x+125*s,y,s,t,k,0,top='#FFFFFF',jupe='#FFFFFF',hair='chignon',hc='#B5593A',cils=True)
    c.save(); c.translate(x+125*s,y); c.scale(s,s); c.rotate(pose_d(t,k).get('tilt',0)); svg(c,'M -56 -150 Q 0 -134 56 -150 Q 100 -70 140 -10 Q 70 12 0 0 Q -70 12 -140 -10 Q -100 -70 -56 -150 Z','#FFFDF8',6); fleur(c,-100,-440,1.1,'#FF9DB5'); fleur(c,-60,-462,1.1,'#FFFFFF'); c.restore()
def s6(c,t,d):
    td=at(5,'dans')-.1
    if t<td: cam(c,1.0+.06*t,540,900); decor(c,'alpes'); neige(c,t); gars(c,430,1400,1.45,t,look=(.5,-.4),mouth='talk',wide=1.15,brow=1,L=(-150,-230),R=(150,-230)); note(c,820,830+18*math.sin(t*6),2.4,'#FFE14D',1,10*math.sin(t*4)); [text(c,'?',x,y+14*math.sin(t*5+x),s_,'#FFE14D',22) for x,y,s_ in((150,700,150),(920,1090,170))]; T_(c,'MAIS COMMENT...',350,(t-.05)/.2,108,'#FFFFFF'); return
    v=t-td; cam(c,1.0+.06*v+.012*hop(t),540,960); decor(c,'salle'); confetti(c,t,50); danseur(c,140,1200,.68,t,1,0,top='#8FCB7A',hair='boucles',hc='#5A3A2E'); danseur(c,940,1200,.68,t,1,0,top='#FFD35C',jupe='#E9A23B',hair='couettes',hc='#3A2A2C',cils=True); maries(c,540,1390,1.12,t); T_(c,'...À TOUS NOS MARIAGES ?',350,v/.2,76); flash(c,v,.13)
def prod(c,x,y,s,t,**k): g(c,x,y,s,t,**{**dict(top='#FFB23C',bas='#33466F',hair='raide',hc='#6B4226',barbe='moustache',bc='#6B4226',lun='#E6483D',echarpe='#4C8FC9',blink=False),**k})
def s7(c,t,d):
    tl=at(6,"l'entend")-.12; te=at(6,'et')-.08; ts=at(6,'au')-.1
    if t<tl: cam(c,1.0+.05*t,540,950); decor(c,'alpes'); chalet(c,860,1130,.75); [poly(c,[(400+d_*54-20,1270),(400+d_*54+20,1270),(400+d_*96+24,1420),(400+d_*102,1462),(400+d_*96-26,1420)],'#4C8FC9',7) for d_ in(-1,1)]; prod(c,400,1320,1.35,t,mouth='grin',look=(.3,0),L=(-150,-190),R=(150,-260+20*math.sin(t*9)),objL=lambda c:c.drawLine(0,-60,-30,200,line(OUT,9))); neige(c,t); T_(c,'UN PRODUCTEUR BELGE' if t<at(6,'en') else 'EN VACANCES À DAVOS',350,(t-(.1 if t<at(6,'en') else at(6,'en')))/.2,84,'#FFFFFF'); return
    if t<te:
        v=t-tl; cam(c,1.0+.08*v,540,900); decor(c,'auberge'); werner(c,850,1220,.72,t); [note(c,lerp(800,470,q),lerp(860,820,q)-60*math.sin(math.pi*q),1.1,'#FFE14D',i%2,14*math.sin(t*5+i)) for i in range(4) for q in((v*1.1+i*.25)%1,)]
        prod(c,330,1400,1.5,t,mouth='o',look=(.7,-.3),wide=1.3,brow=1,R=(170,-300),L=(-120,-110)); T_(c,"IL L'ENTEND !",350,v/.2,128); flash(c,v,.13); return
    v=t-te; cam(c,1.0+.05*v,540,960); decor(c,'studio')
    if t<ts: rayons(c,540,860,t,'#FFFFFF',50); vinyle(c,540,840,310*pop(v/.25)+1,t); D(c,200,1400,.8,t,look=(.6,-.6),bec=.6,ail=50+20*math.sin(t*14)); prod(c,880,1400,.85,t,mouth='grin',look=(-.6,-.5),L=(-130,-270),R=(120,-120)); T_(c,'UN DISQUE !',350,v/.2,140); return flash(c,v,.13)
    v=t-ts
    for i in range(5): q=(v*1.3+i/5)%1; onde(c,60,1020,880-q*260,40*(1-q),t+i,.05,['#8FE0FF','#FF9DE0','#FFE14D'][i%3],7,1,True)
    prod(c,540,1220,1.15,t,mouth='grin',look=(.4*math.sin(t*8),.6),L=(-110+20*math.sin(t*16),-96),R=(110+20*math.sin(t*13),-96))
    rr(c,150,1110,780,220,20,'#2B2A38',9); [rr(c,176+i*52,1210,52,104,4,'#FFFFFF' if (int(t*9)*3+i)%7 else '#FF9DE0',4) for i in range(14)]; [rr(c,212+i*52,1210,28,62,3,'#2B2A38',3) for i in range(13) if i%7 not in(2,6)]; [ov(c,200+i*46,1160,14,14,['#FF5C7A','#FFE14D','#8FE0FF'][(i+int(t*8))%3],4) for i in range(16)]
    T_(c,'AU SYNTHÉTISEUR',350,v/.2,110,'#8FE0FF'); flash(c,v,.13)
def s8(c,t,d):
    tc=at(7,'cata')-.12; ti=at(7,'il')-.05; cam(c,1.0+.05*t,540,930); decor(c,'auberge')
    c.save(); c.translate(860,1230); rr(c,-190,-40,380,60,8,'#7A4A2E',7); rr(c,-150,-130,300,92,12,'#4C8FC9',7); c.save(); c.translate(-20,-140); c.scale(1,.32); vinyle(c,0,0,120,t); c.restore(); c.drawLine(110,-170,30,-140,line(OUT,12)); svg(c,'M 90 -140 Q 60 -260 -60 -300 L 130 -400 Q 170 -260 120 -140 Z','#FFD35C',8); ov(c,34,-350,108,54,'#8A5A3A',8); c.restore()
    if t<tc: werner(c,370,1400,1.55,t,jeu=False,look=(.7,-.1),mouth='smile',wide=1.15,L=(-110,-100),R=(160,-290)); notes(c,t,850,860,5,160,280,.9,.8,('#8FE0FF','#FF9DE0')); T_(c,'LE RÉSULTAT ?',350,(t-.1)/.2,120,'#FFFFFF'); return
    v=t-tc
    for i in range(5): q=(v*1.4+i/5)%1; x=lerp(820,420,q); y=lerp(880,760,q)-80*math.sin(math.pi*q); poly(c,[(x-12,y-54),(x+34,y-54),(x+8,y-12),(x+36,y-12),(x-26,y+56),(x-6,y+4),(x-34,y+4)],['#8FE0FF','#FF9DE0','#FFE14D'][i%3],6)
    werner(c,370+8*math.sin(t*36),1400,1.55,t,jeu=False,look=(.2,.2),mouth='sad',wide=1.25,brow=-1,L=(-138,-300),R=(138,-300),sueur=True,rouge=.35)
    if t>ti: pose_(c,765,610,lambda:(rr(c,-215,-105,430,210,24,'#FFFFFF',10),c.drawRoundRect(skia.Rect.MakeXYWH(-195,-85,390,170),16,16,line('#E6322E',12)),text(c,'NUL !',0,44,118,'#E6322E')),-10,.92+1.2*max(0,1-(t-ti)/.15))
    T_(c,'CATASTROPHE',350,v/.18,126,'#FF7A6A'); flash(c,v,.13)
def pluie(c,t,n=26,r=80,v=900):
    for i in range(n): x=(i*197)%1080; y=(i*331+t*(v+i%5*90))%2300-200; vinyle(c,x,y,r*(.7+.15*(i%4)),t+i,['#E6483D','#FFD35C','#4C8FC9','#8FCB7A','#FF9DB5'][i%5])
def s9(c,t,d):
    to=at(8,'on')-.1; te=at(8,'et')-.1; tm=at(8,'trois')-.1
    if t<to: decor(c,'studio'); rayons(c,540,860,t,'#FF9A80',70); cam(c,1.0+.08*t,540,900); D(c,540,1400,1.75,t,look=(0,0),bec=.9,ail=95+25*math.sin(t*22),wide=1.2,lun=True); T_(c,'TROP TARD !',350,t/.16+.2,150); return
    if t<te:
        v=t-to; cam(c,1.0+.05*v,540,900); decor(c,'studio'); micro(c,200,1400,1.35); g(c,420,1400,1.35,t,top='#FFE14D',bas='#33466F',hair='boucles',hc='#5A3A2E',mouth='talk',look=(-.4,-.1),L=(-150,-250),R=(150,-190+30*math.sin(t*8)),blink=False)
        pose_(c,800,800,lambda:(rr(c,-190,-240,380,480,14,'#FFFDF8',9),text(c,'PAROLES',0,-165,60,'#4C8FC9'),[c.drawLine(-140,-100+i*56,-140+(280-(i%3)*60)*ease((v*6-i)),-100+i*56,line(OUT,11)) for i in range(6) if v*6>i],text(c,'FR',120,215,52,'#E6322E')),6+2*math.sin(t*5),pop(v/.25)); T_(c,'+ PAROLES FRANÇAISES',350,v/.2,80); flash(c,v,.13); return
    if t<tm: v=t-te; cam(c,1.02+.05*v+.015*hop(t),540,960); decor(c,'salle'); rayons(c,540,800,t,'#FFE14D',90); confetti(c,t,60); [D(c,x,y-30*hop(t),s,t,ail=80+34*math.sin(t*17+x),bec=.7,h=h_,h2=k_) for x,y,s,h_,k_ in((160,1180,.6,'#FFFFFF','#D7DCE4'),(920,1180,.6,'#FFFFFF','#D7DCE4'),(540,1130,.66,'#FFD84A','#EFAE2A'))]; danseur(c,280,1400,1.02,t,1,0,'gars'); danseur(c,790,1400,1.02,t,1,0,top='#FF9DB5',jupe='#E0608A',hair='couettes',hc='#7A4B2E',cils=True); T_(c,"C'EST LA FOLIE !",350,v/.2,124); return flash(c,v,.13)
    v=t-tm; fondc(c,'#FF7F9C','#FFB23C'); rayons(c,540,860,t,'#FFFFFF',80); pluie(c,t); n=int(3500000*ease(v/1.5)); s=f'{n:,}'.replace(',',' '); q=1+.03*hop(t)
    c.save(); c.translate(540,690); c.scale(q,q); rr(c,-480,-170,960,320,50,'#FFFFFF',12); text(c,s,0,30,158,'#E6322E',0,mx=890); text(c,'DISQUES EN FRANCE',0,115,64,OUT); c.restore(); [D(c,x,1410,.78,t,ail=100+26*math.sin(t*18+x),bec=.8,look=(0,-.6)) for x in(190,890)]; gars(c,540,1410,.92,t,look=(0,-.7),mouth='o',wide=1.25,brow=1,L=(-130,-290),R=(130,-290)); T_(c,'3,5 MILLIONS !',350,(t-at(8,'millions')+.1)/.2,130); flash(c,v,.15)
def s10(c,t,d):
    tp=at(9,'petit')-.1; cam(c,1.0+.05*t/d,540,950); decor(c,'scene_'); rayons(c,540,720,t,'#FFE9A8',60)
    for x,h,k,n in((300,300,'#8FC1E8','2'),(760,470,'#FFD35C','1')): rr(c,x-190,1400-h,380,h+40,10,k,9); text(c,n,x,1400-h/2+66,190,'#FFFFFF',22)
    D(c,300,1096,.72,t,look=(.8,-.4) ,bec=.5 if t<tp else .9,wide=1.15 if t<tp else 1.25,brow=1,ail=40); 
    if t<tp: rr(c,600,560,320,366,20,'#8A62B8',9); text(c,'?',760,816,230,'#FFFFFF',20); T_(c,'UN SEUL A FAIT MIEUX',350,(t-.05)/.2,82,'#FFFFFF'); return
    v=t-tp; q=pop(v/.25); c.save(); c.translate(760,770); c.scale(q,q); vinyle(c,0,0,156,t,'#C8433F'); svg(c,'M -120 -108 Q -90 -270 60 -280 Q 150 -270 176 -170 Q 120 -210 104 -190 Q 116 -150 120 -108 Z','#E6322E',8); rr(c,-142,-134,284,56,28,'#FFFFFF',8); ov(c,176,-160,34,34,'#FFFFFF',7); c.restore(); neige(c,t,40); T_(c,'PETIT PAPA NOËL !',350,v/.2,104); flash(c,v,.15)
def s11(c,t,d):
    ti=at(10,'introu')-.1; to=at(10,'on')-.1; tp=at(10,'un',2)-.1; tc=at(10,'cherche')-.1; ORG=dict(top='#4C8FC9',bas='#6A5648',hair='court',hc='#C98A3F',hat='mou',hatc=('#E9C46A','#8A5A3A'),blink=False)
    if t<tc: cam(c,1.0+.05*t,540,950); decor(c,'fete_us'); confetti(c,t,30); [danseur(c,x,1240,.7,t,2,i,**k) for i,(x,k) in enumerate(((150,dict(top='#8FCB7A',hair='raide',hc='#5A3A2E')),(930,dict(top='#FF9DB5',jupe='#E0608A',hair='couettes',hc='#C98A3F',cils=True))))]; g(c,540,1400,1.35,t,mouth='grin',L=(-150,-260),R=(150,-260),**ORG); T_(c,'EN AMÉRIQUE',350,(t-.1)/.2,130,'#FFFFFF'); return
    cam(c,1.0+.04*t/d,540,950); decor(c,'fete_us')
    if t<to:
        rr(c,470,560,540,790,16,'#8A5A3A',10); rr(c,500,590,480,730,8,'#4A2F3A',7); c.drawLine(510,660,970,660,line('#D7DCE4',14)); 
        for i,(x,k) in enumerate(((590,'#8FCB7A'),(890,'#C9A0DC'))): c.save(); c.translate(x,660); c.rotate(5*math.sin(t*5+i)); svg(c,'M 0 0 L 0 34 M 0 34 L -60 70 M 0 34 L 60 70',None,8); svg(c,'M -64 66 L 64 66 L 84 330 L -84 330 Z',k,7); c.restore()
        c.save(); c.translate(740,660); c.rotate(8*math.sin(t*5)); c.drawLine(0,0,0,40,line(OUT,8)); svg(c,'M 0 34 L -70 78 L 70 78 Z',None,8); rr(c,-74,100,148,110,14,'#FFF3C9',7); text(c,'CANARD',0,146,30,OUT); text(c,'0',0,200,50,'#E6322E'); c.restore()
        e=t>ti; g(c,260,1400,1.3,t,look=(.8 if not e else 0,-.2),mouth='sad' if e else 'smallo',brow=1,wide=1.2,L=(-150,-230) if e else(-100,-100),R=(150,-230) if e else(170,-260),larmes=e,**ORG)
        if e: croix(c,590,700,900,1180,(t-ti)/.15); croix(c,900,700,590,1180,(t-ti-.12)/.15)
        T_(c,'INTROUVABLE !' if e else 'COSTUME DE CANARD ?',350,(t-(ti if e else tc))/.2,124 if e else 84,'#FF7A6A' if e else '#FFFFFF'); return
    if t<tp: v=t-to; rayons(c,540,900,t,'#FFFFFF',60); q=1+.05*math.sin(t*22); c.save(); c.translate(540,1390); c.scale(q,q); rr(c,-240,-460,480,460,14,'#D6A46C',10); c.drawRect(skia.Rect.MakeXYWH(-40,-456,80,452),fill('#F1D39B')); text(c,'???',0,-190,150,OUT); c.restore(); g(c,170,1380,.8,t,look=(.8,-.2),mouth='o',wide=1.25,brow=1,**ORG); T_(c,'ON LUI PRÊTE...',350,v/.2,110,'#FFFFFF'); return flash(c,v,.13)
    v=t-tp; rayons(c,540,900,t,'#FFE14D',100); confetti(c,t,50); D(c,540,1400,1.75*pop(v/.25)+.01,t,h='#FFFFFF',h2='#E3E1EA',poulet=True,ail=90+26*math.sin(t*20),bec=.7,wide=1.2,noeud='#4C8FC9'); T_(c,'UN POULET !',350,v/.18,150); flash(c,v,.18)
def s12(c,t,d):
    tl=at(11,'on')-.1; cam(c,1.0+.05*t/d+.012*hop(t),540,960); decor(c,'fete_us'); rayons(c,540,900,t,'#FFFFFF',40); confetti(c,t,40)
    k=1 if t<tl else 2
    for x,y,s in((180,1200,.68),(540,1170,.68),(900,1200,.68),(330,1400,.92),(760,1400,.92)): D(c,x,y-26*hop(t),s,t,h='#FFFFFF' if y>1300 or x==540 else '#E9A05A',h2='#E3E1EA' if y>1300 or x==540 else '#B5703F',poulet=True,ail=80+34*math.sin(t*17+x) if k==1 else 40,tilt=10*sw(t) if k==2 else 0,bec=.6,noeud=['#4C8FC9','#E6483D'][int(x/300)%2])
    if t<tl: T_(c,'ALORS LÀ-BAS...',350,(t-.1)/.2,116,'#FFFFFF')
    else: T_(c,'« CHICKEN DANCE »',350,(t-tl)/.2,108); T_(c,'LA DANSE DU POULET',470,(t-at(11,'danse')+.1)/.2,72,'#FFFFFF')
def skieur(c,x,y,s,t,pli=1,rot=0):
    """skieur de face, genoux plies"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); [poly(c,[(d*58-15,-60),(d*58+15,-60),(d*92+24,80),(d*100+4,116),(d*92-24,80)],'#4C8FC9',7) for d in(-1,1)]
    oy=-78+40*pli
    for d in(-1,1): p=skia.Path(); p.moveTo(d*34,oy-84); p.lineTo(d*(46+62*pli),(oy-84)*.5-22); p.lineTo(d*56,-30); c.drawPath(p,line(OUT,58)); c.drawPath(p,line('#33466F',46)); ov(c,d*58,-16,34,24,'#FFD35C',6)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-400,-700,400,oy-59)); g(c,0,oy,1,t,ombre=False,mouth='grin',L=(-150,-150),R=(150,-150),objL=lambda c:c.drawLine(0,-10,-60,150,line(OUT,9)),objR=lambda c:c.drawLine(0,-10,60,150,line(OUT,9)),blink=False,**{**SK[0],'top':'#E6483D','hatc':('#E6483D','#FFFFFF')}); c.restore(); c.restore()
def s13(c,t,d):
    tq=at(12,'quand')-.12; tu=at(12,'tu',1)-.12
    if t<tq:
        cam(c,1.0+.09*t,540,900); decor(c,'noir'); rayons(c,540,860,t,'#FFE14D',60)
        if t<at(12,'geste')+.5: gars(c,540,1400,1.7,t,look=(0,0),mouth='talk',wide=1.1,L=(-150,-220),R=(150,-220))
        else: q=1+.05*math.sin(t*26); c.save(); c.translate(540,860); c.scale(q,q); rr(c,-270,-180,540,360,26,'#FFF3C9',10); poly(c,[(-268,-164),(0,40),(268,-164)],'#FFE08A',9); ov(c,0,30,64,64,'#E6322E',8); text(c,'?',0,62,86,'#FFFFFF'); c.restore()
        T_(c,'LE GESTE MYSTÈRE',350,(t-.05)/.2,100,'#FFFFFF'); return
    if t<tu:
        v=t-tq; cam(c,1.0+.06*v,540,950); decor(c,'reveillon'); q=.5-.5*math.cos(v*2*math.pi/.62); D(c,220,1390,.95,t,pli=q,ail=46,bec=.4,look=(.3,0)); D(c,860,1390,.95,t,pli=q,ail=46,bec=.4,look=(-.3,0),h='#FFFFFF',h2='#D7DCE4'); c.save(); c.translate(540,1400); c.scale(1+.06*q,1-.2*q); gars(c,0,0,1.25,t,mouth='grin',L=(-130,-130),R=(130,-130)); c.restore()
        for x in(200,880): Y=800+90*q; poly(c,[(x-16,Y-70),(x+16,Y-70),(x+16,Y),(x+40,Y),(x,Y+52),(x-40,Y),(x-16,Y)],'#E6322E',7)
        T_(c,'PLIE LES GENOUX...',350,v/.2,96); return flash(c,v,.15)
    v=t-tu; decor(c,'piste')
    for i in range(16): q=(v*1.6+i/16)%1; x=540+(i*137%900-450)*(.3+1.6*q); c.drawLine(x,960+q*900,x+(x-540)*.08,960+q*900+60*q+16,line('#9FBCE0',5+8*q,200))
    X=540+60*math.sin(v*5); D(c,190+30*math.sin(v*5+1),1290,.62,t,ski=True,pli=.9,ail=62,bonnet=('#4C8FC9','#FFFFFF'),bec=.6,tilt=5*math.cos(v*5)); D(c,900+30*math.sin(v*5+2),1290,.62,t,ski=True,pli=.9,ail=62,bonnet=('#8A62B8','#FFFFFF'),bec=.6,tilt=5*math.cos(v*5)); skieur(c,X,1330,1.32*pop(v/.25)+.01,t,.75+.25*math.sin(v*10),4*math.cos(v*5)); neige(c,t*2,50); T_(c,'TU FAIS DU SKI !',350,(t-at(12,'imites')+.1)/.2,124); flash(c,v,.25)
def s14(c,t,d):
    to=at(13,'ou')-.1; tf=d-1.5
    if t<to:
        cam(c,1.0+.05*t+.012*hop(t),540,960); decor(c,'reveillon'); [feu_art(c,x,y,r,((t+.2)*.8+ph)%1.25,h) for x,y,r,ph,h in((320,680,110,0,'#FFE14D'),(760,690,110,.5,'#FF9DB5'))]; confetti(c,t,40); k=1 if t<at(13,'tu')-.1 else 3
        danseur(c,540,1400,1.25,t,k,0,'gars'); danseur(c,190,1370,.95,t,k,0,top='#FF9DB5',jupe='#E0608A',hair='couettes',hc='#7A4B2E',cils=True); danseur(c,890,1370,.95,t,k,0,top='#8A62B8',bas='#33466F',hair='cotes',hc='#F4F1EC',barbe='moustache',lun='#4A4E5C'); T_(c,'AU RÉVEILLON...' if k==1 else 'TU LA DANSES ?',350,(t-(.1 if k==1 else at(13,'tu')-.1))/.2,116); return
    v=t-to; cam(c,1.0+.03*v,540,960); decor(c,'reveillon'); gars(c,540,1500-55*ease(v/.4),1.02,t,look=(.7*math.sin(v*3),0),mouth='smallo',wide=1.3,brow=1,L=(-110,-60),R=(110,-60),ombre=False)
    for x in(130,950): rr(c,x-20,960,40,470,8,'#8A5A3A',8)
    svg(c,'M 40 900 L 1040 900 L 1040 990 Q 990 1050 940 990 Q 890 1050 840 990 Q 790 1050 740 990 Q 690 1050 640 990 Q 590 1050 540 990 Q 490 1050 440 990 Q 390 1050 340 990 Q 290 1050 240 990 Q 190 1050 140 990 Q 90 1050 40 990 Z','#FFFFFF',8); rr(c,20,872,1040,46,16,'#E6483D',8)
    for x in(200,330): rr(c,x-26,760,52,112,18,'#5E9B4C',6); rr(c,x-12,700,24,70,6,'#FFD35C',5)
    ov(c,770,850,130,30,'#FFFFFF',6); [ov(c,770+q*46,822-abs(q)*-6,34,34,['#E9A05A','#FF9DB5','#FFD35C'][q+1],5) for q in(-1,0,1)]
    D(c,120,1420,.62,t,look=(.7,.2),bec=.7,ail=70+30*math.sin(t*16),noeud='#E6322E'); D(c,960,1420,.62,t,look=(-.7,.2),bec=.7,ail=70+30*math.sin(t*16+1),h='#FFFFFF',h2='#D7DCE4')
    if t<tf: T_(c,'OU TU TE CACHES ?',350,v/.2,110)
    else: T_(c,'DIS-LE EN COMMENTAIRE',350,(t-tf)/.2,78,'#FFFFFF')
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
        l=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
        with Pool(os.cpu_count()) as p: print(p.map(rendu,l,chunksize=1))
