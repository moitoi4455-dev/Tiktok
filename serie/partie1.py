"""Partie 1. Usage : python3 partie1.py <dossier voix> <dossier travail> [image|video]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from moteur import *
VOIX,TR,MODE=sys.argv[1],sys.argv[2],sys.argv[3]
ETIQ='PARTIE 1'
LIG=["Sur la photo de mariage de papi, la mariée n'est pas mamie.",
"Je l'ai trouvée au grenier, cachée au fond d'une vieille valise.",
"Papi, tout jeune, en costume. Et à son bras, une inconnue en robe blanche.",
"Au dos, quatre mots : « Pour toujours, ta Jeanne. »",
"Mamie, elle, m'a toujours dit que leur photo de mariage était perdue.",
"Alors le soir, à table, j'ai demandé : « Au fait... c'est qui, Jeanne ? »",
"Papi a lâché sa cuillère. Et mamie a quitté la table, sans un mot.",
"Le samedi, papi sort en costume, un bouquet dans le dos. « Je vais chercher le pain ! »",
"Des fleurs, pour aller chercher le pain ? Je l'ai suivi, en cachette.",
"Il sonne à une porte bleue. Une vieille dame ouvre... Ce sourire. C'est elle. La mariée !",
"Elle chuchote : « Ta femme ne se doute de rien ? » Et papi répond : « De rien du tout. »",
"À ce moment-là, une main se pose sur mon épaule. Je me retourne... C'est mamie.",
"« Cette photo, je la connais. Regarde bien, tout en bas : il y a quelqu'un d'autre. »",
"Et toi, tu l'as vu ? La réponse ce soir, dans la partie 2. Abonne-toi, pour ne pas la rater !"]
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
CD=[clipdur(i) for i in range(len(LIG))]
SD=[math.ceil((d+.8)*30)/30 for d in CD]; ST=[sum(SD[:i]) for i in range(len(SD))]
DEB=[.05]+[.3]*(len(LIG)-1)
MO=[mots(l,CD[i],DEB[i]) for i,l in enumerate(LIG)]
def at(i,mot,k=0):
    """instant ou le k-ieme mot commencant par <mot> est dit"""
    return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]
def titre(c,s,y,u,sz=70,h='#FFE14D'):
    k=pop(u); c.save(); c.translate(540,y); c.scale(k,k); c.rotate(-2)
    for i,l in enumerate(s.split('\n')): text(c,l,0,i*sz*1.15,sz,h,20,mx=960)
    c.restore()
def cercle(c,x,y,r,u,h='#E6322E',w=14):
    a=360*ease(u)
    if a>1: c.drawArc(skia.Rect.MakeLTRB(x-r,y-r*1.05,x+r,y+r*1.05),-110,a+ (12 if a>359 else 0),False,line(h,w))
def pous(c,t,n=14):
    for i in range(n):
        x=(i*197+t*14*(1+i%3))%W; y=(i*331-t*22*(1+i%2))%1200; c.drawCircle(x,y,4+i%3*2,fill('#FFF3C9',120))
def valise(c,x,y,ou):
    c.save(); c.translate(x,y)
    h=-190*ou
    poly(c,[(-230,-120),(230,-120),(205+20*ou,-130+h),(-205-20*ou,-130+h)],'#7A4A30')
    if ou>.3: poly(c,[(-205,-126),(205,-126),(192,-120+h),(-192,-120+h)],'#C98A92',4)
    rr(c,-240,-130,480,170,20,'#A8663D'); [rr(c,q,-130,34,170,4,'#6B3F28',4) for q in(-160,126)]
    rr(c,-34,-60,68,20,10,'#6B3F28',5); [rr(c,q,-118,30,26,5,'#FFD35C',4) for q in(-80,50)]
    c.restore()
# ------------------------------------------------------------------ scenes : f(c,t,d,cd)
def s1(c,t,d):
    cam(c,1.02+.05*ease(t/d),540,800); decor(c,'grenier'); pous(c,t)
    z=1+.10*ease(t/d); r=math.sin(t*2)*1.5-4
    photo(c,410,800,1.0*z,r); 
    # cercle rouge autour de la mariee
    c.save(); c.translate(410,800); c.rotate(r); c.scale(z,z); cercle(c,102,-112,132,(t+.12)/.45,w=16); c.restore()
    perso(c,872,1405,.88,'garcon',t,look=(-1,-.5),mouth='o',wide=1.12,blink=False,brow=1,L=(-150,-190),R=(118,-200+8*math.sin(t*6)))
    k=1+.12*math.sin(t*7)
    c.save(); c.translate(905,800); c.rotate(10*math.sin(t*5)); c.scale(k,k); text(c,'?!',0,40,150,'#FFE14D',26); c.restore()
def t1(c,t,d): titre(c,'QUI EST CETTE\nMARIÉE ?',272,1,72)
def s2(c,t,d):
    cam(c,1+.22*ease(t/d),540,1050); decor(c,'grenier'); pous(c,t)
    poly(c,[(470,250),(610,250),(860,1330),(240,1330)],fill('#FFF3C9',46),0)
    ou=ease((t-.25)/.5); g=ease((t-1.5)/1.0)
    perso(c,300 if t<1.2 else 300,1290,.95,'garcon',t,look=(1,.7) if g<.4 else(1,-.1),mouth='smallo' if g<.5 else 'o',R=(150,-150+20*math.sin(t*3)) if ou<1 else (140,-215),wide=1+.12*g,blink=False if g>.3 else None)
    valise(c,700,1340,ou)
    if g>0:
        y=lerp(1190,790,g); c.drawCircle(700,y,330*g,radial(700,y,330*g+1,'#FFF3C9',210)); photo(c,700,y,.24+.26*g,lerp(30,6,g)+2*math.sin(t*2))
def s3(c,t,d):
    decor(c,'grenier'); tb=at(2,'une')-.15; u=ease((t-tb+.5)/.8)
    c.save(); cam(c,1.0,540,960); z=lerp(2.05,2.25,u)+.05*t/d
    px,py=lerp(212-320,418-320,u),lerp(330-410,340-410,u)
    c.translate(540,840); c.scale(z,z); c.translate(-px,-py); photo(c,0,0,1); c.restore()
    if u<.4: bulle(c,'PAPI',300,1230,(t-.35)/.3,64,(430,1080))
    if u>.6: bulle(c,'???',800,1240,(t-tb-.25)/.3,84,(650,1100),tc='#C8433F')
def s4(c,t,d):
    cam(c,1.0+.06*t/d,540,800); decor(c,'grenier'); pous(c,t); a=ease((t-.05)/.55)*math.pi; sx=math.cos(a)
    photo(c,540,800,1.22,-3+math.sin(t*2),abs(sx)+.02,verso=sx<0)
    if sx<0:
        tq=at(3,'Pour'); c.save(); c.translate(540,800); c.rotate(-3+math.sin(t*2)); c.scale(-sx,1)
        for i,(s,y,sz,w0) in enumerate((('Pour toujours,',-90,82,'Pour'),('ta Jeanne.',60,104,'ta'))):
            v=ease((t-at(3,w0)+.05)/.55); f=font(sz,'ital'); ww=f.measureText(s)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(-ww/2-10,y-sz-10,(ww+20)*v,sz*1.6)); text(c,s,0,y,sz,'#3E4F8F',st='ital'); c.restore()
        v=ease((t-at(3,'Jeanne')-.2)/.35)
        if v>0: svg(c,f'M -230 105 Q 0 {105+40*v} {-230+460*v} 100',None,8,'#C8433F'); 
        c.restore()
    c.save(); c.translate(180,1330); c.rotate(24); rr(c,-52,-170,104,300,50,SKIN); c.restore(); c.save(); c.translate(900,1330); c.rotate(-24); rr(c,-52,-170,104,300,50,SKIN); c.restore()
def s5(c,t,d):
    cam(c,1.0+.16*ease(t/d),540,820); decor(c,'salon')
    # cadre vide au milieu
    rr(c,380,330,320,400,10,'#C99A3A'); rr(c,408,358,264,344,4,'#FBF3E2',4)
    for i in range(9): c.drawLine(424+i*28,374,436+i*28,374,line('#B9A88C',4)); c.drawLine(424+i*28,686,436+i*28,686,line('#B9A88C',4))
    text(c,'?',540,590+6*math.sin(t*4),190,'#D9C7A0')
    rr(c,440,742,200,46,8,'#FFD35C',4); text(c,'Mariage',540,777,33,'#5A3A2E')
    ti=at(4,'perdue')
    perso(c,300,1335,.98,'mamie',t,look=(.9,-.55) if t<1.4 else(-.6,.5),mouth='talk' if t<ti else 'sad',brow=1,R=(185,-240+18*math.sin(t*8)) if t<1.4 else(60,-120),objR=(lambda c:(c.drawLine(0,0,30,-70,line('#7A4F38',12)),[ov(c,34+q*14,-96+abs(q)*8,18,30,'#FF9DB5',4) for q in(-1,0,1)])) if t<1.4 else None)
    perso(c,790,1350,.86,'garcon',t,look=(-.8,-.6),mouth='flat' if t>2 else 'smallo',brow=1,ph=2)
    bulle(c,'« Perdue... »',300,735,(t-ti+.1)/.3,50,(310,810))
def table(c,t,who=(1,1,1),cu=0):
    """scene de repas ; cu : temps depuis la chute de la cuillere"""
    sw=6*math.sin(t*1.6); c.save(); c.translate(540,0); c.rotate(sw); c.drawLine(0,-20,0,300,line(OUT,8)); poly(c,[(-120,400),(-50,300),(50,300),(120,400)],'#C8433F'); ov(c,0,404,34,24,'#FFF3C9',4); c.restore()
    c.drawCircle(540,560,520,radial(540,560,520,'#FFE9A8',90))
def nappe(c,t,cu=-1):
    rr(c,-40,1190,1160,420,40,'#F6EBDD'); 
    for i in range(12): c.drawLine(-20+i*100,1196,-20+i*100,1610,line('#E58B84',18,130))
    for i in range(3): c.drawLine(-40,1260+i*110,1120,1260+i*110,line('#E58B84',18,130))
    for x in(205,540,875):
        ov(c,x,1262,112,40,'#FFFFFF'); ov(c,x,1254,84,26,'#F2A65A',4)
        for q in(0,1): 
            v=(t*.5+q*.5+x*.01)%1; svg(c,f'M {x-24+q*46} {1230-v*90} Q {x-44+q*46} {1205-v*90} {x-24+q*46} {1180-v*90}',skia.Paint(Alphaf=0),6,(int(150*math.sin(v*math.pi))<<24)|0xFFFFFF)
def s6(c,t,d):
    tj=at(5,"c'est"); u=ease((t-tj+.4)/.5); cam(c,1+.30*u,540,1010); decor(c,'cuisine'); table(c,t)
    lk=(0,0) if u<.5 else None
    perso(c,205,1330,.92,'papi',t,look=(.2,.8) if u<.5 else(1,0),mouth='smile' if u<.5 else 'flat',wide=1 if u<.5 else 1.12,R=(70,-150+16*math.sin(t*5)) if u<.5 else(70,-150),objR=cuil,blink=None if u<.5 else False)
    perso(c,875,1330,.92,'mamie',t,look=(-.2,.8) if u<.5 else(-1,0),mouth='smile' if u<.5 else 'flat',wide=1 if u<.5 else 1.1,ph=1,blink=None if u<.5 else False)
    perso(c,540,1330,.92,'garcon',t,look=(math.sin(t*1.7)*.8,0),mouth='talk' if t>tj-.6 else 'smallo',ph=2,R=(120,-190) if u>.3 else(96,-98))
    nappe(c,t); bulle(c,"C'est qui, Jeanne ?",540,745,(t-tj)/.3,58,(540,840))
def cuil(c): c.drawLine(0,10,0,-50,line(OUT,16)); c.drawLine(0,10,0,-50,line('#D7DCE4',8)); ov(c,0,-68,17,24,'#D7DCE4',5)
def s7(c,t,d):
    tc=at(6,'lâché'); tm=at(6,'mamie')-.15; v=max(0,t-tc); m_=max(0,t-tm)
    sh=8*math.exp(-6*max(0,v-.45))*math.sin(t*60) if v>.45 else 0; c.translate(0,sh)
    if t<tm: cam(c,1.42,330,1010)
    else: cam(c,1.42-.30*ease(m_/.8),lerp(560,640,ease(m_/2)),1000)
    decor(c,'cuisine'); table(c,t)
    perso(c,205,1330,.92,'papi',t,look=(.3,.6) if t<tm else(1,0),mouth='o',wide=1.18,blink=False,brow=1,R=(78,-160),objR=cuil if v<=0 else None,sueur=t>tc+.3)
    perso(c,540,1330,.92,'garcon',t,look=(-1,.1) if t<tm else(1,0),mouth='smallo' if t<tm+.6 else 'sad',wide=1.1,ph=2,brow=1 if t>tm else 0)
    if t<tm+.25: perso(c,875,1330,.92,'mamie',t,look=(-.6,.6),mouth='sad',brow=1,ph=1)
    else:
        g=ease((m_-.25)/1.9); perso(c,875+g*420,1330-20*math.sin(min(1,g*4)*math.pi),.92,'mamie',t,look=(1,.5),mouth='sad',brow=1,walk=9,ph=1)
    nappe(c,t)
    if 0<v: 
        q=min(1,v/.45); x=275+q*30; y=1185+(-90*math.sin(q*math.pi))+q*70; c.save(); c.translate(x,y); c.rotate(200*q); cuil(c); c.restore()
        if .4<v<1.1:
            w=(v-.4)/.7
            for i in range(9): a=math.pi*(i+.5)/9; ov(c,205+math.cos(a)*170*w,1250-math.sin(a)*190*w+230*w*w,11,13,'#F2A65A',4)
            text(c,'PLOUF !',270,800-40*w,64,'#FFFFFF',18)
def s8(c,t,d):
    tb=at(7,'un'); tp=at(7,'Je'); cam(c,1+.14*ease(t/d),540,900); decor(c,'maison_papi')
    # garcon a la fenetre
    c.save(); c.clipRect(skia.Rect.MakeXYWH(737,777,136,176)); perso(c,805,1080+20*math.sin(t),.52,'garcon',t,look=(-1,.3),mouth='smallo',ombre=False); c.restore(); rr(c,737,777,136,176,4,skia.Paint(Alphaf=0),5)
    g=ease((t-.1)/1.6); x=lerp(535,440,g); s=lerp(.86,1.10,g); y=lerp(1235,1300,g)
    # bouquet cache dans le dos, puis montre par un clin
    pk=ease((t-tb)/.4)
    perso(c,x,y,s,'papi',t,suit=True,look=(math.sin(t*2.4)*.9,0) if t<tp else(.8,-.3),mouth='smile' if t<tp else 'talk',walk=9 if g<1 else 0,R=(lerp(80,170,pk),lerp(-110,-150,pk)),backR=True,objR=lambda c:bouquet(c,1.35),L=(-96,-98) if t<tp else(-130,-230+20*math.sin(t*9)),sueur=t>tp)
    if tb<t<tp: 
        k=pop((t-tb)/.3); c.save(); c.translate(870,1080); c.rotate(math.sin(t*5)*6); c.scale(k,k); poly(c,[(-110,60),(-30,20),(-60,-30)],'#E6322E'); c.restore()
        text(c,'suspect...',850,1050,54,'#FFFFFF',16)
    bulle(c,'Je vais chercher\nle pain !',540,540,(t-tp)/.3,58,(450,690))
def rue(c,off):
    village(c); 
    for i in range(-1,5):
        x=i*520-off%520; n=i+int(off//520); h=['#F2B8A0','#F7E2C0','#BFD8E8','#E9C46A'][n%4]
        if n==2:   # boulangerie
            rr(c,x,560,440,680,6,'#F7D9A0'); rr(c,x-14,700,468,110,10,'#A8663D'); text(c,'BOULANGERIE',x+220,775,50,'#FFF3DC',mx=420)
            rr(c,x+30,850,220,250,8,'#FFF0C0'); [svg(c,f'M {x+60+q*50} 1080 L {x+90+q*50} 900',None,34) or svg(c,f'M {x+60+q*50} 1080 L {x+90+q*50} 900',None,24,'#E0A050') for q in range(4)]; rr(c,x+30,1040,220,60,4,'#A8663D'); rr(c,x+290,850,120,390,8,'#8A5A3A')
            poly(c,[(x-30,560),(x+40,430),(x+400,430),(x+470,560)],'#C8604A')
        else:
            rr(c,x,600,440,640,6,h); poly(c,[(x-30,600),(x+60,430),(x+380,430),(x+470,600)],['#8A5A5E','#C8604A','#6B7A9A','#B4654C'][n%4])
            for q in(50,290): rr(c,x+q,680,100,130,6,'#FFF0C0'); c.drawLine(x+q+50,680,x+q+50,810,line(OUT,5))
            rr(c,x+165,960,110,280,10,'#7A5A62')
    sol(c)
def s9(c,t,d):
    cam(c,1.03,540,960); off=780+t*150; rue(c,off)
    # papi devant, passe devant la boulangerie
    xp=lerp(690,800,ease(t/d)); back=math.sin(t*1.5)>.75
    perso(c,xp,1290,.80,'papi',t,suit=True,look=(1,0) if not back else(-1,0),mouth='smile',walk=10,R=(104,-150),objR=lambda c:bouquet(c,1.2))
    # poteaux au premier plan qui defilent ; garcon cache derriere
    bx=250-((off*1.0)%1)*0
    hop=abs(math.sin(t*3.2)); pk=1 if math.sin(t*3.2)>0 else -1
    perso(c,235+60*ease((math.sin(t*2)+1)/2),1405,.86,'garcon',t,look=(1,-.1),mouth='flat' if not back else 'o',walk=11,wide=1.08,brow=-1,R=(110,-190))
    buisson(c,190+20*math.sin(t*2),1440,.62)
    x=at(8,'pain'); 
    if t>x-.1: 
        k=pop((t-x+.1)/.3); c.save(); c.translate(560,560); c.scale(k,k); text(c,'Raté, la boulangerie !',0,0,60,'#FFE14D',20); c.restore()
def porte(c,o):
    """porte bleue, o=0 fermee, 1 ouverte"""
    w=340*(1-.86*o); 
    poly(c,[(370,594),(370+w,594+36*o),(370+w,1240-0*o),(370,1240)],'#3F7FC0')
    if o<.6:
        k=w/340
        for y in(640,920): poly(c,[(370+40*k,y),(370+300*k,y),(370+300*k,y+230),(370+40*k,y+230)],'#5B9BDB',5)
        ov(c,370+w*.88,930,13*k+3,14,'#FFD35C',4)
def s10(c,t,d):
    to=at(9,'ouvre')-.2; ts=at(9,'Ce'); te=at(9,'La'); o=ease((t-to)/.5); z=ease((t-ts+.2)/.5)
    c.save(); cam(c,1+.10*ease(t/2)+.55*z,lerp(540,585,z),lerp(960,965,z)); decor(c,'maison_jeanne')
    if o>0: perso(c,560,1236,.92,'jeanne',t,look=(-.6,.1) if t<te else(-.2,0),mouth='grin' if t>ts-.1 else 'smallo',blink=False if t>ts else None,L=(-140,-215+12*math.sin(t*7)) if z<.5 else(-90,-100))
    porte(c,o)
    perso(c,250,1390,.98,'papi',t,suit=True,look=(1,-.4),mouth='smile',R=(118,-215) if t<to else(100,-150),objR=None if t<to-.3 else lambda c:bouquet(c,1.2),L=(-88,-100))
    if .8<t<to: 
        k=abs(math.sin(t*9)); text(c,'DRING !',760,560,76,'#FFE14D',20+3*k)
    c.restore()
    if t>ts:
        k=pop((t-ts)/.35); c.save(); c.translate(258,470); c.rotate(-6+math.sin(t*2)); c.scale(k,k)
        rr(c,-196,-206,392,412,14,'#FBF3E2'); c.clipRect(skia.Rect.MakeXYWH(-176,-186,352,372)); c.scale(1.35,1.35); photo(c,-98-2,112-10,1); c.restore()
        cercle(c,258,474,190,(t-te+.2)/.35); 
        v=ease((t-te)/.25)
        if v>0: titre(c,"C'EST ELLE !",330,(t-te)/.25,80) if False else None
    if 0<t-te<.18: c.drawRect(skia.Rect.MakeWH(W,H),fill('#FFFFFF',int(190*(1-(t-te)/.18))))
def s11(c,t,d):
    tp=at(10,'De',1); tb=at(10,'Ta'); u=ease((t-tp+.5)/.5); cam(c,1.28+.06*t/d,540,930); decor(c,'maison_jeanne')
    perso(c,685,1240,.95,'jeanne',t,look=(-1,.1),mouth='talk' if tb-.1<t<tp-1 else 'smile',L=(-52,-222) if t<tp-.6 else(-96,-98),tilt=-5)
    c.save(); c.translate(0,0); porte(c,1); c.restore()
    perso(c,300,1270,.95,'papi',t,suit=True,look=(1,-.1),mouth='flat' if t<tp else 'talk',R=(100,-150),objR=lambda c:bouquet(c,1.1),brow=-1,tilt=5,L=(-96,-98))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,W,1500)); perso(c,865,1500+(1-ease(t/.5))*160,.72,'garcon',t,look=(-1,-.4),mouth='o',wide=1.2,brow=1,ph=2,L=(-110,-190),R=(110,-190)); c.restore(); buisson(c,870,1475,.72); 
    if t<tp-.55: bulle(c,'Ta femme ne se\ndoute de rien ?',620,540,(t-tb)/.3,50,(690,770))
    else: bulle(c,'De rien du tout.',470,600,(t-tp)/.3,56,(320,755))
def s12(c,t,d):
    tm=at(11,'une')+.15; tr=at(11,'retourne')-.1; tc=at(11,"C'est")-.05
    v=t-tm; u=ease((t-tc+.25)/.35); jit=14*math.exp(-5*v)*math.sin(t*70) if v>0 else 0
    c.translate(jit,0); z=1.18+.15*ease(t/tc)-.28*u; cam(c,max(1,z),lerp(470,600,u),1070)
    decor(c,'maison_jeanne'); porte(c,0); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1440',70))
    if v>-.4:
        g=ease((v+.4)/.4); mx=lerp(1300,745,g)
        if u<.5:
            c.save(); f=skia.ColorFilters.Blend(col('#1C1030'),skia.BlendMode.kSrcIn); c.saveLayer(None,skia.Paint(ColorFilter=f)); perso(c,mx,1390,1.18,'mamie',t,L=(-214,-142),ombre=False); c.restore(); c.restore()
        else: perso(c,745,1390,1.18,'mamie',t,L=(-214,-142),mouth='flat',look=(-.9,.2),blink=False)
    lk=(-1,-.2) if t<tm else((0,.0) if t<tr else(1,-.4))
    perso(c,420,1400,.98,'garcon',t,look=lk,mouth='smallo' if t<tm else 'o',wide=1.05 if t<tm else 1.24,blink=False if t>tm-.2 else None,brow=1,sueur=t>tm)
    if v>0:   # la main par-dessus l'epaule
        hx,hy=745-214*1.18,1390-142*1.18; 
        p=parse(f'M {745-66*1.18} {1390-178*1.18} Q 590 {hy+6} {hx} {hy}')
        c.drawPath(p,line(OUT,58)); c.drawPath(p,line('#1C1030' if u<.5 else '#9A62B8',46)); ov(c,hx,hy,30,27,'#1C1030' if u<.5 else SKIN,5)
    buisson(c,150,1470,.9)
    if u>.5: titre(c,'MAMIE ?!',410,(t-tc)/.25,120)
def s13(c,t,d):
    tr=at(12,'Regarde'); tq=at(12,'il'); u=ease((t-tr+.1)/.55)
    if u<.02:
        cam(c,1.05+.05*t,540,980); decor(c,'maison_jeanne'); porte(c,0)
        perso(c,690,1370,1.2,'mamie',t,look=(-.7,.35),mouth='talk',brow=1,L=(-120,-160),objL=lambda c:photo(c,-80,-50,.36,-8)); perso(c,165,1370,.82,'garcon',t,look=(1,-.4),mouth='o',wide=1.12,brow=1)
        return
    decor(c,'maison_jeanne'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1440',int(150*u)))
    z=lerp(.5,1.32,u); v=ease((t-tq+.5)/1.1); z+=.95*v; fx,fy=0,lerp(0,205,v)
    c.save(); c.translate(540,lerp(980,790,u)+0); c.scale(z,z); c.translate(-fx*1.0+ (20*v),-fy); photo(c,0,0,1,(1-v)*-4); 
    if v>.95: cercle(c,-20,240,128,(t-tq-.55)/.5,w=7)
    c.restore()
    if t>tq+.75: 
        for q,(x,y) in enumerate(((210,560),(870,600),(850,1120))): k=pop((t-tq-.75-q*.15)/.3); c.save(); c.translate(x,y); c.scale(k,k); c.rotate(12*math.sin(t*4+q)); text(c,'?',0,40,150,'#FFE14D',24); c.restore()
def s14(c,t,d):
    tl=at(13,'La'); ta=at(13,'Abonne'); u=ease((t-tl+.2)/.5)
    decor(c,'salon'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#2A1A4A',120))
    photo(c,lerp(540,330,u),lerp(840,800,u),lerp(1.24,.80,u)+.02*math.sin(t*3),lerp(-3,-7,u)+math.sin(t*2))
    if u<.3: 
        c.save(); c.translate(540,840); c.rotate(-3+math.sin(t*2)); c.scale(1.24,1.24); cercle(c,-20,240,128,t/.5,w=11); c.restore(); titre(c,"TU L'AS VU ?",280,t/.25,96)
    if u>0:
        perso(c,lerp(1350,790,u),1400,1.05,'garcon',t,look=(-.2,0) if t<ta else(0,0),mouth='talk' if t<at(13,'pour') else 'grin',R=(120,-265+34*math.sin(t*10)),blink=None)
        titre(c,'PARTIE 2\nCE SOIR',275,(t-tl)/.3,104)
        k=pop((t-ta)/.3)
        if k>0:
            p=1+.05*math.sin(t*8); c.save(); c.translate(345,1255); c.scale(k*p,k*p); rr(c,-240,-60,480,120,60,'#E6322E',7); text(c,'+ Abonne-toi',0,20,56); c.restore()
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
def dessine(c,i,t):
    c.clear(0xFF000000); c.save(); SC[i](c,t,SD[i]); c.restore()
    if i==0: t1(c,t,SD[i])
    fade=1-min(1,t/.12) if i>0 else 0
    finition(c,MO[i],t,ETIQ)
def rendu(i):
    n=round(SD[i]*30); f=f'{TR}/s{i+1:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf',os.environ.get('CRF','22'),'-preset','medium','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
    s=skia.Surface(W,H); c=s.getCanvas()
    for k in range(n):
        dessine(c,i,k/30); p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait()==0; return i
def musique(tot):
    sr=44100; n=int(tot*sr); x=np.zeros(n); bpm=.62
    ac=[(57,60,64),(53,57,60),(50,53,57),(52,56,59)]  # la mineur, mystere tendre
    k=0; T=0
    while T<tot:
        a=ac[(k//8)%4]; nn=[a[0],a[2],a[1]+12,a[2],a[0]+12,a[2],a[1]+12,a[2]][k%8]+12
        for note,am,dc in([(nn,.5,.9)]+([(a[0]-12,.8,2.4)] if k%8==0 else [])):
            i=int(T*sr); L=min(n-i,int(sr*dc*2.2)); 
            if L>0: q=np.arange(L)/sr; f=440*2**((note-69)/12); x[i:i+L]+=am*np.exp(-q/dc*2.2)*np.minimum(1,q/.012)*(np.sin(2*np.pi*f*q)+.25*np.sin(4*np.pi*f*q)+.08*np.sin(6*np.pi*f*q))
        T+=bpm/2; k+=1
    return x/np.abs(x).max()*.2
def audio():
    import scipy.signal as ss
    tot=sum(SD); sr=44100; m_=musique(tot); v=np.zeros(len(m_)+sr)
    for i in range(len(LIG)):
        w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; a=ss.resample_poly(a,sr,w.getframerate()); p=int((ST[i]+DEB[i])*sr); v[p:p+len(a)]+=a
    v=v[:len(m_)]
    env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(sr//3)/(sr//3),'same'); m_*=1-.62*np.clip(env*2,0,1); 
    def bruit(T,f):
        i=int(T*sr); 
        if 0<=i<len(m_)-len(f): m_[i:i+len(f)]+=f
    q=np.arange(int(.5*sr))/sr
    bruit(ST[6]+at(6,'lâché')+.42,.25*np.sin(2*np.pi*2100*q)*np.exp(-q*14))         # cuillere
    for j in(0,.28): bruit(ST[9]+.75+j,.16*(np.sin(2*np.pi*(1050 if j==0 else 830)*q))*np.exp(-q*7))  # sonnette
    bruit(ST[11]+at(11,'une')+.1,.5*np.sin(2*np.pi*62*q)*np.exp(-q*8))              # boum
    m_[-2*sr:]*=np.linspace(1,0,2*sr); y=np.clip(v*.95+m_,-.98,.98)
    w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
if __name__=='__main__':
    print('duree',sum(SD))
    if MODE=='image':
        s=skia.Surface(W,H); c=s.getCanvas(); n=5; pl=skia.Surface(270*7,480*10); pc=pl.getCanvas(); q=0
        lst=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(len(SC)); pl=skia.Surface(324*n,576*len(lst)); pc=pl.getCanvas()
        for a,i in enumerate(lst):
            for k in range(n):
                dessine(c,i,(SD[i]-.05)*k/(n-1)); pc.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(k*324,a*576,324,576),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        pl.makeImageSnapshot().save(f'{TR}/planche.png')
    else:
        with Pool(2) as p: print(p.map(rendu,range(len(SC)),chunksize=1))
        audio(); open(f'{TR}/l.txt','w').write(''.join(f"file 's{i+1:02d}.mp4'\n" for i in range(len(SC))))
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','0','-i',f'{TR}/l.txt','-c','copy',f'{TR}/muet.mp4'],check=True)
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',f'{TR}/muet.mp4','-i',f'{TR}/son.wav','-c:v','copy','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',f'{TR}/final.mp4'],check=True)
