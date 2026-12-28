"""Usage : python3 chanson.py <voix> <travail> image|video [scenes]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from moteur import *
from gens import *
from lieux import *
VOIX,TR,MODE=sys.argv[1],sys.argv[2],sys.argv[3]
ETIQ="L'HISTOIRE D'UNE CHANSON"
# (silence de tete brut, tempo, mots avec debut brut en ms, silences mesures dans le clip : fins)
B=[(.158,1.14,"Au 200|Japon 300|quand 1190|cette 1290|chanson 1400|passe 1750|tout 2400|le 2500|monde 2600|s'en 2830|va_! 3100",[.906,2.119]),
(.095,1.09,"Elle 100|annonce 200|que 500|le 600|magasin 700|ferme 1200|Et 2200|nous 2300|on 3000|la 3130|chante 3300|dans 3600|les 3700|bras 3800|de 4000|nos 4100|amis 4300",[1.936,2.669]),
(.07,1.09,"Ce 100|n'est 200|qu'un 400|au 600|revoir 720|Sauf 1500|que 1800|la 2100|vraie 2200|chanson... 2500|ne 3400|parle 3500|pas 3800|du 4000|tout 4200|d'au 4400|revoir_! 4600",[1.306,3.052]),
(.118,1.09,"Écosse 100|1788 900|Un 2500|poète 2700|raconte 3150|qu'il 3600|a 3730|entendu 3820|chanter 4300|un 4700|vieil 4800|homme 5120",[.729,2.208]),
(.136,1.09,"Cet 200|air 400|n'a 600|jamais 800|été 1100|imprimé_! 1300|Alors 2300|vite 3680|il 3800|attrape 3880|sa 4120|plume 4240|et 4850|il 4980|note 5080|tout_! 5440",[2.130,3.292,4.352,4.895]),
(.08,1.09,"Et 100|ça 200|raconte 400|quoi_? 700|Deux 1300|enfants 1550|qui 1950|jouent 2100|dans 2300|la 2400|rivière 2520|Les 3400|meilleurs 3560|amis 4000|du 4200|monde 4300",[1.136,3.058]),
(.097,1.09,"Et 100|puis 250|ils 900|grandissent 1050|Et 2150|un 2280|jour 2400|entre 3100|eux 3420|il 3820|y 3900|a 3980|toute 4080|la 4330|mer 4430",[.735,1.881,2.762,3.417]),
(.097,1.09,"Des 100|années 260|plus 480|tard 660|l'un 1250|des 1450|deux 1560|revient 1780|et 2420|il 2560|dit 2700|Donne-moi 4040|ta 4300|main 4430|mon 4930|vieil 5060|ami 5330",[2.131,3.615,4.434]),
(.095,1.09,"Ce 100|n'est 200|pas 400|un 520|adieu 680|Ce 1460|sont... 1600|des 2250|retrouvailles_! 2400",[1.253,1.977]),
(0,1.0,"Alors 60|d'où 420|vient 600|cet 800|au 980|revoir_? 1130|D'un 2556|prêtre 2720|français 3040|en 3560|1920 3700|pour 4800|les 4950|scouts 5040",[2.556,4.799]),
(.099,1.09,"Au 100|Japon 230|elle 880|parle 1050|de 1330|lucioles 1450|Et 2520|en 2640|Corée 2800|son 3500|air 3720|a 3950|même 4030|servi 4220|d'hymne 4580|national_! 4960",[.708,2.217]),
(.141,1.09,"Puis 200|en 800|1929 960|à 2240|New 2330|York 2500|un 3170|orchestre 3270|la 3740|joue 3860|à 4090|minuit 4200|à 5130|la 5230|radio 5330|Et 6390|ça 6480|devient 6600|LA 6900|chanson 7050|du 7380|Nouvel 7480|An_! 7780",[.648,1.920,2.776,4.581,5.739]),
(.114,1.09,"Alors 100|cette 360|année 560|à 1220|minuit 1330|ne 2080|dis 2200|pas 2340|au 2500|revoir 2620|Appelle 3320|ton 3620|vieil 3800|ami 4030",[1.014,1.808,2.945]),
(0,1.0,"Et 90|toi 230|tu 825|appellerais 930|qui_? 1290",[.825])]
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N=len(B); CD=[clipdur(i) for i in range(N)]
DEB=[.05]+[.15]*(N-1); QUE=[.28]*(N-1)+[1.25]
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N)]; ST=[sum(SD[:i]) for i in range(N+1)]
def cale(i):
    ld,tp,s,pa=B[i]; ws=[z.rsplit(' ',1) for z in s.split('|')]; d=np.array([max(0,(float(b)/1000-ld)/tp) for a,b in ws])
    ax,ay=[0,CD[i]],[0,CD[i]]
    for e in pa:
        k=int(np.argmin(abs(d-e))); 
        if abs(d[k]-e)<.4 and d[k] not in ax: ax.append(d[k]); ay.append(e)
    o=np.argsort(ax); d=np.interp(d,np.array(ax)[o],np.array(ay)[o]); r=[]
    for j,(a,b) in enumerate(ws): r.append([DEB[i]+d[j],DEB[i]+(d[j+1] if j+1<len(ws) else CD[i]+.25),a.replace('_',' ')])
    return r
MO=[cale(i) for i in range(N)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]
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
# les deux amis, reconnaissables a tout age : A = beret vert ; B = casquette bleue
def A(c,x,y,s,t,age,**k):
    d=dict(top='#5E9B4C',bas='#7A5A48',hair='court',hc='#C4653F',hat='tam',hatc=('#4F8A5B','#D9C04A'))
    if age==2: d.update(hair='cotes',hc='#F4F1EC',barbe='barbe')
    if age==1: d.update(barbe='moustache',bc='#C4653F')
    d.update(k); g(c,x,y,s,t,**d)
def Bb(c,x,y,s,t,age,**k):
    d=dict(top='#FFFFFF',raye='#4C8FC9',bas='#33466F',hair='court',hc='#4A3328',hat='casq',hatc=('#3F7FC0','#2B4F86'),ph=1.3)
    if age==2: d.update(hair='cotes',hc='#F4F1EC',barbe='moustache',bc='#F4F1EC',lun='#4A4E5C')
    d.update(k); g(c,x,y,s,t,**d)
POETE=dict(top='#33466F',gilet='#C8604A',cravate='#FFFFFF',bas='#D8C39A',hair='catogan',hc='#4A3328',pieds='#3A2A35')
VIEUX=dict(top='#8A6B4E',bas='#5A4A42',hair='cotes',hc='#F4F1EC',barbe='barbe',hat='tam',hatc=('#7A5A8C','#D9C04A'),pieds='#4A3328')
def plume(c,a=20,s=1):
    c.save(); c.rotate(a); c.scale(s,s); svg(c,'M 0 0 L 10 -40 Q 70 -110 40 -250 Q -30 -190 -26 -90 L -4 -38 Z','#FFFDF8',5); c.drawLine(2,-10,26,-200,line('#B9B7C2',5)); svg(c,'M 0 0 L 9 -30 L -5 -30 Z','#4A3328',0); c.restore()
def parchemin(c,u,t,mots=True):
    rr(c,-360,-440,720,900,20,'#F6E4BC',7); [c.drawCircle(x,y,r,fill('#D9BE8C',70)) for x,y,r in((-260,-330,60),(240,300,80),(280,-200,34))]
    pos=[]
    for j in range(4):
        y0=-300+j*200
        for i in range(5): c.drawLine(-310,y0+i*22,310,y0+i*22,line('#8A6B4E',3,170))
        for i in range(6): pos.append((-250+i*100,y0+[66,44,44,22,44,0,22,-6,22,44,66,44][(i+j*5)%12]+8,i%4==3))
    n=u*len(pos)
    for i,(x,y,b) in enumerate(pos):
        k=pop((n-i)/1.2)
        if k>0: note(c,x,y,.62*k,'#3B2A2E',1 if b else 0,0,3)
    k=min(len(pos)-1,max(0,int(n))); return pos[k]
# ------------------------------------------------------------------ scenes
def s1(c,t,d):
    q=5*math.sin(t*26)*max(0,1-t*1.6); c.translate(q,0); cam(c,1.0+.05*t/d,540,900); decor(c,'magasin')
    haut_parleur(c,540,528,.92+.05*math.sin(t*9),t)
    g(c,945,1200,.70,t,top='#33466F',bas='#28375A',hair='raide',hc='#2B2430',cravate='#C8433F',look=(-.5,.3),mouth='smile',L=(-150,-250+16*math.sin(t*10)),blink=False)
    v=[(300,1235,.72,dict(top='#8FCB8A',hair='long',hc='#3A2A35',cils=True,jupe='#5A6B8C'),330),(640,1215,.66,dict(top='#FFD35C',hair='frange',hc='#2B2430'),300),
       (80,1400,1.02,dict(top='#E98B7B',hair='raide',hc='#2B2430',lun='#4A4E5C'),270),(550,1412,1.10,dict(top='#8FC1E8',hair='couettes',hc='#3A2A35',cils=True,jupe='#C9A0DC'),270),(1020,1395,.98,dict(top='#9A62B8',hair='cotes',hc='#D8D6DE',barbe='moustache',bc='#D8D6DE'),270)]
    for i,(x,y,s,k,sp) in enumerate(v):
        X=(x+t*sp+220)%1410-220; b=70*math.sin(t*15+i)
        def sac(c,h=['#F6A623','#FF9DB5','#8FCB8A','#FFFFFF','#FFD35C'][i]): rr(c,-40,-4,80,86,8,h,5); c.drawArc(skia.Rect.MakeLTRB(-22,-32,22,18),180,180,False,line(OUT,7))
        g(c,X,y,s,t,walk=15,ph=i,look=(.8,0) if i!=3 else (.1,-.2),mouth='o',wide=1.22,brow=1,blink=False,L=(-126,-210+b),R=(126,-210-b),objR=sac if i in(1,2,4) else None,objL=sac if i in(0,) else None,sueur=True,tilt=7,**k)
    notes(c,t+.4,540,640,7,420,330,.9)
def t1(c,t): titre(c,'TOUT LE MONDE\nDEHORS !',290,1,94)
def s2(c,t,d):
    t2=at(1,'Et')-.12
    if t<t2:
        cam(c,1.05+.06*t,540,930); decor(c,'devanture'); u=ease((t-.1)/1.15); y=560+640*u
        g(c,380,1228,.62,t,top='#33466F',hair='raide',hc='#2B2430',cravate='#C8433F',mouth='smile',tilt=8*math.sin(t*5),ombre=False)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(150,560,780,672)); rr(c,150,y-700,780,700,4,'#9AA3B8',6)
        for i in range(13): c.drawLine(150,y-22-i*52,930,y-22-i*52,line('#6A7288',6))
        rr(c,350,y-560,380,250,14,'#FFFFFF',6); jp(c,'閉店',540,y-444,108,'#C8433F'); text(c,'FERMÉ',540,y-344,76,'#C8433F'); c.restore(); rr(c,140,540,800,34,8,'#6A7288',6)
        g(c,lerp(640,900,ease(t/1.6)),1400,1.0,t,top='#E98B7B',hair='raide',hc='#2B2430',lun='#4A4E5C',walk=13,look=(-.7,-.3),mouth='o',wide=1.15,brow=1,blink=False,L=(-120,-200),R=(120,-200)); g(c,250,1410,1.02,t,top='#8FC1E8',hair='couettes',hc='#3A2A35',cils=True,jupe='#C9A0DC',look=(.6,-.6),mouth='o',wide=1.1,blink=False)
        return
    v=t-t2; w=3.2*math.sin(v*3.4); cam(c,1.0+.03*v/2.4,540,960); decor(c,'salon_nuit'); horloge(c,540,440,118,60)
    c.drawCircle(540,760,700,radial(540,760,700,'#FFE9A8',90)); confetti(c,t,30)
    # bras croises, main dans la main
    X=[172,417,662,908]; Y=1400; pr=['papi','garcon','mamie','jeanne']; Z=[.98,.90,.98,.96]
    for i in range(4):
        s=Z[i]; perso(c,X[i],Y,s,pr[i],t,mouth='talk' if (i+int(t*3))%2 else 'grin',look=(.5*math.sin(t*2+i),0),ph=i,tilt=w,L=(118/s,-120),R=(-118/s,-120),blink=False if i==1 else None)
    notes(c,t,540,820,7,430,360,.8); flash(c,v)
def s3(c,t,d):
    decor(c,'nuit_titre'); ts=at(2,'Sauf'); tn=at(2,'ne'); tr=at(2,"d'au")-.05
    notes(c,t,540,1000,7,460,700,.75,.3,('#FFFFFF','#FFD35C'))
    k=1+.02*math.sin(t*3); c.save(); c.translate(540,400); c.scale(k,k); c.rotate(-2)
    a=pop((t-.1)/.3); b=pop((t-at(2,'au')+.05)/.3); c.save(); c.scale(a,a); text(c,"Ce n'est qu'un",0,0,112,'#FFFFFF',24,mx=900); c.restore()
    dx=9*math.sin(t*46) if tr<t<tr+.4 else 0
    if b>0: c.save(); c.translate(dx,160); c.scale(b,b); text(c,'au revoir',0,0,160,'#FF9DB5',26,mx=900); c.restore()
    croix(c,-440,150,440,70,(t-tr)/.28,34); c.restore()
    e=t>ts
    perso(c,540,1405,1.12 if not e else 1.12+.06*pop((t-ts)/.3),'garcon',t,look=(0,-.5) if e else(.4*math.sin(t*3),-.2),mouth=('o' if t>tn else 'flat') if e else 'grin',wide=1.18 if e else 1,brow=1 if e else 0,blink=False,tilt=0 if e else 5*math.sin(t*6),L=(-120,-250) if t>tr else None,R=(120,-250) if t>tr else None)
    if ts<t<tr: bulle(c,'Sauf que...',860,770,(t-ts)/.25,54,(700,930))
    if t>tr+.1: titre(c,'FAUX !',722,(t-tr-.1)/.25,112,'#FFE14D',540,-5)
def s4(c,t,d):
    tu=at(3,'Un')-.12; te=at(3,'entendu')-.1
    if t<tu:
        cam(c,1.02+.05*t,540,960); decor(c,'collines'); c.drawRect(skia.Rect.MakeLTRB(0,1040,W,H),grad(1040,H,['#7FB069','#4F7F48'])); c.drawLine(0,1040,W,1040,line(OUT,5))
        rr(c,610,900,300,250,6,'#E9DCC2'); poly(c,[(570,910),(660,770),(860,770),(950,910)],'#B08A4E'); rr(c,720,1010,80,140,8,'#6E4634',5); rr(c,640,950,54,54,6,'#FFE28A',5); rr(c,826,950,54,54,6,'#FFE28A',5); rr(c,820,700,44,90,4,'#8E8B99',5)
        for i in range(3): q=(t*.5+i/3)%1; ov(c,842+40*q,690-150*q,20+30*q,18+24*q,fill('#FFFFFF',int(200*(1-q))),0)
        for x,y,s in((220,1230,1.0),(420,1320,1.25),(880,1330,1.1)):   # moutons
            b=abs(math.sin(t*5+x))*8; [rr(c,x+q*s,y-10-b*0,12*s,44*s,4,'#3A2A35',0) for q in(-40,-14,20,44)]; [ov(c,x+a*s,y-30*s-b+e*s,34*s,30*s,'#FFFDF8',5) for a,e in((-46,0),(-14,-20),(22,-16),(50,2),(0,8))]; ov(c,x-74*s,y-40*s-b,26*s,24*s,'#3A2A35',5); ov(c,x-82*s,y-44*s-b,6*s,6*s,'#FFFFFF',0)
        titre(c,'ÉCOSSE',360,(t-.05)/.3,150,'#FFFFFF'); titre(c,'1788',540,(t-at(3,'1788'))/.3,190); return
    v=t-tu; e=ease((t-te)/.4); cam(c,1.05+.10*ease(v/2.6),560,960); decor(c,'taverne'); feu(c,830,1190,1.0,t)
    notes(c,t,760,800,7,330,400,.85)
    g(c,770,1390,1.16,t,mouth='o' if math.sin(t*10)>-.2 else 'grin',look=(-.2,-.5),tilt=5*math.sin(t*3.5),L=(-150,-300+30*math.sin(t*3.5)),R=(118,-150),objR=lambda c:(c.drawLine(0,-40,14,146,line(OUT,24)),c.drawLine(0,-40,14,146,line('#8A5A3A',13))),blink=False,**VIEUX)
    g(c,300,1400,1.08,t,look=(.9,-.2),mouth='smallo' if e<.5 else 'o',wide=1+.2*e,brow=1,L=(-70,-150),R=(lerp(96,168,e),lerp(-98,-330,e)),blink=False if e>0 else None,**POETE)
    flash(c,v)
def s5(c,t,d):
    ta=at(4,'Alors')-.08; tv=at(4,'vite')-.1
    if t<tv:
        cam(c,1.25+.10*t/tv,520,1050); decor(c,'taverne'); feu(c,830,1190,1.0,t); w=4*math.sin(t*30) if t>ta else 0
        g(c,520+w,1400,1.22,t,look=(0,-.1) if t<ta else(.8*math.sin(t*14),.4),mouth='talk' if t<ta else 'o',wide=1.24,brow=1,blink=False,L=(-150,-330) if t<ta else(-150,-200+50*math.sin(t*20)),R=(150,-330) if t<ta else(150,-200-50*math.sin(t*20)),sueur=True,**POETE)
        if t<ta: titre(c,'JAMAIS\nIMPRIMÉ !',340,(t-at(4,'jamais'))/.3,128)
        else: titre(c,'VITE !',400,(t-ta)/.2,170,'#FF7F5C')
        return
    v=t-tv; u=ease(v/(d-tv-.1)); cam(c,1.0+.12*u,520,lerp(760,900,u)); decor(c,'bureau'); bougie(c,930,470,t)
    rr(c,40,1000,120,120,18,'#2B2A38'); ov(c,100,1004,46,16,'#4A5AA8',5)
    c.save(); c.translate(520,800); c.rotate(-3); x,y,_=parchemin(c,u*1.02,t); wx=6*math.sin(t*38); wy=5*math.cos(t*31); c.translate(x+16+wx,y+4+wy); plume(c,24,1.35); c.translate(46,-34)
    c.drawLine(70,70,900,1300,line(OUT,122)); c.drawLine(70,70,900,1300,line('#33466F',106)); ov(c,34,30,56,48,SKIN,7); ov(c,-6,4,22,17,SKIN,6); c.restore(); flash(c,v)
def s6(c,t,d):
    t2=at(5,'Deux')-.15; tm=at(5,'meilleurs')-.1
    if t<t2:
        decor(c,'bureau'); u=ease(t/t2); z=1.05+1.2*u*u; c.save(); c.translate(540,820); c.scale(z,z); c.rotate(-3); parchemin(c,1.2,t); c.restore(); bougie(c,930,470,t) if u<.3 else None
        titre(c,'?',980,(t-.05)/.3,560,'#FF7F5C',540,8*math.sin(t*6)); return
    v=t-t2; h=ease((t-tm)/.35); cam(c,1.04+.08*v/3,540,1000); decor(c,'ruisseau')
    ja=abs(math.sin(t*7))*60*(1-h*.4); jb=abs(math.sin(t*7+1.4))*60*(1-h*.4)
    for x in(320,760): ov(c,lerp(x,x+(60 if x<540 else -60),h),1396,170,32,'#BFE6F7',4,'#FFFFFF')
    a=dict(ombre=False,blink=False,mouth='grin')
    A(c,lerp(320,385,h),1400-ja,.98,t,0,L=(-140,-300+40*math.sin(t*12)),R=(lerp(140,150,h),lerp(-300-40*math.sin(t*12),-300,h)),look=(.8,0),**a); Bb(c,lerp(760,695,h),1400-jb,.98,t,0,R=(140,-300-40*math.sin(t*12)),L=(lerp(-140,-150,h),lerp(-300+40*math.sin(t*12),-300,h)),look=(-.8,0),**a)
    for x,p in((330,0),(750,.5)): gouttes(c,t,lerp(x,x+(60 if x<540 else -60),h),1390,10,150,p)
    svg(c,'M -40 1405 Q 300 1380 540 1400 Q 800 1420 1120 1396 L 1120 1450 L -40 1450 Z',fill('#8CCBEC',150),0)
    if h>0: titre(c,'MEILLEURS AMIS',330,(t-tm)/.3,112); coeurs(c,t,540,860,6,260,330)
    flash(c,v)
def s7(c,t,d):
    tg=at(6,'grandissent')-.05; t2=at(6,'Et',1)-.12; te=at(6,'toute')-.1
    if t<t2:
        cam(c,1.05,540,1000); decor(c,'collines'); c.drawRect(skia.Rect.MakeLTRB(0,1040,W,H),grad(1040,H,['#9CCB7A','#6EA653'])); c.drawLine(0,1040,W,1040,line(OUT,5)); ad=t>tg; s=lerp(.66,.76,t/tg) if not ad else .76+.40*pop((t-tg)/.35)
        A(c,320,1400,s,t,1 if ad else 0,look=(.6,0),mouth='grin',blink=False); Bb(c,760,1400,s,t,1 if ad else 0,look=(-.6,0),mouth='grin',blink=False,barbe=None)
        if ad: [c.drawLine(x,1330-q*170,x,1240-q*170,line('#FFE14D',14)) for x in(70,1010) for q in range(3)]; flash(c,t-tg,.25); titre(c,'LE TEMPS PASSE...',370,(t-tg)/.3,100,'#FFFFFF')
        return
    v=t-t2; D=d-t2; u=ease(v/D); cam(c,1.08-.08*u,540,960); decor(c,'mer'); vagues(c,t,950,3)
    s=lerp(1.0,.42,u); bx=lerp(740,810,u); by=lerp(1200,935,u)+8*math.sin(t*3)
    c.save(); c.translate(bx,by); c.scale(s,s); bateau(c,0,0); Bb(c,-292,-84,.66,t,1,barbe=None,look=(-.9,.2),mouth='sad',L=(-150,-330+40*math.sin(t*9)),brow=1,larmes=u>.25,ombre=False,blink=False); c.restore()
    vagues(c,t+.5,1230,5,1.2)
    for i in range(3): x=250+i*190+60*math.sin(t+i); y=560+i*60+20*math.sin(t*3+i); w=14*math.sin(t*9+i); svg(c,f'M {x-46} {y-w} Q {x-20} {y-24} {x} {y} Q {x+20} {y-24} {x+46} {y-w}',None,8)
    svg(c,'M -40 1330 L 400 1330 Q 450 1420 400 1960 L -40 1960 Z','#8A6B4E'); svg(c,'M -40 1310 L 410 1310 Q 440 1350 380 1366 L -40 1366 Z','#7FB069')
    A(c,210,1345,1.02,t,1,look=(.9,-.3),mouth='sad',brow=1,R=(150,-360+40*math.sin(t*8)),larmes=True,blink=False)
    flash(c,v)
    if t>te: titre(c,'TOUTE LA MER',330,(t-te)/.3,118,'#BFE9FF')
def s8(c,t,d):
    tr=at(7,"l'un")-.1; td=at(7,'Donne')-.2; tm=at(7,'mon')
    if t<tr:
        cam(c,1.04+.05*t,520,960); decor(c,'port_s'); bateau(c,lerp(900,700,ease(t/tr)),1130+8*math.sin(t*3)); vagues(c,t,1190,1); A(c,250,1400,1.05,t,2,look=(.8,-.2),mouth='smallo',wide=1.05,L=(-70,-150),R=(118,-120),objR=lambda c:(c.drawLine(0,-30,10,118,line(OUT,24)),c.drawLine(0,-30,10,118,line('#8A5A3A',13)))); titre(c,'DES ANNÉES\nPLUS TARD...',330,(t-.05)/.3,104,'#FFFFFF'); return
    u=ease((t-tr)/.9); g2=ease((t-td)/.35); z=1.04+.24*ease((t-td+.3)/.8); cam(c,z,540,lerp(960,1080,ease((t-td+.3)/.8))); decor(c,'port_s'); bateau(c,700,1130+8*math.sin(t*3)); vagues(c,t,1190,1)
    x=lerp(1200,735,u); ma=g2
    A(c,325,1400,1.06,t,2,look=(.8,0),mouth='o' if g2<.5 or t>tm else 'smile',wide=1+.22*u,brow=1,larmes=g2>.3,blink=False,L=(-100,-110),R=(lerp(96,130,ma),lerp(-98,-170,ma)))
    Bb(c,x,1400,1.06,t,2,look=(-.9,0),mouth='smile' if g2<.5 else 'talk',walk=9 if u<.97 else 0,blink=False,larmes=t>tm,R=(104,-100),objR=lambda c:(rr(c,-54,6,108,84,10,'#8A5A3A',6),c.drawLine(-54,46,54,46,line('#E9C46A',8))),L=(lerp(-96,-196,g2),lerp(-98,-185,g2)))
    if t>td+.1: bulle(c,'Donne-moi ta main,\nmon vieil ami.',560,640,(t-td-.1)/.3,54,(690,880))
    flash(c,t-tr)
def s9(c,t,d):
    t2=at(8,'Ce',1)-.05; tr=at(8,'retrouvailles')-.45; u=ease((t-tr)/.3)
    cam(c,1.28-.2*u,540,lerp(1080,1010,u)); decor(c,'port_s'); vagues(c,t,1190,1)
    if u<.5:
        A(c,335,1400,1.06,t,2,look=(.8,0),mouth='smile',R=(195,-165+8*math.sin(t*9)),larmes=True,blink=False); Bb(c,745,1400,1.06,t,2,look=(-.8,0),mouth='smile',L=(-195,-165+8*math.sin(t*9)),larmes=True,blink=False)
        c.save(); c.resetMatrix(); k=pop((t-.05)/.3); c.translate(540,470); c.scale(k,k); c.rotate(-3); text(c,'ADIEU',0,0,190,'#BFD3E6',28); croix(c,-330,20,330,-150,(t-at(8,'adieu')-.1)/.3,34); c.restore()
        for i in range(8): a=i*math.pi/4+t; c.drawLine(540+math.cos(a)*70,1195+math.sin(a)*70,540+math.cos(a)*100,1195+math.sin(a)*100,line('#FFE14D',9))
    else:
        w=3*math.sin(t*8); j=abs(math.sin(t*8))*22
        Bb(c,706,1400-j,1.08,t,2,look=(-.5,0),mouth='grin',L=(-214,-160),R=(110,-240),tilt=-5+w,larmes=True,blink=False); A(c,378,1400-j,1.08,t,2,look=(.5,0),mouth='grin',R=(214,-130),L=(-120,-260),tilt=5+w,larmes=True,blink=False)
        coeurs(c,t,540,900,9,400,480); confetti(c,t,60); titre(c,'RETROUVAILLES !',380,(t-tr-.1)/.25,120)
    flash(c,t-tr,.25)
def scout(c,x,y,s,t,i,**k):
    g(c,x,y,s,t,**{**dict(top='#B79B6A',bas='#4B5A7A',hair=['court','frange','court','couettes'][i%4],hc=['#7A4B2E','#C4653F','#3A2A2C','#D9A35C'][i%4],hat='scout',hatc=('#8A6B4E','#5A3A2E'),echarpe=['#C8433F','#4C8FC9','#5E9B4C','#FFD35C'][i%4],ph=i),**k})
def s10(c,t,d):
    t2=at(9,"D'un")-.15
    if t<t2:
        decor(c,'nuit_titre'); notes(c,t,540,1000,6,460,700,.7,.3,('#FFFFFF','#FFD35C')); c.save(); c.translate(540,480); c.rotate(2*math.sin(t*3)); text(c,'« au revoir »',0,0,140,'#FF9DB5',26,mx=920); c.restore()
        for i,(x,y) in enumerate(((150,740),(930,760),(240,1000),(850,1020))): k=pop((t-.15-i*.18)/.3); text(c,'?',x,y+14*math.sin(t*5+i),150*k+1,'#FFE14D',22*k)
        perso(c,540,1405,1.16,'garcon',t,look=(.7*math.sin(t*2.2),-.6),mouth='smallo',brow=1,R=(64,-196),L=(-60,-120),tilt=4*math.sin(t*2),blink=False); return
    v=t-t2; cam(c,1.0+.09*v/3,540,980); decor(c,'camp')
    w=3*math.sin(t*3.2); scout(c,352,1135,.62,t,1,mouth='talk',look=(.5,.3),tilt=w); scout(c,728,1135,.62,t,2,mouth='talk',look=(-.5,.3),tilt=w,ph=2)
    g(c,540,1225,.96,t,top='#2B2A38',soutane=True,hair='cotes',hc='#6A5648',lun='#4A4E5C',mouth='talk',look=(0,.1),L=(-140,-270+40*math.sin(t*3.2)),R=(140,-270-40*math.sin(t*3.2)),pieds='#2B2A38',blink=False)
    feu(c,540,1360,.92,t); scout(c,190,1400,.92,t,0,mouth='talk',look=(.9,-.2),tilt=w); scout(c,890,1400,.92,t,3,mouth='talk',look=(-.9,-.2),tilt=w,cils=True)
    for i in range(16): q=(t*.5+i/16)%1; c.drawCircle(540+90*math.sin(i*3.1+t*2)*(1+q),1240-620*q,5*(1-q)+1,fill('#FFC24D',int(255*(1-q))))
    notes(c,t,540,760,6,420,380,.75); titre(c,'1920',385,(t-at(9,'1920')+.05)/.3,190); flash(c,v)
def s11(c,t,d):
    t2=at(10,'Et')-.12
    if t<t2:
        cam(c,1.04+.12*t/t2,560,1020); decor(c,'japon_nuit'); fx=lambda i:(((i*241)%980+50+60*math.sin(t*1.1+i*1.9)),560+(i*137)%760+50*math.sin(t*1.6+i))
        for i in range(12): x,y=fx(i); a=.5+.5*math.sin(t*4+i*1.3); c.drawCircle(x,y,60,radial(x,y,60,'#E9FF7A',int(190*a))); c.drawCircle(x,y,9,fill('#FBFFD0',int(120+135*a)))
        c.drawCircle(560,1140,420,radial(560,1140,420,'#E9FF7A',90))
        def livre(c): rr(c,-10,-36,190,24,4,'#C8433F',5); svg(c,'M 85 -36 Q 40 -70 -4 -44 L -4 -34 Q 40 -56 85 -24 Q 130 -56 174 -34 L 174 -44 Q 130 -70 85 -36 Z','#FFFDF8',5)
        g(c,560,1400,1.24,t,top='#28375A',bas='#28375A',hair='raide',hc='#2B2430',look=(.3*math.sin(t*2.4),.7),mouth='smile',L=(-86,-150),R=(86,-150),objL=livre,wide=1.05,blink=False)
        rr(c,752,1090,70,110,14,fill('#FFFFFF',90),5); 
        for i in range(4): x=787+18*math.sin(t*3+i*2); y=1146+30*math.cos(t*2.3+i*1.7); c.drawCircle(x,y,34,radial(x,y,34,'#E9FF7A',220)); c.drawCircle(x,y,6,fill('#FFFFFF'))
        rr(c,746,1076,82,24,8,'#8A5A3A',5); titre(c,'JAPON',330,(t-.05)/.3,130,'#FFFFFF'); titre(c,'LUCIOLES',480,(t-at(10,'lucioles')+.05)/.3,120,'#E9FF7A'); return
    v=t-t2; cam(c,1.0+.08*v/3,540,980); decor(c,'coree')
    for x,k in((130,'#E6483D'),(950,'#4C8FC9')):
        c.drawLine(x,560,x,1190,line(OUT,18)); c.drawLine(x,560,x,1190,line('#D7DCE4',9)); w=[14*math.sin(t*6+q) for q in range(4)]; svg(c,f'M {x} 570 Q {x+50} {560+w[0]} {x+100} {580+w[1]} L {x+100} {690+w[1]} Q {x+50} {670+w[0]} {x} 684 Z',k)
    P=[(230,1220,.62,'#8FC1E8','long','#2B2430'),(430,1210,.60,'#FFD35C','raide','#2B2430'),(640,1210,.60,'#8FCB8A','frange','#2B2430'),(850,1220,.62,'#E98B7B','chignon','#2B2430'),(160,1400,.96,'#FFFFFF','raide','#2B2430'),(540,1408,1.04,'#FF9DB5','chignon','#2B2430'),(915,1400,.96,'#8FC1E8','frange','#2B2430')]
    for i,(x,y,s,k,h,hc) in enumerate(P): g(c,x,y,s,t,top=k,hair=h,hc=hc,cils=h in('long','chignon'),jupe='#E6483D' if h in('long','chignon') else None,mouth='talk',ph=i,look=(0,-.4),R=(34,-160),tilt=2.5*math.sin(t*3),L=(-110,-110),blink=False if i==5 else None)
    notes(c,t,540,840,6,430,400,.8); titre(c,'CORÉE',320,(t-at(10,'Corée')+.05)/.3,130,'#FFFFFF'); titre(c,'HYMNE NATIONAL !',470,(t-at(10,"d'hymne")+.05)/.3,104); flash(c,v)
def trompette(c): c.rotate(-8); rr(c,-10,-16,170,22,10,'#FFD35C',5); poly(c,[(150,-20),(212,-50),(212,40),(150,10)],'#FFD35C',5); [rr(c,40+q*24,-36,14,30,4,'#FFE9A8',4) for q in range(3)]
def saxo(c): svg(c,'M -10 -90 L 14 -94 L 26 40 Q 30 90 70 60 L 92 0 L 130 16 L 100 90 Q 50 150 0 90 Z','#F0B23C',5); [ov(c,6+q*3,-50+q*34,7,7,'#FFF3C9',3) for q in range(4)]
def micro(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawLine(0,0,0,-330,line(OUT,22)); c.drawLine(0,0,0,-330,line('#B9B7C2',12)); ov(c,0,0,80,20,'#4A4E5C'); ov(c,0,-400,74,74,'#D7DCE4',7); ov(c,0,-400,46,46,'#8A8896',5); [c.drawLine(-40,-400+q,40,-400+q,line(OUT,4)) for q in(-22,0,22)]; [c.drawLine(math.cos(a)*48,-400+math.sin(a)*48,math.cos(a)*70,-400+math.sin(a)*70,line(OUT,5)) for a in(.78,2.35,3.92,5.5)]; c.restore()
def s12(c,t,d):
    to=at(11,'un')-.12; tm=at(11,'minuit')-.25; tr=at(11,'à',2)-.12; te=at(11,'Et')-.1; tk=dict(top='#2B2A38',bas='#2B2A38',cravate='#C8433F',pieds='#FFFFFF')
    if t<to:
        cam(c,1.12-.09*ease(t/to),540,1000); decor(c,'ny_ciel'); titre(c,'NEW YORK',360,(t-at(11,'New')+.05)/.3,140,'#FFFFFF'); titre(c,'1929',540,(t-at(11,'1929')+.05)/.3,190)
        A_=[(300,'#C8604A'),(620,'#8FC1E8'),(940,'#FFD35C')]
        for i,(x,k) in enumerate(A_): g(c,x-190+t*90,1400,.98,t,top=k,hair=['court','long','cotes'][i],hc=['#4A3328','#D9A35C','#B9B7C2'][i],cils=i==1,jupe='#5A3A6E' if i==1 else None,hat='mou' if i!=1 else None,hatc=('#5A5470','#2B2A38'),walk=8,look=(.6,-.5),mouth='smile',echarpe='#FFFFFF',ph=i)
        return
    if t<tm:
        v=t-to; cam(c,1.0+.09*v,540,980); decor(c,'newyork'); w=5*math.sin(t*6)
        g(c,262,1240,.82,t,hair='court',hc='#D9A35C',L=(20,-150),R=(60,-196),objR=saxo,tilt=w,mouth='smile',**tk); g(c,790,1240,.82,t,hair='frange',hc='#7A4B2E',L=(30,-190),R=(64,-206),objR=trompette,tilt=-w,mouth='smallo',**tk)
        g(c,510,1405,1.04,t,hair='court',hc='#2B2430',barbe='moustache',bc='#2B2430',look=(0,-.1),mouth='grin',L=(-150,-300+60*math.sin(t*6)),R=(150,-330-60*math.sin(t*6)),objR=lambda c:c.drawLine(0,0,50,-120,line('#FFFFFF',10)),tilt=w*.6,blink=False,top='#FFFDF8',bas='#2B2A38',cravate='#2B2A38'); micro(c,948,1412,1.0)
        notes(c,t,540,860,8,430,480,.9); flash(c,v); return
    if t<tr:
        v=t-tm; u=ease(v/.4); decor(c,'ny_ciel'); [feu_art(c,x,y,230,(v-.42-i*.12)/1.0,h) for i,(x,y,h) in enumerate(((190,480,'#FFE14D'),(890,440,'#FF7F9C'),(180,1080,'#8FD3F4'),(900,1060,'#C9FF8A')))]
        k=1+.05*math.sin(t*30)*(v>.4); c.save(); c.translate(540,790); c.scale(k,k); horloge(c,0,0,330,lerp(56,60,u)); c.restore(); titre(c,'MINUIT !',330,(v-.35)/.25,140); flash(c,v); return
    if t<te:
        v=t-tr; cam(c,1.0+.06*v,540,960); decor(c,'salon_nuit'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#2A1A4A',70)); c.drawCircle(540,900,520,radial(540,900,520,'#FFE9A8',170)); k=1+.03*math.sin(t*22)
        c.save(); c.translate(540,1010); c.scale(k*1.15,k*1.15); svg(c,'M -230 210 L -230 -60 Q -230 -270 0 -270 Q 230 -270 230 -60 L 230 210 Z','#8A5A3A',8); svg(c,'M -170 60 L -170 -60 Q -170 -210 0 -210 Q 170 -210 170 -60 L 170 60 Z','#F0C88A',6); [c.drawLine(q,-190+abs(q)*.5,q,52,line('#8A5A3A',10)) for q in(-110,-55,0,55,110)]; rr(c,-150,86,300,46,12,'#FFF3C9',5); c.drawLine(-60+90*math.sin(t*3),90,-60+90*math.sin(t*3),128,line('#C8433F',8)); [ov(c,q,170,26,26,'#E9C46A',5) for q in(-110,110)]; rr(c,-250,206,500,34,10,'#6E4634',7); c.restore()
        perso(c,150,1410,.84,'garcon',t,look=(.9,-.3),mouth='o',wide=1.12,blink=False,R=(100,-250)); perso(c,935,1410,.84,'mamie',t,look=(-.9,-.3),mouth='grin',blink=False); notes(c,t,540,720,8,440,430,.9); flash(c,v); return
    v=t-te; cam(c,1.0+.05*v,540,960); decor(c,'ny_ciel'); L_=[(230,430,'#FFE14D'),(830,520,'#FF7F9C'),(540,760,'#8FD3F4'),(170,840,'#C9FF8A'),(910,860,'#FFB26B')]
    for i,(x,y,h) in enumerate(L_): feu_art(c,x,y,270,((v+.1+i*.23)%1.15)/1.1,h)
    for i,(x,k) in enumerate(((170,'papi'),(417,'jeanne'),(664,'garcon'),(910,'mamie'))): perso(c,x,1400-abs(math.sin(t*8+i))*30,.92,k,t,mouth='grin',L=(-130,-330),R=(130,-330),blink=False,look=(0,-.6),ph=i)
    confetti(c,t,40); titre(c,'LA CHANSON DU\nNOUVEL AN',360,(t-at(11,'chanson')+.1)/.3,112); flash(c,v)
def s13(c,t,d):
    ta=at(12,'Appelle')-.12; tn=at(12,'ne')-.05
    if t<ta:
        cam(c,1.05+.05*t,540,980); decor(c,'salon_nuit'); horloge(c,540,440,118,lerp(52,60,min(1,t/ta))); 
        perso(c,300,1400,1.12,'papi',t,look=(.6,.2),mouth='smile' if t<tn else 'smallo',brow=1 if t>tn else 0); n=t>tn
        perso(c,765,1405,1.12,'garcon',t,look=(-.7+(.9*math.sin(t*14) if n else 0),-.1),mouth='talk',R=(150,-330+(0 if not n else 0)),L=(-96,-98),brow=-1 if n else 0,blink=False)
        if n:
            k=pop((t-tn)/.3); c.save(); c.translate(540,690); c.scale(k,k); rr(c,-280,-70,560,130,40,'#FFFFFF',7); text(c,'au revoir',0,26,86,'#8E8B99'); croix(c,-270,40,270,-50,(t-at(12,'au')+.02)/.3,26); c.restore()
        return
    v=t-ta; k=ease(v/.3)
    # ecran partage : papi appelle son vieil ami
    c.save(); p=skia.Path(); p.addRect(skia.Rect.MakeLTRB(0,0,540,H)); c.clipPath(p,True); c.save(); c.translate(-270-300*(1-k),0); decor(c,'salon_nuit'); perso(c,540,1400,1.12,'papi',t,look=(.5,0),mouth='talk' if v>.4 else 'smile',R=(186,-262),objR=lambda c:(c.scale(1.2,1.2),telph(c,-8)),blink=False,larmes=v>.9); c.restore(); c.restore()
    c.save(); p=skia.Path(); p.addRect(skia.Rect.MakeLTRB(540,0,W,H)); c.clipPath(p,True); c.save(); c.translate(270+300*(1-k),0); decor(c,'cuisine'); g(c,540,1400,1.12,t,top='#6FAE6B',bas='#6A5648',hair='cotes',hc='#F4F1EC',barbe='barbe',lun='#7A4A2B',look=(-.5,0),mouth='o' if v<.7 else 'grin',wide=1.15,L=(-186,-262),objL=lambda c:(c.scale(1.2,1.2),telph(c,8)),blink=False,larmes=v>.7); c.restore(); c.restore()
    c.drawLine(540,0,540,H,line('#FFFFFF',18)); c.drawLine(531,0,531,H,line(OUT,5)); c.drawLine(549,0,549,H,line(OUT,5))
    coeurs(c,t,540,880,7,200,420); titre(c,'APPELLE-LE !',340,(v-.1)/.3,128); flash(c,v)
def s14(c,t,d):
    cam(c,1.02+.05*t/d,540,1000); decor(c,'salon_fen'); c.save(); c.clipRect(skia.Rect.MakeLTRB(144,524,936,896))
    for i,(x,y,h) in enumerate(((270,640,'#FFE14D'),(800,650,'#FF7F9C'),(540,610,'#8FD3F4'),(180,800,'#C9FF8A'),(900,810,'#FFB26B'))): feu_art(c,x,y,190,((t+.2+i*.27)%1.3)/1.2,h)
    c.restore(); c.drawLine(540,524,540,896,line('#FFFFFF',14)); coeurs(c,t,540,980,7,460,420)
    perso(c,185,1385,.88,'papi',t,look=(.4,0),mouth='grin',L=(-120,-260+26*math.sin(t*9)),blink=False); perso(c,895,1385,.88,'mamie',t,look=(-.4,0),mouth='grin',R=(120,-260-26*math.sin(t*9)),ph=1,blink=False)
    k=1+.05*math.sin(t*14); perso(c,540,1410,1.12,'garcon',t,look=(0,0),mouth='talk' if t<1.75 else 'grin',L=(-120,-120),R=(158,-190),objR=lambda c:(c.scale(1.5*k,1.5*k),telph(c,8)),blink=False if t<2.2 or t>2.35 else True)
    titre(c,'TU APPELLERAIS\nQUI ?',300,(t+.12)/.3,104)
def port_s(c): DEC['port'](c)
DEC['port_s']=port_s
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
def dessine(c,i,t):
    c.clear(0xFF000000); c.save(); SC[i](c,t,SD[i]); c.restore()
    if i==0: t1(c,t)
    finition(c,MO[i],t,ETIQ)
def rendu(i):
    n=round(SD[i]*30); f=f'{TR}/s{i+1:02d}.mp4'; tmp=f'{TR}/tmp{i+1:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf',os.environ.get('CRF','23'),'-preset','medium','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    s=skia.Surface(W,H); c=s.getCanvas()
    for k in range(n): dessine(c,i,k/30); p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,f); return i
if __name__=='__main__':
    print('duree',round(sum(SD),2),[round(x,2) for x in ST])
    if MODE=='image':
        s=skia.Surface(W,H); c=s.getCanvas(); n=6; lst=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(len(SC)); pl=skia.Surface(324*n,576*len(lst)); pc=pl.getCanvas()
        for a,i in enumerate(lst):
            for k in range(n):
                dessine(c,i,(SD[i]-.05)*k/(n-1)); pc.drawImageRect(s.makeImageSnapshot(),skia.Rect.MakeXYWH(k*324,a*576,324,576),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        pl.makeImageSnapshot().save(f'{TR}/planche{lst[0]:02d}.png')
    elif MODE=='video':
        l=[int(z) for z in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
        with Pool(2) as p: print(p.map(rendu,l,chunksize=1))
