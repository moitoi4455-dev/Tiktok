"""« Les Champs-Élysées » (Joe Dassin) : la chanson la plus parisienne est nee a Londres (Waterloo Road, 1968).
Usage : python3 champs.py <dossier voix> <travail> image|video [scenes]   (dossier voix : 01.wav.. + coupes.json + mots.json)
Reutilisable : la note N(chapeau='beret'|'melon'|'vert'|'bandeau'), le micro M(), le stylo PL(), napoleon(), plaque(), decors paris/champs/londres."""
import sys,os,subprocess,wave,json,numpy as np,skia
from multiprocessing import Pool
from briques import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="L'HISTOIRE D'UNE CHANSON"; TP=1.09
B=["La chanson la plus parisienne du monde... n'est pas née à Paris_!",
"Pire : au début, elle parlait d'une autre rue. Et son nom... va te faire bondir_!",
"Londres, 1968. Cinq jeunes Anglais chantent une rue de leur capitale.",
"Résultat_? Le disque passe presque inaperçu.",
"Mais un producteur français tombe dessus, et le fait écouter à Joe Dassin.",
"Coup de foudre_! Et tiens, lui non plus n'est pas né à Paris : il est américain, né à New York_!",
"Il lui faut des paroles en français. Le parolier demande : c'est quoi, cette rue_?",
"On raconte que la réponse fut : un peu les Champs-Élysées de Londres.",
"Et hop_! La chanson fait ses valises, traverse la mer, et déménage à Paris.",
"1969 : plus de 500_000 disques vendus_!",
"Il la rechante même en allemand, et en japonais_!",
"Et nos cinq Anglais, alors_? Leur groupe, lui, n'a jamais connu le succès.",
"Et la rue du début, alors_? Elle s'appelle... Waterloo Road_!",
"Oui, Waterloo_! Comme la plus célèbre défaite de Napoléon.",
"Et l'Arc de triomphe, tout en haut des Champs-Élysées, devine qui l'a commandé_? Napoléon_!",
"Et toi, quelle ville mériterait sa chanson_?"]
B=[b.replace(' :','') for b in B]
WD={int(k):v for k,v in json.load(open('mots.json')).items()}
CUT={int(k):v for k,v in json.load(open(f'{VOIX}/coupes.json')).items()}
def conv(i,x): return max(0,x-sum(max(0,min(x,b)-a) for a,b in CUT[i+1]))/TP
def clipdur(i): w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N_=len(B); CD=[clipdur(i) for i in range(N_)]
DEB=[.03]+[.12]*(N_-1); QUE=[.26]*(N_-1)+[1.5]; QUE[12]=.65; QUE[5]=.4; QUE[14]=.5
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N_)]; ST=[sum(SD[:i]) for i in range(N_+1)]
def cale(i):
    ws=B[i].split(); wd=WD[i+1]
    assert len(ws)==len(wd),(i,len(ws),[w['text'] for w in wd])
    d=[DEB[i]+conv(i,w['start']) for w in wd]
    r=[[d[j],d[j+1] if j+1<len(ws) else DEB[i]+CD[i]+.25,ws[j].rstrip(',.' if not ws[j].endswith('...') else ',').replace('_',' ')] for j in range(len(ws))]
    for q in r: q[1]=max(q[0]+.07,min(q[1],q[0]+1.1))
    return r
MO=[cale(i) for i in range(N_)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]-.08
BT=.5; G0=[0.]; T_=titre
def hop(t): return abs(math.sin(math.pi*(t+G0[0])/BT))
W0='#FFFFFF'
# ------------------------------------------------------------ personnages
def chap_(c,k,a=0,x=0,y=0):
    """chapeau pose au sommet d'une tete ronde, base en (0,0)"""
    c.save(); c.translate(x,y); c.rotate(a)
    if k=='beret': svg(c,'M -122 6 Q -170 -66 -60 -92 Q 60 -112 142 -60 Q 176 -20 112 8 Q 0 34 -122 6 Z','#D8323C',8); svg(c,'M 22 -98 Q 26 -122 44 -128',None,12); svg(c,'M -84 -52 Q -40 -78 20 -80',None,10,'#FF8A8A')
    if k=='melon': svg(c,'M -98 0 Q -104 -128 0 -130 Q 104 -128 98 0 Z','#3A3448',8); svg(c,'M -98 -24 Q 0 4 98 -24 L 98 2 Q 0 30 -98 2 Z','#C8433F',5); svg(c,'M -152 -14 Q -130 24 0 24 Q 130 24 152 -14 Q 160 44 0 48 Q -160 44 -152 -14 Z','#3A3448',8)
    if k=='vert': svg(c,'M -92 0 Q -70 -120 -10 -104 Q 20 -128 60 -104 Q 88 -80 92 0 Z','#4E8F4A',8); svg(c,'M -92 -20 Q 0 6 92 -20 L 94 2 Q 0 28 -94 2 Z','#2F5E34',5); svg(c,'M -144 -6 Q 0 46 144 -6 Q 130 44 0 46 Q -130 44 -144 -6 Z','#4E8F4A',8); svg(c,'M 66 -20 Q 60 -130 128 -168 Q 140 -90 84 -16 Z','#FFF3D2',6)
    if k=='bandeau': svg(c,'M -136 4 Q 0 -40 136 4 L 140 46 Q 0 0 -140 46 Z','#FFFFFF',7); ov(c,0,2,19,19,'#E6322E',0); svg(c,'M 134 10 L 200 -24 L 190 20 L 214 50 L 138 42 Z','#FFFFFF',6)
    c.restore()
def N(c,x,y,s,t,ch='beret',h='#4FB4F0',h2='#2F86C8',tilt=0,L=None,R=None,marche=0,objL=None,objR=None,ombre=True,jambes=True,foul=None,ha=-8,hy=0,**k):
    """l'heroine : la chanson, une croche bleue"""
    br=math.sin(t*3); c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-120,-16,120,22),fill('#20131C',60))
    c.rotate(tilt)
    if jambes:
        for d in(-1,1): up=max(0,math.sin(t*marche)*d)*26 if marche else 0; membre(c,d*44,-70,d*50,-16-up,main=False); ov(c,d*56,-10-up,36,18,'#FFFFFF',6)
    c.translate(0,br*3); svg(c,'M 118 -190 L 118 -560 Q 230 -530 260 -430 Q 272 -370 246 -320 Q 240 -410 146 -436 L 146 -170 Z',h2,8)
    L=L or(-176,-120+br*5); R=R or(182,-120-br*5); membre(c,-128,-176,*L,b=16)
    if objL: c.save(); c.translate(*L); objL(c); c.restore()
    c.save(); c.translate(0,-186); c.rotate(-8); ov(c,0,0,160,132,h,8); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(-156,-128,156,128)); c.save(); c.clipPath(p,True)
    if foul=='raye': [c.drawLine(-170,56+q*30,170,56+q*30,line('#FFFFFF',13)) for q in range(3)]
    c.restore(); c.drawArc(skia.Rect.MakeLTRB(-138,-112,138,112),190,58,False,line('#FFFFFF',12,130)); c.restore()
    membre(c,128,-160,*R,b=16)
    if objR: c.save(); c.translate(*R); objR(c); c.restore()
    if ch: chap_(c,ch,ha,-24,-296+hy)
    visage(c,t,y=-214,**k); c.restore()
