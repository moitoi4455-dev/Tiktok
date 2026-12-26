"""Partie 2 (fin). Usage : python3 partie2.py <dossier voix> <dossier travail> [image|video] [numeros de scenes]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from moteur import *
VOIX,TR,MODE=sys.argv[1],sys.argv[2],sys.argv[3]
ETIQ='PARTIE 2 (FIN)'
LIG=["Mamie vient de surprendre papi... chez la mariée de sa photo cachée !",
"Elle me tend la photo : « Regarde, tout en bas. » Une ombre... avec un chignon.",
"« C'est moi, dit mamie. C'est moi qui ai pris cette photo. »",
"« La mariée, c'est Jeanne, la petite sœur de papi. Il l'a élevée tout seul, et conduite à l'autel. »",
"« Elle partait vivre à l'autre bout du monde, et elle n'avait pas un sou pour sa fête. »",
"« Alors, on lui a tout donné : l'argent de notre mariage à nous. »",
"« Notre photo n'est pas perdue. Elle n'existe pas. On ne s'est jamais mariés. »",
"Mais alors, pourquoi papi se cache ? Mamie serre les poings, et pousse la porte bleue.",
"Jeanne est là, revenue après cinquante ans. Et derrière elle... la robe blanche.",
"La même robe. Mais recousue... à la taille de mamie.",
"Papi devient tout rouge : « C'était une surprise... » Et il pose un genou à terre.",
"« J'ai cinquante ans de retard. Tu veux m'épouser ? »",
"« Tu en as mis, du temps ! », dit mamie, en pleurant de joie.",
"Aujourd'hui, le cadre du salon n'est plus vide. Et la petite ombre, avec un pompon... c'est moi.",
"Et toi, à qui tu donnerais tout ?"]
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
CD=[clipdur(i) for i in range(len(LIG))]
SD=[math.ceil((d+.8)*30)/30 for d in CD]; ST=[sum(SD[:i]) for i in range(len(SD))]
DEB=[.05]+[.3]*(len(LIG)-1)
MO=[mots(l,CD[i],DEB[i]) for i,l in enumerate(LIG)]
# les vraies pauses de la voix (debut du mot, en s dans le clip) recalent les legendes
PAUSE={0:[('chez',1.65)],1:[('Regarde',1.8),('Une',2.95),('avec',4.0)],2:[("C'est",1.3,1)],3:[("c'est",.8),('la',1.6,1),('Il',2.85),('et',4.15)],
6:[('Elle',1.5),('On',2.6)],7:[('pourquoi',.8),('Mamie',2.45),('et',3.7)],8:[('Et',2.7),('la',4.15)],9:[('Mais',.95),('à',1.95)],10:[('Et',2.95)],11:[('Tu',1.5)],13:[('Et',2.65),('avec',3.65),("c'est",5.05)],14:[('à',.7)]}
for i,l in PAUSE.items():
    m=MO[i]; ks=[0]; ts=[DEB[i]]
    for p in l:
        n=p[2] if len(p)>2 else 0
        idx=[j for j,x in enumerate(m) if x[2]==p[0] and j>ks[-1]] if len(p)<3 else [j for j,x in enumerate(m) if x[2].lower()==p[0].lower()]
        ks.append(idx[n] if len(p)>2 and len(idx)>n else idx[-1 if len(p)>2 else 0]); ts.append(DEB[i]+p[1])
    ks.append(len(m)); ts.append(DEB[i]+CD[i])
    for a in range(len(ks)-1):
        g=m[ks[a]:ks[a+1]]; s=sum(len(x[2])+2.2 for x in g); fin=ts[a+1]-(.3 if a<len(ks)-2 else 0); x0=ts[a]
        for x in g: x[0]=x0; x0+=(fin-ts[a])*(len(x[2])+2.2)/s; x[1]=x0
        g[-1][1]=ts[a+1] if a<len(ks)-2 else ts[a+1]+.35
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]
def titre(c,s,y,u,sz=70,h='#FFE14D',x=540):
    k=pop(u); c.save(); c.resetMatrix(); c.translate(x,y); c.scale(k,k); c.rotate(-2)   # toujours en coordonnees ecran
    for i,l in enumerate(s.split('\n')): text(c,l,0,i*sz*1.15,sz,h,20,mx=960)
    c.restore()
def cercle(c,x,y,r,u,h='#E6322E',w=14):
    a=360*ease(u)
    if a>1: c.drawArc(skia.Rect.MakeLTRB(x-r,y-r*1.05,x+r,y+r*1.05),-110,a,False,line(h,w))
def coeur(c,x,y,s,h='#FF5C7A',a=0):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); svg(c,'M 0 40 C -70 -10 -46 -56 -14 -46 Q -4 -42 0 -28 Q 4 -42 14 -46 C 46 -56 70 -10 0 40 Z',h,6); c.restore()
def coeurs(c,t,x,y,n=6,w=260,h=420):
    for i in range(n):
        v=(t*.45+i/n)%1; coeur(c,x+w*math.sin(i*2.4)+18*math.sin(t*3+i),y-h*v,(.55+.25*(i%3))*min(1,v*6)*(1-max(0,v-.8)*5),['#FF5C7A','#FF9DB5'][i%2],12*math.sin(t*2+i))
def confetti(c,t,n=46):
    for i in range(n):
        x=(i*173.3)%W+30*math.sin(t*2+i); y=((i*97.7)%1.0*0+(i*211)%1500+t*(260+i%5*50))%1500-60
        c.save(); c.translate(x,y); c.rotate(t*200+i*40); c.scale(1,abs(math.cos(t*5+i))*.8+.2); rr(c,-13,-8,26,16,3,['#FFD35C','#FF9DB5','#8FC1E8','#FFFFFF'][i%4],3); c.restore()
def etinc(c,x,y,t,r=200,n=8):
    for i in range(n):
        a=i*6.283/n+t*.6; k=abs(math.sin(t*4+i*1.7)); X,Y=x+math.cos(a)*r,y+math.sin(a)*r*1.2; z=24*k+4
        poly(c,[(X,Y-z),(X+z*.25,Y-z*.25),(X+z,Y),(X+z*.25,Y+z*.25),(X,Y+z),(X-z*.25,Y+z*.25),(X-z,Y),(X-z*.25,Y-z*.25)],'#FFF3B0',3)
_FB=skia.ColorFilters.Matrix([.86,.12,.04,0,.05, .08,.82,.06,0,.03, .06,.12,.62,0,0, 0,0,0,1,0])
def souvenir(c,t,f,txt=True):
    """flash-back : couleurs chaudes, bords clairs"""
    c.saveLayer(None,skia.Paint(ColorFilter=_FB)); c.save(); f(); c.restore(); c.restore()
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,860),1120,[col('#FFF3DC',0),col('#FFF3DC',0),col('#FFF3DC',235)],[0,.62,1])))
    if txt: rr(c,372,204,336,62,31,'#FFF6E6',5); text(c,'il y a 50 ans',540,248,44,'#8A5A3A',st='ital')
def flash(c,v,d=.22):
    if 0<=v<d: c.drawRect(skia.Rect.MakeWH(W,H),fill('#FFFFFF',int(235*(1-v/d))))
def porte(c,o):
    w=340*(1-.86*o); poly(c,[(370,594),(370+w,594+36*o),(370+w,1240),(370,1240)],'#3F7FC0')
    if o<.6:
        k=w/340
        for y in(640,920): poly(c,[(370+40*k,y),(370+300*k,y),(370+300*k,y+230),(370+40*k,y+230)],'#5B9BDB',5)
        ov(c,370+w*.88,930,13*k+3,14,'#FFD35C',4)
def cadre(c,plein,u=1):
    rr(c,360,300,360,440,10,'#C99A3A'); rr(c,386,326,308,388,4,'#FBF3E2',4)
    if plein:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(386,326,308,388)); photo(c,540,520,.505,0,n=2); c.restore(); c.drawRect(skia.Rect.MakeXYWH(386,326,308,388),line(OUT,4))
    rr(c,440,752,200,46,8,'#FFD35C',4); text(c,'Mariage',540,787,33,'#5A3A2E')
def bq(s=1.2): return lambda c:bouquet(c,s)
# ------------------------------------------------------------------ scenes
def s1(c,t,d):
    tm=at(0,'mariée')-.45; z=1.0+.09*(1-ease((t+.1)/.6))+.05*t/d; cam(c,z,560,1040); decor(c,'maison_jeanne')
    perso(c,592,1238,.74,'jeanne',t,look=(-.8,0),mouth='grin',L=(-120,-190+14*math.sin(t*7))); porte(c,1)
    perso(c,392,1262,.74,'papi',t,suit=True,look=(.9,0),mouth='smile',R=(104,-150),objR=bq(1.2))
    c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1440',46))
    perso(c,190,1425,.92,'garcon',t,look=(.9,-.4) if t>1.2 else(1,-.5),mouth='o',wide=1.2,blink=False,brow=1,R=(110,-190),L=(-110,-190),sueur=True)
    q=6*math.exp(-t*3)*math.sin(t*50)
    perso(c,850+q,1440,1.2,'mamie',t,look=(-1,-.35),mouth='flat' if t<1.6 else 'o',wide=1.12,brow=-1,blink=False,L=(-110,-96),R=(110,-96))
    if t>tm:
        k=pop((t-tm)/.3); c.save(); c.translate(560,610); c.scale(k,k); photo(c,0,0,.52,-5+2*math.sin(t*3)); c.rotate(-5+2*math.sin(t*3)); cercle(c,51,-60,72,(t-tm-.15)/.4,w=12); c.restore()
    else:
        k=1+.15*math.sin(t*14); c.save(); c.translate(850,760); c.scale(k,k); text(c,'!!',0,40,170,'#FF5C4D',26); c.restore()
def t1(c,t): titre(c,'MAMIE A TOUT VU !',285,1,92)
def s2(c,t,d):
    tr=at(1,'Regarde'); tu=at(1,'Une'); tc=at(1,'chignon'); u=ease((t-tr+.45)/.45)
    if u<=0:
        cam(c,1.04+.05*t,540,980); decor(c,'maison_jeanne'); porte(c,0); g=ease(t/.8)
        perso(c,790,1390,1.15,'mamie',t,look=(-.9,.3),mouth='talk',L=(lerp(-100,-190,g),-190),objL=lambda c:photo(c,-90,-70,.42,-8)); perso(c,215,1390,.95,'garcon',t,look=(1,-.2),mouth='o',wide=1.12,brow=1,R=(110,-180)); return
    decor(c,'maison_jeanne'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1440',int(170*u))); v=ease((t-tu+.45)/.8)
    z=lerp(.6,1.3,u)+1.0*v+.05*math.sin(t*1.4); c.save(); c.translate(540,lerp(960,810,u)); c.rotate(-3*(1-v)); c.scale(z,z); c.translate(20*v,-215*v); photo(c,0,0,1)
    cercle(c,-20,192,52,(t-tc+.1)/.35,w=7); c.restore()
    if u>.9 and v<.1: 
        y=1240+16*math.sin(t*9); poly(c,[(760,y-190),(820,y-190),(820,y-80),(865,y-80),(790,y),(715,y-80),(760,y-80)],'#FFE14D',7)
    if t>tc-.05: bulle(c,'un chignon !',800,480,(t-tc+.05)/.3,60,(640,700),tc='#C8433F')
def s3(c,t,d):
    t2=at(2,"C'est",1)-.12
    if t<t2:
        cam(c,1.35+.12*t,540,1000); decor(c,'maison_jeanne'); porte(c,0)
        perso(c,540,1420,1.3,'mamie',t,look=(0,-.1),mouth='talk',R=(118,-420),L=(-70,-120),blink=False); titre(c,"C'EST MOI",430,(t-.25)/.3,110); return
    v=t-t2; tf=at(2,'photo')-t2-.05
    def f():
        cam(c,1.03+.05*v,540,960); decor(c,'jardin')
        perso(c,395,1110,.80,'papi_jeune',t,mouth='grin',R=(112,-140),blink=False); perso(c,685,1110,.80,'mariee',t,mouth='grin',L=(-120,-150),R=(40,-130),objR=bq(.9),blink=False)
        perso(c,540,1610+6*math.sin(t*3),1.05,'mamie_jeune',t,dos=True,L=(-150,-400),R=(150,-400),objR=lambda c:(rr(c,-80,-70,96,80,14,'#4A4E5C'),ov(c,-6,-84,16,12,'#C8433F',4)))
    souvenir(c,t,f); flash(c,v); flash(c,v-tf,.4)
    if v>tf: titre(c,'CLIC !',610,(v-tf)/.2,110,'#FFFFFF',540)
def s4(c,t,d):
    ts=at(3,'petite')-.1; te=at(3,'Il')-.12; tc=at(3,'et')-.1
    if t<te:
        cam(c,1.05,540,960); decor(c,'maison_jeanne'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1E1440',170)); g=ease(t/te)
        c.save(); c.translate(540,850); z=2.0-.45*ease((t-ts+.3)/.5); c.scale(z,z); c.rotate(-2+2*g); c.translate(-lerp(98,20,ease((t-ts+.3)/.5)),70); photo(c,0,0,1); c.restore()
        bulle(c,'Jeanne',800,1210,(t-at(3,'Jeanne'))/.3,70,(690,1060),tc='#C8433F'); bulle(c,'son grand frère',330,1230,(t-ts)/.3,56,(400,1060)); 
    elif t<tc:
        v=t-te
        def f():
            cam(c,1.12+.08*v,540,1000); decor(c,'cuisine')
            perso(c,360,1330,1.02,'papi_jeune',t,look=(.9,.5),mouth='smile',R=(150,-200+14*math.sin(t*6)),objR=lambda c:(c.drawLine(0,0,60,-20,line(OUT,16)),c.drawLine(0,0,60,-20,line('#D7DCE4',8)),ov(c,76,-26,24,15,'#F2A65A',5)))
            perso(c,735,1330,.68,'jeanne_p',t,look=(-1,-.5),mouth='o' if math.sin(t*6)>0 else 'grin',ph=1,L=(-110,-230),R=(110,-230)); coeurs(c,t,560,900,4,200,300)
        souvenir(c,t,f); flash(c,v)
    else:
        v=t-tc
        def f():
            cam(c,1.0,540,960); decor(c,'jardin'); s=lerp(.78,1.0,v/1.4); y=lerp(1180,1330,v/1.4)
            perso(c,400,y,s,'papi_jeune',t,mouth='smile',R=(112,-140),walk=7,larmes=v>.3,look=(.4,0)); perso(c,680,y,s,'mariee',t,mouth='grin',L=(-124,-150),R=(40,-130),objR=bq(.9),walk=7,look=(-.4,0)); 
            for i in range(14): fleur(c,(i*163+30*math.sin(t+i))%W,(i*207+t*220)%1400,.8,['#FF9DB5','#FFFFFF'][i%2])
        souvenir(c,t,f); flash(c,v)
def s5(c,t,d):
    tn=at(4,'et')-.05; v=t-tn
    def f():
        if v<0:
            cam(c,1.05,540,900); decor(c,'port'); bateau(c,560+26*t,980+8*math.sin(t*2)); 
            for i in range(5): q=(t*.4+i/5)%1; ov(c,560+26*t-40-q*170,640-q*190,26+50*q,24+44*q,fill('#FFFFFF',int(210*(1-q))),0)
            perso(c,330,1390,1.0,'jeanne_p',t,look=(.9,-.5),mouth='smile',L=(-110,-110),R=(130,-290+34*math.sin(t*9)))
            rr(c,120,1290,150,110,14,'#A8663D'); rr(c,165,1268,60,26,10,skia.Paint(Alphaf=0),8)
            bulle(c,'20 000 km',760,430,(t-at(4,'bout'))/.3,64,(640,620))
        else:
            cam(c,1.25+.08*v,540,1050); decor(c,'port'); bateau(c,620,980+8*math.sin(t*2))
            def bourse(c): c.save(); c.rotate(180+8*math.sin(t*8)); svg(c,'M -50 -40 Q -80 50 0 60 Q 80 50 50 -40 Z','#C8433F'); c.drawLine(-52,-40,52,-40,line('#FFD35C',14)); c.restore()
            perso(c,540,1390,1.15,'jeanne_p',t,look=(.6,.5),mouth='sad',brow=1,L=(-90,-110),R=(205,-120),objR=bourse,larmes=v>.6)
            q=v*1.4; x=850+50*math.sin(q*3); y=1080-150*q
            for e in(-1,1): ov(c,x+e*17,y,18,10+12*abs(math.sin(t*22)),'#E9D8B8',4)
            ov(c,x,y,6,16,'#7A5A62',3); titre(c,'0 F',430,(v-.35)/.3,130,'#FFFFFF')
    souvenir(c,t,f); flash(c,v) if v>0 else flash(c,t)
def bocal(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-100,-230,200,230,36,fill('#DDF1FA',255)); random.seed(2)
    for i in range(34): ov(c,-68+(i%6)*27+random.uniform(-6,6),-22-(i//6)*26,19,13,'#FFD35C',4)
    for i in range(3): c.save(); c.translate(-40+i*42,-186); c.rotate(-16+i*16); rr(c,-34,-20,68,40,4,'#8FC98A',4); c.restore()
    rr(c,-108,-256,216,40,12,'#C8433F'); rr(c,-92,-132,184,70,8,'#FFFDF8',4); text(c,'Notre',0,-104,27,'#5A3A2E'); text(c,'mariage',0,-74,30,'#C8433F'); coeur(c,74,-128,.34); c.restore()
def s6(c,t,d):
    tg=at(5,'tout')-.2; g=ease((t-tg)/.7)
    def f():
        cam(c,1.08+.07*t/d,540,1000); decor(c,'cuisine'); c.drawCircle(540,560,520,radial(540,560,520,'#FFE9A8',90))
        perso(c,170,1320,.9,'papi_jeune',t,look=(.9,.3),mouth='smile',R=(150,-140)); perso(c,455,1320,.9,'mamie_jeune',t,look=(.9,.2),mouth='grin' if t>1.4 else 'smile',ph=1,R=(110,-130))
        perso(c,885,1320,.9,'jeanne_p',t,look=(-1,.2),mouth='o' if g<.8 else 'grin',wide=1.15,brow=1,larmes=g>.5,L=(-90,-200),R=(60,-200),blink=False)
        rr(c,-40,1200,1160,420,30,'#F6EBDD')
        for i in range(12): c.drawLine(-20+i*100,1206,-20+i*100,1610,line('#E58B84',18,130))
        bocal(c,lerp(320,690,g),1400,.95,t); 
        if g>.3: coeurs(c,t,540,800,6,300,260)
    souvenir(c,t,f)
def s7(c,t,d):
    te=at(6,'Elle'); to=at(6,'On')-.1; u=ease((t-te+.2)/.5); w=ease((t-to+.1)/.5)
    cam(c,1.0+.5*u-.36*w,540,lerp(lerp(820,560,u),900,w)); decor(c,'salon'); cadre(c,False)
    if u>.5 and w<.5: text(c,'?',540,600+6*math.sin(t*4),190,'#D9C7A0')
    perso(c,290,1370,1.0,'mamie',t,look=(.8,-.6) if t<to else(.1,.3),mouth='talk' if t<to else 'sad',brow=1,R=(60,-150),L=(-20,-140),larmes=t>to+.5)
    perso(c,800,1375,.88,'garcon',t,look=(-.4,-.8) if t<to else(-1,-.1),mouth='o' if t>to else 'smallo',wide=1.2 if t>to else 1.05,brow=1,ph=2,blink=False)
    if t>to: titre(c,'JAMAIS\nMARIÉS ?!',360,(t-to-.15)/.3,120)
def s8(c,t,d):
    tm=at(7,'Mamie')-.15; tp=at(7,'pousse')-.05
    if t<tm:
        cam(c,1.15+.1*t/tm,540,1010); decor(c,'maison_jeanne'); porte(c,0)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(852,702,146,206)); c.drawRect(skia.Rect.MakeXYWH(852,702,146,206),fill('#FFE9A8')); perso(c,925+30*math.sin(t*2.5),985,.44,'papi',t,suit=True,look=(math.sin(t*5),0),mouth='o',ombre=False,blink=False,sueur=True); c.restore(); c.drawRect(skia.Rect.MakeXYWH(852,702,146,206),line(OUT,5))
        perso(c,440,1420,1.12,'garcon',t,look=(.9,-.8),mouth='talk',brow=1,R=(100,-250),wide=1.08)
        for q,(x,y) in enumerate(((200,680),(560,560),(690,800))): k=pop((t-.7-q*.2)/.3); c.save(); c.translate(x,y); c.scale(k,k); c.rotate(12*math.sin(t*4+q)); text(c,'?',0,40,140,'#FFE14D',24); c.restore()
        return
    v=t-tm; g=ease(v/(tp-tm)); o=ease((t-tp-.12)/.3); jit=12*math.exp(-6*max(0,t-tp-.12))*math.sin(t*70) if t>tp+.12 else 0
    if t<tp-.35 and v<.95:   # gros plan : poings serres
        cam(c,1.0,540,960); decor(c,'maison_jeanne'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#5A1420',70))
        perso(c,540,1500,1.62,'mamie',t,look=(0,-.1),mouth='flat',brow=-1,blink=False,L=(-122,-170+5*math.sin(t*40)),R=(122,-170+5*math.sin(t*40)))
        for i in range(12): a=i*.5236+t; c.drawLine(540+math.cos(a)*420,860+math.sin(a)*420,540+math.cos(a)*700,860+math.sin(a)*700,line('#FFE14D',12,170))
        return
    c.translate(jit,0); cam(c,1.06+.12*o,540,1000); decor(c,'maison_jeanne'); porte(c,o)
    if o>0: c.drawCircle(560,920,700*o,radial(560,920,700*o+1,'#FFF3C9',220))
    perso(c,150,1420,.85,'garcon',t,look=(1,-.4),mouth='o',wide=1.15,brow=1)
    perso(c,lerp(640,560,g),lerp(1480,1370,g),lerp(1.25,1.02,g),'mamie',t,dos=True,walk=9 if g<1 else 0,L=(-96,-98) if t<tp-.1 else(-110,-250),R=(96,-98) if t<tp-.1 else(110,-250))
    if t>tp+.12: titre(c,'BAM !',430,(t-tp-.12)/.2,130)
def s9(c,t,d):
    tc=at(8,'cinquante')-.2; tr=at(8,'Et')-.1; tl=at(8,'la',0) if False else at(8,'robe')-.35; u=ease((t-tr+.1)/.9); g=ease((t-.9)/.8)
    c.save(); cam(c,1.12+.28*u,lerp(480,770,u),lerp(1010,930,u)); decor(c,'atelier')
    v=ease((t-tl)/.4)
    if v>0:
        for i in range(10): a=i*.628+t*.35; poly(c,[(800,960),(800+math.cos(a)*900,960+math.sin(a)*900),(800+math.cos(a+.24)*900,960+math.sin(a+.24)*900)],fill('#FFF6C9',int(120*v)),0)
    mannequin(c,800,1290,1.22)
    if v<1: c.save(); c.translate(0,-0); svg(c,'M 590 1300 L 640 760 Q 800 700 960 760 L 1010 1300 Q 800 1350 590 1300 Z',fill('#B9A0C8',int(255*(1-v)))) if v==0 else svg(c,f'M 590 {1300-900*v} L 640 {760-900*v} Q 800 {700-900*v} 960 {760-900*v} L 1010 {1300-900*v} Q 800 {1350-900*v} 590 {1300-900*v} Z','#B9A0C8'); c.restore()
    if v>.5: etinc(c,800,990,t,270)
    a1=1-u
    perso(c,lerp(150,300,g)-500*u,1400,1.0,'mamie',t,look=(1,0),mouth='o' if g<.6 else 'grin',wide=1.18,brow=1,blink=False,R=(110,-200),L=(-60,-200) if g<.6 else(60,-230),larmes=g>.8,walk=8 if .02<g<.9 else 0)
    perso(c,lerp(640,560,g)-620*u,1400,1.0,'jeanne',t,look=(-1,0),mouth='grin',L=(-140,-240) if g<.6 else(-150,-190),R=(140,-240+14*math.sin(t*8)) if g<.6 else(-60,-240),larmes=g>.8,ph=1)
    if g>.7: coeurs(c,t,430-500*u,900,6,220,360)
    c.restore()
    if t<tr: bulle(c,'Jeanne ?!',290,560,(t-.3)/.3,72,(330,800))
def s10(c,t,d):
    tt=at(9,'à')-.05; u=ease((t-tt)/.5); cam(c,1.04+.08*t/d,560,1000); decor(c,'atelier')
    mannequin(c,285,1370,1.2)
    k=ease((t-at(9,'recousue'))/.5)
    if k>0: svg(c,'M 180 1040 Q 285 1075 390 1040',None,16); svg(c,'M 180 1040 Q 285 1075 390 1040',None,9,'#FFE14D')
    # miroir
    c.drawLine(640,1430,690,1200,line(OUT,30)); c.drawLine(990,1430,940,1200,line(OUT,30)); c.drawLine(640,1430,690,1200,line('#C99A3A',18)); c.drawLine(990,1430,940,1200,line('#C99A3A',18))
    ov(c,815,960,235,400,'#C99A3A'); c.save(); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(605,585,1025,1335)); c.clipPath(p,True); c.drawPaint(grad(560,1340,['#DDF1FA','#F9E3D5']))
    perso(c,815,1300,1.12,'mamie',t,look=(0,.1),mouth='o',wide=1.15,blink=False,ombre=False,L=(-60,-200),R=(60,-200))
    if u>0:
        c.save(); q=skia.Path(); q.addCircle(815,1000,520*u); c.clipPath(q,True); c.drawPaint(grad(560,1340,['#FFF6E6','#F9D3C5'])); perso(c,815,1300,1.12,'mamie',t,look=(0,0),mouth='grin',robe=True,blink=False,ombre=False,L=(-60,-160),R=(60,-160),larmes=False); c.restore()
    svg(c,'M 660 760 Q 690 680 750 640',None,14,'#FFFFFF'); c.restore(); ov(c,815,960,211,376,skia.Paint(Alphaf=0),5)
    if u>.2: etinc(c,815,960,t,300,10)
    if k>0 and u<=0: bulle(c,'recousue !',330,640,k,58,(300,880))
def boite(c,o=1):
    c.translate(0,-48); rr(c,-34,-6,68,40,8,'#C8433F',5); (poly(c,[(-34,-6),(34,-6),(30,-50),(-30,-50)],'#A83430',5),c.drawCircle(0,-22,15,line(OUT,12)),c.drawCircle(0,-22,15,line('#FFD35C',7)),ov(c,0,-40,9,8,'#BFE3F5',4)) if o else None
def s11(c,t,d):
    tb=at(10,"C'était"); tg=at(10,'genou')-.35; g=ease((t-tg)/.45); r=ease((t-.4)/.8); cam(c,1.38-.28*g+.04*t/d,lerp(470,540,g),lerp(1080,1010,g)); decor(c,'atelier'); mannequin(c,985,1290,.95)
    perso(c,390,1400-26*math.sin(g*math.pi),1.08,'papi',t,suit=True,genou=g>.5,look=(.2*math.sin(t*4),.4) if g<.4 else(1,-.6),mouth='smallo' if t<tb else('talk' if t<tg-.3 else 'smile'),rouge=r*(1-.45*g),brow=1,sueur=t<tg,L=(-70,-150) if g<.4 else(-96,-98),R=(70,-150) if g<.4 else(210,-185),objR=None if g<.4 else boite,blink=None)
    if r>.4 and g<.2:
        for i in(-1,1): q=(t*1.6)%1; ov(c,390+i*(190+60*q),1000-60*q,(18+20*q),(16+18*q),fill('#FFFFFF',int(220*(1-q))),0)
    perso(c,840,1410,1.02,'mamie',t,look=(-1,.1 if g<.5 else .5),mouth='flat' if g<.5 else 'o',wide=1.0+.2*g,brow=1,L=(-60,-120) if g<.5 else(-50,-215),R=(60,-120) if g<.5 else(50,-215),blink=False if g>.3 else None)
    if tb<t<tg: bulle(c,"C'était une\nsurprise...",620,705,(t-tb)/.3,50,(440,830))
def s12(c,t,d):
    tu=at(11,'Tu')-.1; u=ease((t-tu)/.4)
    if t<tu:
        cam(c,1.5+.1*t,420,1090); decor(c,'atelier'); perso(c,420,1400,1.08,'papi',t,suit=True,genou=True,look=(.8,-.6),mouth='talk',brow=1,rouge=.4,L=(-96,-98),R=(210,-185),objR=boite,larmes=True)
        titre(c,'50 ANS\nDE RETARD',310,(t-.4)/.3,100); return
    c.save(); cam(c,1.12+.12*(t-tu),540,1020); decor(c,'atelier'); mannequin(c,985,1290,.95); perso(c,350,1410,1.08,'papi',t,suit=True,genou=True,look=(1,-.6),mouth='smile',rouge=.35,L=(-96,-98),R=(215,-190),objR=boite); etinc(c,582,1140,t,75,5)
    perso(c,775,1410,1.05,'mamie',t,look=(-1,.4),mouth='o',wide=1.25,blink=False,brow=1,L=(-52,-216),R=(52,-216),larmes=t>tu+.8); coeurs(c,t,560,900,5,300,300); c.restore()
    bulle(c,"Tu veux m'épouser ?",500,560,(t-tu)/.3,66,(380,850))
def s13(c,t,d):
    td=at(12,'dit')-.1; g=ease((t-td+.1)/.45); cam(c,1.12-.06*g,540,1010); decor(c,'atelier'); mannequin(c,985,1290,.95)
    j=abs(math.sin(t*7))*26*g
    perso(c,lerp(-250,140,g),1330-j,.72,'garcon',t,look=(.8,.1),mouth='grin',L=(-130,-300),R=(130,-300),ph=1); perso(c,lerp(1330,945,g),1345-abs(math.sin(t*7+1))*20*g,.76,'jeanne',t,look=(-.8,.1),mouth='grin',L=(-130,-290),R=(130,-290),larmes=True)
    if g<.5:
        perso(c,350,1410,1.08,'papi',t,suit=True,genou=True,look=(1,-.6),mouth='smile',R=(210,-185),objR=boite,rouge=.3); perso(c,770,1410,1.05,'mamie',t,look=(-.9,.4),mouth='talk',brow=-1,L=(-120,-250+20*math.sin(t*9)),R=(92,-150),larmes=True)
        bulle(c,'Tu en as mis,\ndu temps !',600,560,(t-.3)/.3,64,(730,800))
    else:
        w=2.5*math.sin(t*5)
        perso(c,425,1410,1.1,'papi',t,suit=True,look=(.7,0),mouth='grin',R=(150,-170),larmes=True,tilt=5+w,blink=False); perso(c,665,1410,1.1,'mamie',t,look=(-.7,0),mouth='grin',L=(-150,-200),R=(-70,-150),larmes=True,tilt=-5+w,blink=False)
        coeurs(c,t,540,860,9,380,460); confetti(c,t); titre(c,'OUI !',385,(t-td-.1)/.3,170,'#FF7F9C')
def s14(c,t,d):
    to=at(13,'Et')-.1; tp=at(13,'pompon')-.1; tm=at(13,"c'est"); u=ease((t-to+.2)/.7); a=ease((t-.3)/1.3)
    c.save(); decor(c,'salon') if False else None
    z=1.0+.45*a; c.save(); cam(c,z,540,lerp(860,600,a)); decor(c,'salon'); coeurs(c,t,540,900,5,330,260); cadre(c,True)
    if a<.98: perso(c,190,1400,.95,'papi',t,look=(.7,-.9),mouth='smile',R=(110,-200)); perso(c,880,1400,.95,'mamie',t,look=(-.7,-.9),mouth='smile',ph=1)
    c.restore(); c.restore()
    if u>0:
        c.drawRect(skia.Rect.MakeWH(W,H),fill('#2A1A4A',int(150*u))); v=ease((t-to-.35)/.8); y=lerp(1700,0,u)
        z=1.28+1.0*v; c.save(); c.translate(540,810+y); c.rotate(3*(1-v)+math.sin(t*2)*.6); c.scale(z,z); c.translate(20*v,-215*v); photo(c,0,0,1,n=2); cercle(c,-20,186,42,(t-tp)/.35,w=7); c.restore()
    if t>tm-.15:
        k=ease((t-tm+.15)/.3); perso(c,lerp(1350,835,k),1400,.95,'garcon',t,look=(-.2,0),mouth='grin',R=(120,-300+26*math.sin(t*12)),L=(-90,-150),blink=False); titre(c,"C'EST MOI !",1330,(t-tm)/.25,96,x=370)
def s15(c,t,d):
    cam(c,1.06+.04*t/d,540,960); decor(c,'salon'); 
    coeurs(c,t,540,900,6,440,420); c.save(); c.translate(0,170); cadre(c,True); c.restore()
    perso(c,175,1390,.88,'papi',t,look=(.3,0),mouth='grin',L=(-120,-250+26*math.sin(t*9)),blink=False); perso(c,905,1390,.88,'mamie',t,look=(-.3,0),mouth='grin',R=(120,-250-26*math.sin(t*9)),ph=1,blink=False)
    perso(c,540,1420,.98,'garcon',t,look=(0,0),mouth='talk' if t<1.6 else 'grin',L=(-130,-180),R=(130,-180),objR=lambda c:coeur(c,20,-40,1.0+.12*math.sin(t*9)),blink=False)
    titre(c,'À QUI TU\nDONNERAIS TOUT ?',290,(t+.1)/.3,92)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15]
def dessine(c,i,t):
    c.clear(0xFF000000); c.save(); SC[i](c,t,SD[i]); c.restore()
    if i==0: t1(c,t)
    finition(c,MO[i],t,ETIQ)
def rendu(i):
    n=round(SD[i]*30); f=f'{TR}/s{i+1:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf',os.environ.get('CRF','22'),'-preset','medium','-pix_fmt','yuv420p',f],stdin=subprocess.PIPE)
    s=skia.Surface(W,H); c=s.getCanvas()
    for k in range(n):
        dessine(c,i,k/30); p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait()==0; return i
def musique(tot):
    """guitare : la mineur, puis do majeur des que la robe apparait"""
    sr=44100; n=int(tot*sr); x=np.zeros(n); bpm=.62
    mi=[(57,60,64),(53,57,60),(50,53,57),(52,56,59)]; ma=[(60,64,67),(55,59,62),(57,60,64),(53,57,60)]
    k=0; T=0; bas=ST[8]
    while T<tot:
        a=(ma if T>=bas else mi)[(k//8)%4]; nn=[a[0],a[2],a[1]+12,a[2],a[0]+12,a[2],a[1]+12,a[2]][k%8]+12; l=[(nn,.5,.9)]
        if k%8==0: l.append((a[0]-12,.8,2.4))
        if T>=ST[11] and k%4==0: l+= [(a[1]+24,.32,1.6),(a[2]+12,.3,1.6)]
        for note,am,dc in l:
            i=int(T*sr); L=min(n-i,int(sr*dc*2.2))
            if L>0: q=np.arange(L)/sr; f=440*2**((note-69)/12); x[i:i+L]+=am*np.exp(-q/dc*2.2)*np.minimum(1,q/.012)*(np.sin(2*np.pi*f*q)+.25*np.sin(4*np.pi*f*q)+.08*np.sin(6*np.pi*f*q))
        T+=bpm/2; k+=1
    return x/np.abs(x).max()*.2
def audio():
    import scipy.signal as ss
    tot=sum(SD); sr=44100; m_=musique(tot); v=np.zeros(len(m_)+sr)
    for i in range(len(LIG)):
        w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; a=ss.resample_poly(a,sr,w.getframerate()); p=int((ST[i]+DEB[i])*sr); v[p:p+len(a)]+=a
    v=v[:len(m_)]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(sr//3)/(sr//3),'same'); m_*=1-.62*np.clip(env*2,0,1)
    def bruit(T,f):
        i=int(T*sr)
        if 0<=i<len(m_)-len(f): m_[i:i+len(f)]+=f
    q=np.arange(int(.5*sr))/sr; rng=np.random.default_rng(1)
    bruit(0,.35*np.sin(2*np.pi*62*q)*np.exp(-q*8))
    bruit(ST[2]+at(2,'photo')-.17,.22*rng.standard_normal(len(q))*np.exp(-q*45))                     # declic
    bruit(ST[7]+at(7,'pousse')+.07,.5*np.sin(2*np.pi*58*q)*np.exp(-q*9)+.08*rng.standard_normal(len(q))*np.exp(-q*30))
    for j,f in enumerate((1047,1319,1568,2093)): bruit(ST[8]+at(8,'robe')-.3+j*.08,.09*np.sin(2*np.pi*f*q)*np.exp(-q*8)); bruit(ST[12]+at(12,'dit')+j*.08,.09*np.sin(2*np.pi*f*q)*np.exp(-q*8))
    m_[-2*sr:]*=np.linspace(1,0,2*sr); y=np.clip(v*.95+m_,-.98,.98)
    w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
if __name__=='__main__':
    print('duree',sum(SD))
    if MODE=='image':
        s=skia.Surface(W,H); c=s.getCanvas(); n=6; lst=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(len(SC)); pl=skia.Surface(324*n,576*len(lst)); pc=pl.getCanvas()
        for a,i in enumerate(lst):
            for k in range(n):
                dessine(c,i,(SD[i]-.05)*k/(n-1)); pc.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(k*324,a*576,324,576),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        pl.makeImageSnapshot().save(f'{TR}/planche{lst[0]}.png')
    else:
        with Pool(2) as p: print(p.map(rendu,range(len(SC)),chunksize=1))
        audio(); open(f'{TR}/l.txt','w').write(''.join(f"file 's{i+1:02d}.mp4'\n" for i in range(len(SC))))
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','0','-i',f'{TR}/l.txt','-c','copy',f'{TR}/muet.mp4'],check=True)
        subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',f'{TR}/muet.mp4','-i',f'{TR}/son.wav','-c:v','copy','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',f'{TR}/final.mp4'],check=True)