def M(c,x,y,s,t,L=None,R=None,tilt=0,marche=0,objL=None,objR=None,ch=None,casq=False,h='#FFD35C',ombre=True,**k):
    """le chanteur : un micro vivant"""
    br=math.sin(t*3+1); c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-120,-16,120,22),fill('#20131C',60))
    c.rotate(tilt)
    for d in(-1,1): up=max(0,math.sin(t*marche)*d)*26 if marche else 0; membre(c,d*34,-60,d*44,-16-up,main=False); ov(c,d*52,-10-up,38,19,'#3B2A2E',6)
    c.translate(0,br*3); L=L or(-150,-110); R=R or(150,-110); membre(c,-54,-190,*L,h=h,w=32); membre(c,54,-190,*R,h=h,w=32)
    for z,q in((objL,L),(objR,R)):
        if z: c.save(); c.translate(*q); z(c); c.restore()
    svg(c,'M -74 -240 L 74 -240 L 50 -50 Q 0 -36 -50 -50 Z',h,8); svg(c,'M 0 -206 L -34 -226 L -34 -186 Z','#C8433F',5); svg(c,'M 0 -206 L 34 -226 L 34 -186 Z','#C8433F',5)
    ov(c,0,-368,146,136,'#D7DCE4',8); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(-142,-500,142,-236)); c.save(); c.clipPath(p,True)
    for q in range(-9,10): c.drawLine(q*34-100,-510,q*34+100,-230,line('#A9B1C0',4)); c.drawLine(q*34+100,-510,q*34-100,-230,line('#A9B1C0',4))
    c.restore(); ov(c,0,-346,122,84,'#EEF1F6',0); rr(c,-104,-258,208,34,14,'#8A93A6',7)
    if casq: c.drawArc(skia.Rect.MakeLTRB(-172,-540,172,-196),195,150,False,line(OUT,30)); c.drawArc(skia.Rect.MakeLTRB(-172,-540,172,-196),195,150,False,line('#FF5C7A',18)); [rr(c,d*160-26,-410,52,96,22,'#FF5C7A') for d in(-1,1)]
    if ch: chap_(c,ch,-6,-10,-486)
    visage(c,t,y=-376,**k); c.restore()
def PL(c,x,y,s,t,L=None,R=None,tilt=0,objL=None,objR=None,**k):
    """le parolier : un stylo plume vivant"""
    br=math.sin(t*3+2); c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-110,-16,110,22),fill('#20131C',60)); c.rotate(tilt)
    for d in(-1,1): membre(c,d*40,-70,d*48,-16,main=False); ov(c,d*56,-10,36,18,'#3B2A2E',6)
    c.translate(0,br*3); L=L or(-180,-150); R=R or(180,-150); membre(c,-104,-230,*L,h='#2F7F78',w=32); membre(c,104,-230,*R,h='#2F7F78',w=32)
    svg(c,'M -56 -510 L 0 -660 L 56 -510 Z','#E9C46A',8); c.drawLine(0,-640,0,-560,line(OUT,6)); ov(c,0,-556,9,9,OUT,0); rr(c,-116,-520,232,470,54,'#2F9C92',8); rr(c,-116,-150,232,30,0,'#E9C46A',6); c.drawLine(-84,-460,-84,-190,line('#FFFFFF',12,120)); rr(c,82,-470,26,200,12,'#E9C46A',6)
    for z,q in((objL,L),(objR,R)):
        if z: c.save(); c.translate(*q); z(c); c.restore()
    visage(c,t,y=-350,**k); [c.drawCircle(d*48+k.get('look',(0,0))[0]*10,-350,52,line('#3B2A2E',7)) for d in(-1,1)]; c.restore()
def napoleon(c,x,y,s,t,**k):
    c.save(); c.translate(x,y); c.scale(s,s); q=k.pop('saut',0); c.translate(0,-q); g(c,0,0,1,t,**{**dict(top='#2F4A8C',bas='#FFFDF8',hair='frange',hc='#4A3328',gilet='#FFFDF8',pieds='#2B2A38',R=(18,-136),L=(-100,-100)),**k}); b=math.sin(t*3)*2.5
    for d in(-1,1): ov(c,d*72,-196,30,14,'#E9C46A',5); [c.drawLine(d*72+z*12,-188,d*72+z*12,-170,line('#E9C46A',6)) for z in(-1,0,1)]
    c.translate(0,b); c.rotate(k.get('look',(0,0))[0]*3); svg(c,'M -214 -392 Q -150 -430 -110 -520 Q 0 -610 110 -520 Q 150 -430 214 -392 Q 100 -404 0 -408 Q -100 -404 -214 -392 Z','#2B2A38',8); svg(c,'M -196 -402 Q -138 -440 -102 -510 Q 0 -590 102 -510 Q 138 -440 196 -402',None,7,'#E9C46A'); [ov(c,60,-470,r_,r_,h_,0) for r_,h_ in((30,'#C8433F'),(20,'#FFFFFF'),(10,'#2F4A8C'))]; c.restore()
ANG=[('#C8433F','court','#7A4B2E'),('#5E9B4C','frange','#D9A03A'),('#9A62B8','raide','#2B2430'),('#E98B3B','boucles','#8A4B2A'),('#3F7FB5','long','#4A3328')]
def guit(c,h='#F2A541',a=-28):
    c.save(); c.rotate(a); rr(c,-12,-250,24,170,5,'#8A5232',5); rr(c,-20,-286,40,42,6,'#6E3F2C',5); svg(c,'M 0 -96 Q 50 -96 48 -50 Q 46 -36 40 -30 Q 66 -10 62 22 Q 54 66 0 66 Q -54 66 -62 22 Q -66 -10 -40 -30 Q -46 -36 -48 -50 Q -50 -96 0 -96 Z',h,6); ov(c,0,-8,17,17,'#3B2A2E',0); c.drawLine(0,-240,0,40,line('#FFF6E0',3)); c.restore()
def ang(c,i,x,y,s,t,inst=True,**k):
    top,hr,hc=ANG[i]
    if i==1 and inst: pass
    g(c,x,y,s,t,**{**dict(top=top,bas='#3E4A68',hair=hr,hc=hc,ph=i*1.3,**(dict(L=(-46,-110),R=(70,-150)) if inst and i in(0,2,3) else {})),**k})
    if inst and i in(0,2,3): c.save(); c.translate(x,y); c.scale(s,s); c.translate(8,-110); guit(c,('#F2A541','','#7FC4EE','#E6483D')[i],38); ov(c,-34,14,20,19,SKIN,5); c.restore()
    if inst and i==4: c.save(); c.translate(x,y); c.scale(s,s); rr(c,-150,-120,300,46,10,'#4A4E5C',6); rr(c,-140,-112,280,26,4,'#FFFFFF',4); [rr(c,-128+q*34,-112,14,16,2,OUT,0) for q in range(8)]; c.restore()
    if inst and i==1: c.save(); c.translate(x,y); c.scale(s,s); ov(c,0,-60,92,66,'#E6483D',7); ov(c,0,-100,92,30,'#FFFFFF',6); c.restore()
def prod(c,x,y,s,t,**k): g(c,x,y,s,t,**{**dict(top='#7A5A8C',bas='#4A3A4E',hair='cotes',hc='#8A8896',barbe='moustache',bc='#8A8896',lun='#3B2A2E',cravate='#FFD35C'),**k})
# ------------------------------------------------------------ objets
def vinyle(c,x,y,r,t,h='#FF8A4C',v=1):
    ov(c,x,y,r,r,'#26232F',max(5,r*.05)); [c.drawCircle(x,y,r*k,line('#4A465A',max(2,r*.015))) for k in(.88,.76,.64,.52)]
    a=t*180*v; [c.drawArc(skia.Rect.MakeLTRB(x-r*.8,y-r*.8,x+r*.8,y+r*.8),a+z,30,False,line('#FFFFFF',r*.07,110)) for z in(0,180)]; ov(c,x,y,r*.34,r*.34,h,max(4,r*.03)); ov(c,x,y,r*.06,r*.06,OUT,0)
def platine(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-240,-60,480,150,20,'#B5703F',8); c.save(); c.scale(1,.42); vinyle(c,-40,-150,190,t); c.restore(); c.drawLine(180,-90,70,-60,line(OUT,18)); c.drawLine(180,-90,70,-60,line('#D7DCE4',9)); ov(c,180,-90,24,22,'#8A8896',6); [ov(c,-170+q*60,50,18,18,'#FFD35C',5) for q in range(3)]; c.restore()
def baguette(c): c.save(); c.rotate(24); rr(c,-28,-230,56,330,28,'#E0A04A',7); [c.drawLine(-14,-190+q*62,16,-214+q*62,line('#FFE2A8',9)) for q in range(5)]; c.restore()
def valise(c,s=1,h='#B5703F'): c.save(); c.scale(s,s); rr(c,-38,-26,76,40,14,None or fill('#000000',0),11); rr(c,-110,4,220,150,18,h,8); c.drawLine(-60,6,-60,152,line('#FFD35C',13)); c.drawLine(60,6,60,152,line('#FFD35C',13)); c.restore()
def plaque(c,x,y,s,txt,u=1,a=0,style='paris',sous=None):
    k=pop(u)
    if k<=0: return
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s*k,s*k)
    if style=='paris':
        rr(c,-330,-120,660,240,18,'#1F7A4C',8); rr(c,-310,-100,620,200,10,'#1F4FA8',6); text(c,sous or 'AVENUE DES',0,-34,46); text(c,txt,0,56,84,mx=580)
    else:
        rr(c,-380,-120,760,240,14,'#FFFFFF',10); text(c,txt,0,26,104,'#1E1A22',mx=700); text(c,sous or 'LONDRES',0,92,48,'#D0262E')
        [ov(c,d*350,z,9,9,'#8A8896',4) for d in(-1,1) for z in(-92,92)]
    c.restore()
def drap(c,x,y,w,h,t,u=0):
    """tissu sur la plaque ; u : il tombe"""
    c.save(); c.translate(x,y+1500*u*u); c.rotate(24*u); z=8*math.sin(t*5); svg(c,f'M {-w} {-h} Q 0 {-h-30} {w} {-h} L {w+10} {h+z} Q {w*.75} {h+44-z} {w*.5} {h} Q {w*.25} {h+44+z} 0 {h} Q {-w*.25} {h+44-z} {-w*.5} {h} Q {-w*.75} {h+44+z} {-w-10} {h-z} Z','#8E2F5A',9); [c.drawLine(q*w,-h+20,q*w*1.02,h-10,line('#6A1F42',6)) for q in(-.6,-.2,.25,.62)]; text(c,'?',0,62,210,'#FFE14D',20); c.restore()
def questions(c,t,t0,L): 
    for i,(x,y) in enumerate(L): q=pop((t-t0-i*.14)/.2); c.save(); c.translate(x,y); c.scale(q,q); c.rotate(12*math.sin(t*4+i)); text(c,'?',0,60,180,C4[i%4],20); c.restore()
def pluie(c,t,n=46,a=150):
    for i in range(n): x=(i*97+t*120)%1150-30; y=(i*211+t*1500)%1950; c.drawLine(x,y,x-10,y+44,line('#CFE4FF',5,a))
def petales(c,t,n=26):
    for i in range(n): x=(i*131+60*math.sin(t*1.5+i)+t*60)%1140-30; y=(i*173+t*210)%1500; c.save(); c.translate(x,y); c.rotate(t*90+i*30); ov(c,0,0,17,10,'#FFB7CE',3); c.restore()
# ------------------------------------------------------------ decors
def nuages_(c,L,h='#FFFFFF',a=235): [ov(c,x+d*r*.9,y+abs(d)*r*.2,r*(1-.25*abs(d)),r*.6*(1-.2*abs(d)),fill(h,a),0) for x,y,r in L for d in(-1,0,1)]
def eiffel(c,x,y,s,h='#9A6A4A'):
    c.save(); c.translate(x,y); c.scale(s,s); svg(c,'M -190 0 Q -70 -220 -46 -420 Q -22 -620 -10 -820 L 10 -820 Q 22 -620 46 -420 Q 70 -220 190 0 L 112 0 Q 90 -110 0 -116 Q -90 -110 -112 0 Z',h,9); c.drawLine(0,-820,0,-900,line(OUT,10))
    for y0,w in((-210,98),(-420,62)): rr(c,-w,y0-18,2*w,34,6,'#B5825C',7)
    for a,b,w0,w1 in((-234,-400,76,48),(-440,-600,42,26),(-600,-740,24,14)): c.drawLine(-w0,a,w1,b,line(OUT,5)); c.drawLine(w0,a,-w1,b,line(OUT,5))
    for d in(-1,1): c.drawLine(d*150,-20,d*92,-180,line(OUT,5)); c.drawLine(d*124,-60,d*126,-150,line(OUT,5))
    c.restore()
def immeuble(c,x,y,w,h,seed=0,col_='#F3E2C4'):
    rr(c,x,y-h,w,h,4,col_,7); svg(c,f'M {x-8} {y-h} L {x+18} {y-h-90} L {x+w-18} {y-h-90} L {x+w+8} {y-h} Z','#6E7F9C',7); n=max(1,int(w//78)); st=w/n
    for i in range(n):
        ov(c,x+st*(i+.5),y-h-44,17,24,'#FFE9A8',5)
        for j in range(int((h-130)//130)): X=x+st*(i+.5); Y=y-h+34+j*130; rr(c,X-19,Y,38,72,5,'#BFE3F5',5); c.drawLine(X,Y,X,Y+72,line(W0,4)); rr(c,X-27,Y+66,54,15,3,'#4A4E5C',3)
def arbre(c,x,y,s,h='#7FB85E'): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-13,-130,26,130,6,'#8A5A3A',6); rr(c,-74,-310,148,190,56,h,7); [ov(c,a,b,14,10,'#A5D67F',0) for a,b in((-34,-260),(20,-220),(-20,-176),(34,-280))]; c.restore()
def paris(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1100,['#FF9FA8','#FFE3B0'])); nuages_(c,((180,420,70),(880,360,80))); eiffel(c,540,1160,.98)
    for x,w,h in((-40,230,520),(880,240,560)): immeuble(c,x,1180,w,h)
    for x,w,h in((170,170,360),(740,160,390)): immeuble(c,x,1180,w,h,0,'#F8EBD3')
    c.drawRect(skia.Rect.MakeLTRB(0,1170,W,H),grad(1170,H,['#E8D3C0','#B99A92'])); c.drawLine(0,1170,W,1170,line(OUT,7)); random.seed(5)
    for i in range(44): yy=random.uniform(1200,H); k=(yy-1170)/700; rr(c,random.uniform(-40,W),yy,50+70*k,16+18*k,10,'#D9BFB0',3,'#A98990')
    for x in(60,1020): arbre(c,x,1260,1.1)
def arc(c,x,y,s):
    """arc de triomphe simplifie, pied en (x,y)"""
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-250,-470,500,470,6,'#F4E3C3',9); rr(c,-270,-540,540,80,8,'#FBEFD6',9); rr(c,-262,-400,524,26,4,'#E0C79C',6); svg(c,'M -96 0 L -96 -240 Q -96 -344 0 -348 Q 96 -344 96 -240 L 96 0 Z',grad(-348,0,['#8ED0F2','#FFE3B0']),9)
    for d in(-1,1): rr(c,d*174-50,-230,100,150,8,'#E0C79C',6); ov(c,d*174,-178,24,24,'#F4E3C3',5); rr(c,d*174-20,-152,40,56,10,'#F4E3C3',5); rr(c,d*174-52,-350,104,80,6,'#E0C79C',6); rr(c,d*174-76,-44,152,44,4,'#FBEFD6',6)
    [ov(c,-225+i*50,-500,13,13,'#E0C79C',4) for i in range(10)]; c.restore()
def champs(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1100,['#6EC3F0','#FFF1D0'])); nuages_(c,((170,300,64),(900,330,74))); arc(c,540,1130,.95)
    c.drawRect(skia.Rect.MakeLTRB(0,1120,W,H),grad(1120,H,['#D8CFC8','#A99AA0'])); c.drawLine(0,1120,W,1120,line(OUT,6)); poly(c,[(400,1120),(680,1120),(1180,H),(-100,H)],'#77748A',7)
    for i in range(6): y=1140+i*i*26; h=14+i*16; poly(c,[(536-i*1.5,y),(544+i*1.5,y),(548+i*2.5,y+h),(532-i*2.5,y+h)],'#FFFFFF',0)
    for d in(-1,1):
        for i,(dx,s) in enumerate(((250,.55),(330,.8),(440,1.15))): x=540+d*dx; i==1 and immeuble(c,x+(20 if d>0 else -240),1190,230,560); arbre(c,x,1150+i*34,s)
def bus(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-230,-330,460,310,26,'#D8262E',9); [rr(c,-206+i*104,z,90,70,8,'#CDEBF8',6) for i in range(4) for z in(-306,-186)]; c.drawLine(-230,-212,230,-212,line('#FFFFFF',10)); [(ov(c,d*130,-20,48,48,'#2B2A38',8),ov(c,d*130,-20,18,18,'#D7DCE4',4)) for d in(-1,1)]; ov(c,214,-80,13,16,'#FFE14D',5); c.restore()
def londres(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1150,['#8FA0B8','#E3DCD0'])); nuages_(c,((200,330,90),(560,270,80),(900,390,90)),'#F2F2F4',210)
    rr(c,800,470,150,710,4,'#D9B577',8); rr(c,782,440,186,190,6,'#E8C98C',8); ov(c,875,535,72,72,'#FFFDF8',8); c.drawLine(875,535,875,485,line(OUT,8)); c.drawLine(875,535,908,552,line(OUT,8)); poly(c,[(790,440),(960,440),(875,220)],'#5A6B7C',8); [c.drawLine(x,650,x,1170,line('#B08C50',6)) for x in(838,875,912)]
    for i,(x,w,h,k) in enumerate(((-30,200,560,'#A8573F'),(170,190,470,'#C4705A'),(360,200,540,'#96503E'),(560,210,450,'#B8674E'))):
        rr(c,x,1180-h,w,h,4,k,7); poly(c,[(x-8,1180-h),(x+w+8,1180-h),(x+w/2,1180-h-100)],'#4A4E5C',7); rr(c,x+w*.7,1180-h-120,30,80,3,k,5)
        for a in range(2):
            for b in range(2): rr(c,x+28+a*(w-100),1180-h+44+b*140,48,80,4,'#FFE9B0' if (a+b+i)%2 else '#CDEBF8',6); c.drawLine(x+52+a*(w-100),1180-h+44+b*140,x+52+a*(w-100),1180-h+124+b*140,line(W0,5))
        rr(c,x+w/2-30,1060,60,120,6,['#2F5E8C','#2F6A54','#D8262E','#3A3448'][i],6)
    c.drawRect(skia.Rect.MakeLTRB(0,1175,W,H),grad(1175,H,['#9C9AA8','#686578'])); c.drawLine(0,1175,W,1175,line(OUT,7)); [c.drawLine(540+(i-3)*170,1175,540+(i-3)*430,H,line('#3B2A2E',4,60)) for i in range(7)]; [c.drawLine(0,y,W,y,line('#3B2A2E',4,60)) for y in(1260,1390,1580,1810)]
def cabine(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-90,-430,180,430,8,'#D8262E',9); rr(c,-100,-470,200,50,16,'#D8262E',8); rr(c,-70,-414,140,34,4,'#FFFFFF',4); [rr(c,-66+a*48,-360+b*80,36,66,3,'#CDEBF8',4) for a in range(3) for b in range(4)]; c.restore()
def disquaire(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#F4B860','#E07A4C'])); 
    for i in range(3):
        for j in range(3): x=180+i*360; y=440+j*200; rr(c,x-84,y-84,168,168,8,['#2F9C92','#FFE9B0','#C8433F','#8FC1E8','#9A62B8'][(i+j*2)%5],7); ov(c,x,y,54,54,'#26232F',5); ov(c,x,y,18,18,['#FFD35C','#FF9DB5','#8FE0FF'][(i+j)%3],4)
    rr(c,-20,1060,1120,150,0,'#9C5A3A',7); random.seed(3)
    for i in range(34): x=-10+i*33; rr(c,x,985+random.uniform(-14,14),26,130,3,random.choice(['#C8433F','#4C8FC9','#E9C46A','#5E9B4C','#9A62B8','#FFFFFF']),5)
    rr(c,-20,1090,1120,120,0,'#9C5A3A',7); planches(c,1210,'#8A5E44','#55382E')
def bavarois(c):
    collines(c)
    for x,w,h in((40,300,330),(760,300,380)):
        rr(c,x,1160-h,w,h,4,'#FFF6E0',8); poly(c,[(x-30,1160-h),(x+w+30,1160-h),(x+w/2,1160-h-190)],'#B5503A',8); [c.drawLine(x+q*w/3,1160-h,x+q*w/3,1160,line('#7A4B2E',14)) for q in(0,1,2,3)]; c.drawLine(x,1160-h/2,x+w,1160-h/2,line('#7A4B2E',14)); c.drawLine(x,1160-h/2,x+w/3,1160-h,line('#7A4B2E',12)); c.drawLine(x+w,1160-h/2,x+2*w/3,1160-h,line('#7A4B2E',12)); [fleur(c,x+w/3+14+i*26,1160-h/2-16,.9,['#E6483D','#FF9DB5'][i%2]) for i in range(4)]
    c.drawRect(skia.Rect.MakeLTRB(0,1160,W,H),grad(1160,H,['#B7D98A','#7FB05C'])); c.drawLine(0,1160,W,1160,line(OUT,6))
def bois(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#3F4E78','#8A6A84'])); rr(c,90,420,300,420,12,'#5A3A3E',8); rr(c,112,442,256,376,6,grad(442,818,['#22305E','#7E6AA0']),6); eiffel(c,240,812,.36,'#4A4468'); c.drawLine(240,442,240,818,line('#5A3A3E',9)); rr(c,640,470,360,26,6,'#8A5A3A',7); rr(c,640,690,360,26,6,'#8A5A3A',7); random.seed(9)
    for y in(470,690):
        x=655
        while x<960: w=random.choice([30,40,50]); h=random.uniform(90,150); rr(c,x,y-h,w,h,4,random.choice(['#C8433F','#4C8FC9','#E9C46A','#5E9B4C','#FFFFFF']),5); x+=w+4
    rr(c,-20,1090,1120,120,0,'#6A4650',7); planches(c,1200,'#9C6A4C','#5E3F34'); c.drawCircle(540,900,620,radial(540,900,620,'#FFD98A',110))
moteur.DEC.update(paris=paris,champs=champs,londres=londres,disquaire=disquaire,bavarois=bavarois,bois=bois,nyc=lambda c:moteur.DEC_ny(c)); 
import lieux; moteur.DEC_ny=lambda c:lieux.newyork(c,False); moteur.DEC.update(mer=lieux.mer,japon=lieux.japon_nuit)
# ------------------------------------------------------------ scenes
def s1(c,t,d):
    tf=at(0,"n'est"); v=t-tf
    if t<tf:
        cam(c,1.0+.05*t,540,1000); decor(c,'paris'); rayons(c,540,900,t,'#FFFFFF',34); notes(c,t,540,1000,6,480,380,1,.6); N(c,520,1420-14*hop(t),1.5,t,'beret',foul='raye',mouth='grin',look=(0,0),L=(-190,-250),R=(214,-190),objR=baguette)
    else:
        cam(c,1.08+.05*v,540,1000); decor(c,'paris'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#2A1040',110)); rayons(c,540,900,t,'#FF6F6F',70); N(c,520,1420,1.5,t,None,foul='raye',mouth='o',wide=1.28,brow=1,L=(-200,-330),R=(214,-330)); u=min(1,v/.7); chap_(c,'beret',0,0,0) if 0 else None
        c.save(); c.translate(484+560*u,960-700*u+900*u*u); c.scale(1.5,1.5); chap_(c,'beret',260*u); c.restore(); flash(c,v,.14)
def t1(c,t):
    tf=at(0,"n'est")
    if t<tf: T_(c,'100 %\nPARISIENNE ?',300,1,124)
    else: T_(c,'PAS NÉE\nÀ PARIS !',300,(t-tf)/.18,136,'#FF6F6F')
def s2(c,t,d):
    te=at(1,'et'); tb=at(1,'va')
    if t<te:
        cam(c,1.0+.05*t,540,950); decor(c,'noir'); rayons(c,540,720,t,'#8FE0FF',36); u=max(0,t-at(1,'autre')); plaque(c,540,720+900*u*u,1.15,'CHAMPS-ÉLYSÉES',(t+.1)/.2,(-3+60*u) if u else 2*math.sin(t*6)); gars(c,540,1430,1.0,t,mouth='o' if u else 'smallo',look=(0,-.7),wide=1.2,brow=1,L=(-150,-250) if u else None,R=(150,-250) if u else None)
        if u: croix(c,250,560,830,880,u/.25,40); croix(c,830,560,250,880,(u-.15)/.25,40)
        T_(c,'PIRE !' if not u else 'UNE AUTRE RUE ?!',345,(t+.05 if not u else u)/.2,150 if not u else 112,'#FF9A9A')
    else:
        v=t-te; cam(c,1.0+.05*v,540,950); decor(c,'noir'); rayons(c,540,720,t,'#FFE14D',46); z=4*math.sin(t*38) if t>tb else 0; drap(c,540+z,720,360,140,t); J=abs(math.sin((t-tb)*6)) if t>tb else 0
        gars(c,240,1430-170*J,.95,t,mouth='o' if t>tb else 'smallo',look=(.5,-.6),wide=1.25,brow=1,L=(-150,-300 if J else -110),R=(150,-300)); N(c,810,1420,1.0,t,'beret',mouth='smallo',look=(-.4,-.3),brow=1,R=(60,-120)); T_(c,'SON NOM ? SECRET !' if t<tb else 'RÉPONSE À LA FIN',345,(v if t<tb else t-tb)/.2,98)
def s3(c,t,d):
    tc=at(2,'cinq'); tr=at(2,'une'); cam(c,1.0+.05*t/d,540,950); decor(c,'londres')
    if t<tc: bus(c,lerp(-300,760,ease(t/1.3)),1300,1.05); cabine(c,960,1290,.9); N(c,330,1420,1.05,t,'melon',marche=9,mouth='grin',look=(.4,0)); T_(c,'LONDRES',350,t/.2,150); T_(c,'1968',480,(t-at(2,'1968'))/.2,120,'#FFFFFF')
    else:
        v=t-tc
        for i,x in enumerate((120,330,540,750,960)): k=pop((v-i*.09)/.22); ang(c,i,x,1400+(20 if i%2 else 0)-14*hop(t+i*.12),.86*k,t,mouth='o' if (i in(0,2)) and math.sin(t*9)>0 else 'grin',look=(0,0)) if k>0 else None
        notes(c,t,540,980,8,460,320,.95,.7)
        if t>tr: plaque(c,540,700,.72,'? ? ? ROAD'.replace(' ROAD',''),(t-tr)/.2,2*math.sin(t*5),'uk')
        T_(c,'5 JEUNES ANGLAIS' if t<tr else 'LEUR RUE : MYSTÈRE',345,(v if t<tr else t-tr)/.2,104 if t<tr else 96,'#FFFFFF')
def s4(c,t,d):
    tp=at(3,'le'); cam(c,1.0+.05*t/d,540,950); decor(c,'londres'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#26305A',110))
    if t<tp:
        [ang(c,i,x,1420,1.05,t,False,mouth='smallo',look=(0,-.4),wide=1.15,brow=1) for i,x in((0,210),(1,540),(2,870))]; T_(c,'RÉSULTAT ?',345,(t+.05)/.2,140)
    else:
        v=t-tp; u=v*330
        N(c,540,1340,1.15,t,'melon',mouth='sad' if t>at(3,'presque') else 'o',look=(.3*math.sin(t*2),.2),brow=1,L=(-170,-210),R=(182,-210),larmes=t>at(3,'inaperçu')); 
        for i,(x0,dr) in enumerate(((1180,-1),(-120,1),(1560,-1))): X=x0+dr*u*1.5; g(c,X,1600,.78,t,top=('#7A8AA8','#A87A6A','#6A8A7A')[i],hat='mou',hatc=('#3A3448','#8A5A3A'),look=(dr*.9,0),mouth='flat',walk=8,ph=i,hair='court')
        pluie(c,t); T_(c,'PRESQUE PERSONNE...' if t>at(3,'presque') else 'LE DISQUE SORT...',345,(t-at(3,'presque') if t>at(3,'presque') else v)/.2,92,'#FFFFFF')
def s5(c,t,d):
    td=at(4,'tombe'); te=at(4,'et'); cam(c,1.0+.05*t/d,540,950); decor(c,'disquaire')
    if t<te:
        on=t>td; 
        if on: rayons(c,700,830,t,'#FFF3A8',90)
        prod(c,330,1420,1.25,t,look=(.7,-.5 if on else .5),mouth='grin' if on else 'flat',wide=1.2 if on else 1,R=(150,-300) if on else (110,-90),brow=1 if on else 0)
        if on: k=pop((t-td)/.2); c.save(); c.translate(730,840); c.scale(k,k); vinyle(c,0,0,200,t); chap_(c,'melon',0,0,-176); c.restore()
        else: loupe(c,620+90*math.sin(t*4),960,110)
        T_(c,'EN FRANCE...' if not on else 'TIENS, TIENS !',345,(t+.02 if not on else t-td)/.2,118)
    else:
        v=t-te; prod(c,210,1410,1.0,t,look=(.7,-.1),mouth='grin',R=(150,-130)); platine(c,520,1290,.9,t); M(c,850,1410,1.1,t,casq=True,mouth='smallo' if t<at(4,'joe') else 'grin',look=(-.5,0),wide=1.15,tilt=5*math.sin(t*6)); notes(c,t,540,1080,7,300,420,1,.8); T_(c,'ÉCOUTE ÇA !' if t<at(4,'joe') else 'JOE DASSIN',345,(v if t<at(4,'joe') else t-at(4,'joe'))/.2,128,'#FFE14D' if t<at(4,'joe') else '#FFFFFF')
def s6(c,t,d):
    tt=at(5,'et'); ta=at(5,'il'); tn=at(5,'né',1)
    if t<tt: cam(c,1.0+.06*t,540,950); decor(c,'scene_'); rayons(c,540,850,t,'#FF9DB5',80); M(c,320,1410-20*hop(t),1.15,t,mouth='grin',look=(.6,0),R=(190,-230),L=(-170,-280)); N(c,760,1410-20*hop(t+.2),1.1,t,'melon',mouth='grin',look=(-.6,0),L=(-200,-230),R=(190,-280)); coeurs(c,t,540,1000,9,380,480); T_(c,'COUP DE FOUDRE !',345,t/.18,108,'#FF9DB5')
    elif t<ta: v=t-tt; cam(c,1.0+.05*v,540,950); decor(c,'paris'); M(c,540,1420,1.45,t,ch='beret',mouth='smallo' if t<at(5,"n'est") else 'grin',look=(.5*math.sin(t*3),.1),R=(60,-210) if t<at(5,"n'est") else (170,-120)); T_(c,'LUI NON PLUS !' if t>at(5,'non') else 'ET TIENS...',345,(t-at(5,'non') if t>at(5,'non') else v)/.2,116)
    else:
        v=t-ta; cam(c,1.0+.05*v,540,950); decor(c,'nyc'); feu_art(c,230,560,230,(v*.7)%1,'#FFE14D'); feu_art(c,860,480,220,(v*.7+.5)%1,'#FF9DB5'); rayons(c,540,900,t,'#8FE0FF',34); M(c,540,1420-18*hop(t),1.4,t,mouth='grin',wide=1.1,look=(0,0),L=(-170,-300),R=(190,-130),objR=lambda c:valise(c,.9)); flash(c,v,.14); T_(c,'AMÉRICAIN !' if t<tn else 'NÉ À NEW YORK !',345,(v if t<tn else t-tn)/.2,128 if t<tn else 112)
def s7(c,t,d):
    tp=at(6,'le'); tq=at(6,"c'est"); cam(c,1.0+.05*t/d,540,950); decor(c,'bois')
    if t<tp:
        M(c,300,1410,1.05,t,mouth='talk',look=(.5,-.4),R=(190,-260)); N(c,800,1410,1.0,t,'melon',mouth='smallo',look=(-.5,-.2)); k=pop((t-.1)/.2); c.save(); c.translate(560,760); c.scale(k,k); c.rotate(-4); rr(c,-190,-230,380,420,12,'#FFF8E6',8); text(c,'PAROLES',0,-150,54,'#C8433F'); [c.drawLine(-140,-90+q*56,140,-90+q*56,line('#B9A88C',5)) for q in range(5)]; c.restore(); T_(c,'PAGE BLANCHE...' if t<at(6,'en') else 'EN FRANÇAIS, SVP !',345,(t if t<at(6,'en') else t-at(6,'en'))/.2,108,'#FFFFFF')
    else:
        v=t-tp; PL(c,360,1420,1.15,t,mouth='talk' if t>tq else 'smile',look=(.6,-.2),wide=1.15 if t>tq else 1,brow=1 if t>tq else 0,R=(190,-400) if t>tq else (180,-150)); M(c,840,1420,1.0,t,mouth='smile' if t<tq else 'flat',look=(-.5,-.1))
        if t>tq: plaque(c,660,660,.62,'? ? ?',(t-tq)/.2,3*math.sin(t*5),'uk'); questions(c,t,tq+.25,((130,700),(950,860),(120,980)))
        T_(c,'LE PAROLIER' if t<tq else 'C\'EST QUOI, CETTE RUE ?',345,(v if t<tq else t-tq)/.2,128 if t<tq else 86)
def s8(c,t,d):
    tc=at(7,'un'); 
    if t<tc:
        cam(c,1.0+.05*t,540,950); decor(c,'bois'); M(c,330,1420,1.2,t,mouth='talk',look=(.6,0),R=(180,-330)); PL(c,800,1420,1.05,t,mouth='smallo',look=(-.6,0),wide=1.2,brow=1); k=pop((t-at(7,'réponse'))/.2); c.save(); c.translate(560,680); c.scale(k,k); bulle(c,'C\'est un peu...',0,0,1,76,tail=(-130,190)); c.restore(); T_(c,'ON RACONTE QUE...',345,(t+.03)/.2,108,'#FFFFFF'); return
    v=t-tc; u=ease(v/.35); decor(c,'bois')
    for k_,(n,x0) in enumerate((('londres',-1),('champs',1))):
        c.save(); c.translate(x0*560*(1-u),0); p=skia.Path(); [p.addPoly([skia.Point(*q) for q in (((0,0),(600,0),(480,H),(0,H)) if k_==0 else ((600,0),(W,0),(W,H),(480,H)))],True)]; c.clipPath(p,True); c.translate(-300 if k_==0 else 270,0); decor(c,n); c.restore()
    c.drawLine(600,0,480,H,line(OUT,26)); c.drawLine(600,0,480,H,line('#FFFFFF',14)); z=6*math.sin(t*5); N(c,250,1400-14*hop(t),.95,t,'melon',mouth='grin',look=(.5,0)); N(c,830,1400-14*hop(t+.25),.95,t,'beret',foul='raye',mouth='grin',look=(-.5,0)); k=pop((t-at(7,'champs'))/.2)
    if k: c.save(); c.translate(540,820); c.scale(k,k); ov(c,0,0,110,110,'#FFE14D',10); text(c,'=',0,56,160,'#3B2A2E'); c.restore()
    T_(c,'LES « CHAMPS »\nDE LONDRES !',330,(t-at(7,'champs'))/.2,104)
def s9(c,t,d):
    tt=at(8,'traverse'); td=at(8,'et',1)
    if t<tt:
        cam(c,1.0+.05*t,540,950); decor(c,'londres'); k=t>at(8,'fait'); N(c,470,1420-(30*hop(t) if not k else 0),1.3,t,'melon',mouth='grin',look=(.5,.2 if k else 0),R=(210,-170),L=(-190,-280),marche=10 if k else 0,objR=(lambda c:valise(c,1.0)) if k else None); cabine(c,960,1290,.9) if not k else None; T_(c,'ET HOP !' if not k else 'LES VALISES !',345,(t if not k else t-at(8,'fait'))/.2,140 if not k else 120)
    elif t<td:
        v=t-tt; cam(c,1.02,540,950); decor(c,'mer'); X=lerp(160,900,v/(td-tt)); Y=1190+14*math.sin(t*4); N(c,X,Y-130,.95,t,'melon',mouth='grin',look=(.7,-.1),L=(-190,-290),R=(200,-260),ombre=False,tilt=4*math.sin(t*4)); c.save(); c.translate(0,0); svg(c,f'M {X-300} {Y-150} L {X+300} {Y-150} Q {X+250} {Y+60} {X+190} {Y+60} L {X-190} {Y+60} Q {X-250} {Y+60} {X-300} {Y-150} Z','#C8433F',9); svg(c,f'M {X-278} {Y-90} L {X+278} {Y-90}',None,16,'#FFFFFF'); c.restore(); vagues(c,t,1260,7); T_(c,'LA MANCHE !',345,v/.2,128,'#FFFFFF')
    else:
        v=t-td; tp=at(8,'à'); cam(c,1.0+.05*v,540,950); decor(c,'champs'); rayons(c,540,900,t,'#FFF3A8',60); pa=t>tp; N(c,540,1420-24*hop(t),1.35,t,'beret' if pa else 'melon',foul='raye' if pa else None,mouth='grin',L=(-190,-300),R=(200,-300)); 
        if pa: flash(c,t-tp,.12); confetti(c,t,40); u=min(1,(t-tp)/.6); c.save(); c.translate(500-600*u,1000-500*u+500*u*u); c.scale(1.3,1.3); chap_(c,'melon',-300*u); c.restore()
        T_(c,'BONJOUR PARIS !' if pa else 'ON ARRIVE...',345,(t-tp if pa else v)/.2,112)
def s10(c,t,d):
    tp=at(9,'plus'); cam(c,1.0+.05*t/d+.01*hop(t),540,950); decor(c,'champs'); rayons(c,540,820,t,'#FFF3A8',70)
    for i in range(14): q=(t*.55+i/14)%1; x=(i*223)%1000+40; vinyle(c,x,-120+1500*q,64,t+i,['#FF8A4C','#FFE14D','#FF9DB5','#8FE0FF'][i%4],2)
    M(c,290,1410-20*hop(t),1.1,t,mouth='o' if math.sin(t*9)>-.3 else 'grin',L=(-170,-300),R=(170,-200)); N(c,780,1410-20*hop(t+.2),1.1,t,'beret',foul='raye',mouth='grin',L=(-190,-290),R=(200,-290))
    if t<tp: T_(c,'1969',360,(t+.1)/.18,190)
    else: n=int(500000*ease((t-tp)/1.1)); T_(c,('+ DE ' if n>=500000 else '')+f'{n:,}'.replace(',',' '),350,(t-tp)/.2,106); T_(c,'DISQUES !',470,(t-at(9,'disques'))/.2,100,'#FFFFFF'); confetti(c,t,40)
def s11(c,t,d):
    tj=at(10,'et'); ta=at(10,'en')
    if t<ta: cam(c,1.05,540,950); decor(c,'scene_'); rayons(c,540,850,t,'#FFE9A8',60); M(c,540,1420-16*hop(t),1.45,t,mouth='o' if math.sin(t*9)>-.3 else 'grin',L=(-180,-310),R=(180,-310)); T_(c,'ENCORE !',345,(t+.05)/.2,140)
    elif t<tj: v=t-ta; cam(c,1.02+.04*v,540,950); decor(c,'bavarois'); N(c,540,1420-22*hop(t),1.45,t,'vert',mouth='o' if math.sin(t*10)>0 else 'grin',L=(-190,-300),R=(206,-300)); notes(c,t,540,980,7,440,360,1,.8); T_(c,'EN ALLEMAND !',345,v/.18,120)
    else: v=t-tj; cam(c,1.02+.04*v,540,950); decor(c,'japon'); [lampion(c,x,540,1.15) for x in(110,970)]; N(c,540,1420-22*hop(t),1.45,t,'bandeau',hy=26,mouth='o' if math.sin(t*10)>0 else 'grin',L=(-190,-300),R=(206,-300)); petales(c,t); T_(c,'EN JAPONAIS !',345,v/.18,120)
def s12(c,t,d):
    tl=at(11,'leur'); cam(c,1.0+.06*t/d,540,980); decor(c,'londres'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1A48',150 if t>tl else 60)); tr=t>tl
    for i,x in enumerate((120,330,540,750,960)): ang(c,i,x,1400+(24 if i%2 else 0),.88,t,not tr,mouth='sad' if tr else 'smallo',look=(0,.5) if tr else (.5*math.sin(t*3),-.2),brow=1,larmes=tr and i in(1,3),blink=None)
    if tr: pluie(c,t,50); k=pop((t-tl-.3)/.2); c.save(); c.translate(540,690); c.scale(k,k); c.rotate(4*math.sin(t*3)); vinyle(c,0,0,150,0); c.drawLine(-40,-140,20,-20,line('#FFFFFF',9)); c.drawLine(20,-20,-10,60,line('#FFFFFF',9)); c.restore()
    T_(c,'ET EUX, ALORS ?' if not tr else 'JAMAIS LE SUCCÈS...',345,(t+.03 if not tr else t-tl)/.2,112 if not tr else 94,'#FFFFFF')
def s13(c,t,d):
    te=at(12,'elle'); tw=at(12,'waterloo'); cam(c,1.0+.05*t/d+(.03 if t>tw else 0),540,900); decor(c,'noir'); rayons(c,540,760,t,'#FFE14D' if t>tw else '#8FE0FF',80 if t>tw else 40)
    u=0 if t<tw else (t-tw)/.55; z=5*math.sin(t*40) if te<t<tw else 0
    if t>=tw: plaque(c,540,690,1.22,'WATERLOO ROAD',1,-2+2*math.sin(t*4),'uk'); flash(c,t-tw,.16)
    if u<1.2: drap(c,540+z,690,440,160,t,u)
    gars(c,250,1430-(60*hop(t) if t>tw else 0),1.0,t,mouth='o' if t>te else 'smallo',look=(.4,-.7),wide=1.28 if t>tw else 1.1,brow=1,L=(-150,-300) if t>tw else None,R=(150,-300) if t>te else None); N(c,820,1420,1.0,t,'melon',mouth='grin' if t>tw else 'smallo',look=(-.4,-.6),L=(-190,-300) if t>tw else None,R=(60,-120) if t<tw else (200,-290)); 
    if t>tw: confetti(c,t,30)
    T_(c,'ET LA RUE ?' if t<te else('ELLE S\'APPELLE...' if t<tw else 'WATERLOO ?!'),345,(t+.03 if t<te else(t-te if t<tw else t-tw))/.2,124 if t<te or t>tw else 106,'#FFFFFF' if t<tw else '#FF9A9A')
def s14(c,t,d):
    tc=at(13,'comme'); td=at(13,'défaite')
    if t<tc: cam(c,1.05+.05*t,540,1000); decor(c,'collines'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#C8281E',60)); rayons(c,540,900,t,'#FF5C4D',60); napoleon(c,540,1440,1.6,t,saut=50*abs(math.sin(t*9)),mouth='o',rouge=.6,brow=-1,wide=1.15,blink=False,L=(-150,-300),R=(150,-300)); T_(c,'« QUOI ?! »',345,(t+.02)/.2,150,'#FF9A9A'); return
    v=t-tc; cam(c,1.0+.05*v,540,950); decor(c,'collines'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#26305A',130)); c.drawRect(skia.Rect.MakeLTRB(0,1200,W,H),fill('#55704E')); c.drawLine(0,1200,W,1200,line(OUT,6)); df=t>td
    c.drawLine(830,1400,830,780,line(OUT,26)); c.drawLine(830,1400,830,780,line('#A87048',14)); w=14*math.sin(t*6); svg(c,f'M 830 790 Q 920 {760+w} 1040 {800-w} L 1040 {980-w} Q 920 {940+w} 830 980 Z','#FFFFFF',8)
    napoleon(c,400,1420,1.45,t,mouth='sad' if df else 'flat',look=(.3,.4),brow=1 if df else -1,larmes=df,blink=False); pluie(c,t,50); T_(c,'1815' if not df else 'LA GROSSE DÉFAITE',345,(v if not df else t-td)/.2,170 if not df else 98,'#FFFFFF')
def s15(c,t,d):
    td=at(14,'devine'); tn=at(14,'napoléon')
    cam(c,1.0+.06*t/d,540,950); decor(c,'champs')
    if t<td: N(c,230,1420-16*hop(t),.95,t,'beret',foul='raye',mouth='grin',look=(.5,-.7),R=(190,-300)); gars(c,860,1420,.95,t,mouth='o',look=(-.5,-.8),wide=1.15,L=(-150,-300)); u=max(0,t-at(14,'tout')); u and [poly(c,[(540-46,520-30*hop(t)),(540+46,520-30*hop(t)),(540,590-30*hop(t))],'#FF6F6F',8)]; T_(c,'L\'ARC DE TRIOMPHE',345,(t+.02)/.2,100)
    elif t<tn: c.drawRect(skia.Rect.MakeWH(W,H),fill('#1A1030',130)); rayons(c,540,900,t,'#FFE9A8',56); ombre_de(c,lambda c:napoleon(c,540,1430,1.5,t,blink=False)); k=pop((t-td-.1)/.2); c.save(); c.translate(540,1050); c.scale(k,k); text(c,'?',0,70,230,'#FFE14D',22); c.restore(); T_(c,'QUI L\'A COMMANDÉ ?',345,(t-td)/.2,96,'#FFFFFF')
    else: v=t-tn; rayons(c,540,900,t,'#FFF3A8',90); napoleon(c,540,1430,1.5,t,saut=24*hop(t),mouth='grin',blink=False,L=(-160,-290),wide=1.05); confetti(c,t,46); flash(c,v,.15); T_(c,'ENCORE LUI !',345,v/.18,136)
VL=['LILLE','DAKAR','LYON','ALGER','NANTES','LIÈGE','BREST','RABAT','MARSEILLE','GENÈVE']
def s16(c,t,d):
    tq=at(15,'quelle'); cam(c,1.0+.04*t/d+.006*hop(t),540,950); decor(c,'champs'); rayons(c,540,820,t,'#FFF3A8',60); i=int(max(0,t-tq)/.36)%len(VL)
    plaque(c,540,670,1.15,'? ? ?' if t<tq else VL[i],(t+.1)/.2,2*math.sin(t*5),sous='LA CHANSON DE'); gars(c,270,1420,1.1,t,mouth='talk' if t<d-1.5 else 'grin',look=(.2,-.2),R=(150,-290)); N(c,790,1420-18*hop(t),1.1,t,'beret',foul='raye',mouth='grin',look=(-.2,-.2),L=(-190,-290),R=(200,-290)); confetti(c,t,26); T_(c,'ET TOI ?' if t<tq else 'ÉCRIS TA VILLE !',345,(t+.02 if t<tq else t-tq)/.2,140 if t<tq else 112)
import lieux as _l; feu_art=_l.feu_art; vagues=_l.vagues; lampion=_l.lampion
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15,s16]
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
