"""« Do re mi fa sol la si » : le message secret de mille ans (Ut queant laxis, Guido d'Arezzo).
Usage : python3 domire.py <voix> <travail> image|video [scenes]
Reutilisable : les notes-personnages S() (drapeau = syllabe, lunettes d'espion), le moine guido(), decors cloitre/scripto/palais/ecole."""
import sys,os,subprocess,wave,json,numpy as np,skia
from multiprocessing import Pool
from briques import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="LA MUSIQUE EXPLIQUÉE"; TP=1.09
B=["Do, 100|ré, 830|mi, 1510|fa, 2200|sol... 2740|c'est 3500|un 3680|message 3760|secret_! 4100",
"Tu 100|le 200|récites 400|depuis 800|l'école 1050|et 1720|tu 1900|ne 2000|sais 2070|même 2200|pas 2500|ce 2700|que 2800|tu 2900|demandes_! 3000",
"Il 100|y 200|a 300|mille 400|ans, 800|en 1100|Italie, 1200|les 2000|petits 2100|chanteurs 2300|mettent 2700|des 2900|semaines 3100|à 3400|apprendre 3500|un 3900|chant_! 4000",
"Un 100|moine, 200|Guido, 900|cherche 1550|une 1900|astuce. 2000|Et 3200|il 3300|la 3400|trouve... 3500|dans 4380|un 4600|vieux 4700|chant 5000|en 5200|latin. 5300",
"Écoute 100|bien : 400|chaque 700|phrase 1000|commence 1400|une 1800|note 1900|plus 2200|haut_! 2400",
"Alors 100|il 400|garde 500|juste 700|le 900|début 1000|de 1400|chaque 1500|phrase : 1800|ut, 2440|ré, 3020|mi, 3670|fa, 4300|sol, 4960|la_! 5640",
"Ut_? 100|Eh 600|oui, 800|c'est 1180|l'ancien 1300|nom 1700|du 1900|do_! 2000|Six 2800|cents 3050|ans 3600|plus 3700|tard, 3800|on 4300|le 4400|remplace, 4600|car 5400|do 5600|est 5900|plus 6000|facile 6200|à 6500|chanter. 6600",
"Et 100|le 200|si, 400|ajouté 980|plus 1300|tard_? 1400|Ce 2420|sont 2500|les 2700|initiales 2900|de 3400|saint 3600|Jean, 3800|en 4340|latin_! 4400",
"Et 100|là, 200|miracle : 700|ses 1400|élèves 1500|chantent 1900|des 2200|airs 2400|qu'ils 2600|n'ont 2800|jamais 3000|entendus_! 3300",
"Les 100|autres 200|moines 500|sont 800|furieux. 1000|Guido 1800|doit 2200|partir_! 2400",
"Mais 100|quelqu'un 200|veut 500|absolument 600|le 1100|rencontrer... 1200|le 2230|pape_! 2400|Il 3200|essaie 3400|la 3700|méthode, 3800|et 4500|il 4600|adore. 4800",
"Et 160|le 300|message 400|secret, 700|alors_? 1320|Mets 2200|les 2300|phrases 2400|bout 2800|à 2950|bout, 3040|et 3500|traduis : 3600",
"« Saint 120|Jean, 400|nettoie 870|nos 1300|lèvres, 1400|pour 2080|qu'on 2200|chante... 2400|à 3140|pleine 3300|voix_! » 3600",
"On 140|raconte 300|même 700|que 900|son 1000|auteur 1200|devait 1600|chanter 1800|devant 2300|tout 2600|le 2700|monde... 2800|et 3400|qu'il 3500|n'avait 3700|plus 3900|de 4100|voix_! 4200",
"Et 100|toi, 200|si 860|une 1100|note 1200|portait 1400|ton 1800|prénom, 1900|elle 2680|s'appellerait 2800|comment_? 3200"]
CUT={int(k):v for k,v in json.load(open(f'{VOIX}/coupes.json')).items()}
def conv(i,x): return max(0,x-sum(max(0,min(x,b)-a) for a,b in CUT[i+1]))/TP
def clipdur(i): w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N_=len(B); CD=[clipdur(i) for i in range(N_)]
DEB=[.03]+[.12]*(N_-1); QUE=[.24]*(N_-1)+[1.5]; QUE[4]=2.95; QUE[12]=.6
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N_)]; ST=[sum(SD[:i]) for i in range(N_+1)]
def cale(i):
    ws=[z.rsplit(' ',1) for z in B[i].split('|')]; d=[DEB[i]+conv(i,float(b)/1000) for a,b in ws]
    r=[[d[j],d[j+1] if j+1<len(ws) else DEB[i]+CD[i]+.25,ws[j][0].replace('_',' ')] for j in range(len(ws))]
    for q in r: q[1]=min(q[1],q[0]+1.1)
    return r
MO=[cale(i) for i in range(N_)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().lstrip('« ').startswith(mot.lower())][k]
BT=.5; G0=[0.]; T_=titre
def bt(t): return (t+G0[0])/BT
def sw(t): return math.sin(math.pi*bt(t))
def hop(t): return abs(math.sin(math.pi*bt(t)))
COL=dict(UT='#FF6F6F',DO='#FF6F6F',RÉ='#FFA94A',MI='#FFE14D',FA='#7EDB7A',SOL='#5EC3F5',LA='#B48CF2',SI='#FF8AC6')
SY=['UT','RÉ','MI','FA','SOL','LA']; PH=['ut queant laxis','resonare fibris','mira gestorum','famuli tuorum','solve polluti','labii reatum']
DEMO=.42; TD=DEB[4]+CD[4]+.25   # debut de la demonstration (scene 5)
def S(c,x,y,s,t,lab,h=None,spy=False,tilt=0,L=None,R=None,marche=0,ombre=True,flag=True,objL=None,objR=None,ph=0,**k):
    """une note vivante ; son drapeau porte la syllabe (pieds en x,y)"""
    h=h or COL.get(lab,'#FFFFFF'); br=math.sin(t*3+ph); c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-120,-16,120,22),fill('#20131C',60))
    c.rotate(tilt)
    for d in(-1,1): up=max(0,math.sin(t*marche+ph)*d)*26 if marche else 0; membre(c,d*44,-70,d*50,-16-up,main=False); ov(c,d*56,-10-up,36,18,'#FFFFFF',6)
    c.translate(0,br*3); c.drawLine(132,-200,132,-590,line(OUT,26)); c.drawLine(132,-200,132,-590,line(h,12))
    if flag:
        w=7*math.sin(t*5+ph); svg(c,f'M 132 -590 Q 20 {-604+w} -128 {-584-w} L -128 {-410-w} Q 20 {-432+w} 132 -416 Z','#FFFFFF',8); text(c,lab,0,-462,118 if len(lab)<3 else 96,'#3B2A2E')
    L=L or(-170,-120+br*5); R=R or(176,-120-br*5); membre(c,-128,-176,*L,b=16); 
    if objL: c.save(); c.translate(*L); objL(c); c.restore()
    c.save(); c.translate(0,-200); c.rotate(-8); ov(c,0,0,156,136,h,8); c.drawArc(skia.Rect.MakeLTRB(-134,-114,134,114),190,58,False,line('#FFFFFF',12,130)); c.restore()
    membre(c,124,-170,*R,b=16)
    if objR: c.save(); c.translate(*R); objR(c); c.restore()
    visage(c,t,y=-222,**k)
    if spy:
        lx=k.get('look',(0,0))[0]*10
        for d in(-1,1): rr(c,lx+d*50-46,-262,92,70,26,'#22202E',6); c.drawLine(lx+d*50-24,-246,lx+d*50-4,-224,line('#FFFFFF',8,170))
        c.drawLine(lx-10,-240,lx+10,-240,line('#22202E',14))
    c.restore()
def guido(c,x,y,s,t,**k): g(c,x,y,s,t,**{**dict(top='#8A5A3A',soutane=True,hair='cotes',hc='#5A3622',pieds='#D9B48A',echarpe='#6E4428'),**k})
def moine(c,x,y,s,t,i=0,**k): g(c,x,y,s,t,**{**dict(top=('#4A4458','#5A4A42','#3F4E50')[i%3],soutane=True,hair='cotes',hc=('#2B2430','#8A8896','#A8622A')[i%3],barbe=(None,'barbe','moustache')[i%3],bc=('#2B2430','#B9B7C2','#A8622A')[i%3],ph=i*1.3,pieds='#D9B48A'),**k})
def enfant(c,x,y,s,t,i=0,**k): g(c,x,y,s,t,**{**dict(top='#FFFDF8',soutane=True,hair=('frange','boucles','raide')[i%3],hc=('#7A4B2E','#D9A03A','#2B2430')[i%3],ph=i*1.7,pieds='#D9B48A',echarpe=('#C8433F','#4C8FC9','#5E9B4C')[i%3]),**k})
def parch(c,x,y,w,h,a=0,k=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); rr(c,-w/2,-h/2,w,h,16,grad(-h/2,h/2,['#FFF3D2','#EFD49C']),8)
    for d in(-1,1): rr(c,-w/2-26,d*h/2-26,w+52,52,26,'#D9B071',8)
    c.restore()
def feuille_(c,s=1): c.save(); c.scale(s,s); rr(c,-90,-120,180,220,8,'#FFF3D2',6); [c.drawLine(-70,-90+q*36,70,-90+q*36,line('#8A5A3A',4)) for q in range(5)]; [ov(c,-50+q*34,-30-q*14,13,10,'#C8433F',3) for q in range(4)]; c.restore()
def ampoule(c,x,y,s,u):
    k=pop(u)
    if k: c.save(); c.translate(x,y); c.scale(s*k,s*k); c.drawCircle(0,0,190,radial(0,0,190,'#FFF3A8',190)); ov(c,0,0,70,76,'#FFE14D',7); rr(c,-32,66,64,46,10,'#8A8896',6); svg(c,'M -26 20 L -12 -18 L 0 14 L 12 -18 L 26 20',None,6); c.restore()
def cloitre(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#F3D9A6','#E2B87C'])); pierres(c,1200,11,'#F0D6A8','#D8AE76')
    for i in range(3):
        x=180+i*360; svg(c,f'M {x-130} 1120 L {x-130} 640 Q {x-130} 470 {x} 440 Q {x+130} 470 {x+130} 640 L {x+130} 1120 Z',grad(440,1120,['#7FC4EE','#DDF0D8']),8)
        c.save(); p=skia.Path(); p.addRect(skia.Rect.MakeLTRB(x-126,500,x+126,1116)); c.clipPath(p); svg(c,f'M {x-140} 960 Q {x-40} 840 {x+40} 920 Q {x+100} 870 {x+140} 930 L {x+140} 1130 L {x-140} 1130 Z','#8FBF6A',5); poly(c,[(x+60,960),(x+30,960),(x+45,740)],'#3F7A4A',5); c.restore()
    for x in(0,360,720,1080): rr(c,x-34,620,68,520,10,'#FFF0CF',7); rr(c,x-52,590,104,44,10,'#FFF0CF',7); rr(c,x-52,1110,104,44,10,'#FFF0CF',7)
    c.drawRect(skia.Rect.MakeLTRB(0,1150,W,H),grad(1150,H,['#D9A56A','#A87242'])); c.drawLine(0,1150,W,1150,line(OUT,7))
    for i in range(7): c.drawLine(540+(i-3)*160,1150,540+(i-3)*430,H,line('#3B2A2E',4,60))
    for y in(1240,1370,1560,1800): c.drawLine(0,y,W,y,line('#3B2A2E',4,60))
def scripto(c):
    pierres(c,1200,5,'#4E4468','#7A5E72'); svg(c,'M 700 800 L 700 430 Q 700 300 830 280 Q 960 300 960 430 L 960 800 Z',grad(280,800,['#16204E','#4B4F92']),9); ov(c,870,420,44,44,'#FFF3C9',0); [ov(c,x,y,4,4,'#FFFFFF',0) for x,y in((740,500),(770,390),(920,560),(800,640),(900,700))]; c.drawLine(830,284,830,800,line('#3B2A2E',10)); c.drawLine(700,560,960,560,line('#3B2A2E',10))
    random.seed(4)
    for j in range(3):
        y=520+j*200; rr(c,30,y,500,24,6,'#8A5A3A',6); x=50
        while x<470: w=random.choice([38,48,60]); h=random.uniform(100,150); rr(c,x,y-h,w,h,6,random.choice(['#C8433F','#4C8FC9','#E9C46A','#5E9B4C','#9A62B8','#D2843F']),5); rr(c,x+6,y-h*.75,w-12,14,3,'#FFE9A8',0); x+=w+6
    planches(c,1200,'#8A5E44','#55382E'); c.drawCircle(540,1000,700,radial(540,1000,700,'#FFC96B',100))
def palais(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#8E2F4A','#C8584E']))
    for i in range(5):
        for j in range(8): fleur(c,90+i*225+(j%2)*110,240+j*120,.7,'#E9A23B')
    for x in(40,1040): rr(c,x-70,180,140,1020,10,'#FFF0CF',8); [c.drawLine(x+q,220,x+q,1180,line('#D9B98A',6)) for q in(-36,0,36)]; rr(c,x-100,160,200,60,12,'#E9C46A',8); rr(c,x-100,1160,200,60,12,'#E9C46A',8)
    c.drawRect(skia.Rect.MakeLTRB(0,1210,W,H),grad(1210,H,['#F3E4D0','#CFAF94'])); c.drawLine(0,1210,W,1210,line(OUT,7)); poly(c,[(360,1210),(720,1210),(980,H),(100,H)],'#B5303A',7)
def ecole(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#FFF1CF','#FFD9A0'])); rr(c,90,420,900,500,16,'#8A5A3A',9); rr(c,120,450,840,440,8,'#2F6A54',6)
    for q in range(5): c.drawLine(160,560+q*50,920,560+q*50,line('#FFFFFF',5,170))
    for i,(l,y) in enumerate((('do',810),('ré',785),('mi',760),('fa',735),('sol',710),('la',685),('si',660))): x=210+i*108; c.drawLine(x+20,y,x+20,y-120,line('#FFFFFF',7)); ov(c,x,y,24,18,'#FFFFFF',0); text(c,l,x+4,868,40,'#FFE14D')
    rr(c,-20,1080,1120,120,0,'#E9A868'); planches(c,1200,'#C98F5F','#93603F')
    for x,h in((60,'#FF9DB5'),(1020,'#8FC1E8')): rr(c,x-70,980,140,110,10,h,6)
def choeur(c):
    pierres(c,1200,8,'#6E6A9C','#A08AA8')
    for x,k in((200,0),(540,1),(880,2)):
        svg(c,f'M {x-110} 860 L {x-110} 480 Q {x-110} 330 {x} 280 Q {x+110} 330 {x+110} 480 L {x+110} 860 Z','#3B2A4E',9); c.save(); p=parse(f'M {x-92} 842 L {x-92} 486 Q {x-92} 350 {x} 304 Q {x+92} 350 {x+92} 486 L {x+92} 842 Z'); c.clipPath(p,True)
        for a in range(3):
            for b in range(8): c.drawRect(skia.Rect.MakeXYWH(x-92+a*62,300+b*70,62,70),fill(['#FF9DB5','#8FE0FF','#FFE14D','#B6F09A','#C9A0DC'][(a*2+b+k)%5])); c.drawRect(skia.Rect.MakeXYWH(x-92+a*62,300+b*70,62,70),line('#3B2A4E',7))
        c.restore(); c.drawCircle(x,600,330,radial(x,600,330,'#FFFFFF',70))
    planches(c,1200,'#B07A56','#6E4634')
moteur.DEC.update(cloitre=cloitre,scripto=scripto,palais=palais,ecole=ecole,choeur=choeur)
def micro_(c): c.drawLine(0,40,0,-10,line(OUT,20)); ov(c,0,-34,30,34,'#D7DCE4',6)
def brosse(c,a=0): c.save(); c.rotate(a); rr(c,-14,-150,28,230,14,'#4FB4F0',6); rr(c,-50,-170,40,90,8,'#FFFFFF',6); c.restore()
def grenouille(c,x,y,s,t):
    o=1 if math.sin(t*9)>0 else .3; c.save(); c.translate(x,y); c.scale(s,s); ov(c,0,-50,90,60,'#7EC85A',7); [ov(c,d*80,-16,40,20,'#7EC85A',6) for d in(-1,1)]; [(ov(c,d*44,-112,32,32,'#7EC85A',6),ov(c,d*44,-114,20,20,'#FFFFFF',4),ov(c,d*44,-112,10,12,OUT,0)) for d in(-1,1)]; ov(c,0,-44,46,20*o+4,'#8E2F3C',6); c.restore()
def s1(c,t,d):
    tm=at(0,"c'est")-.08; cam(c,1.0+.05*t/d,540,900); decor(c,'noir'); rayons(c,540,800,t,'#FFD98A',30)
    for i,l in enumerate(('DO','RÉ','MI','FA','SOL')):
        ta=at(0,l.lower()) if i else 0; q=max(0,1-abs(t-ta-.16)/.2); on=t>=ta-.05 and t<ta+.5
        x=146+i*197; y=1400-i*105; rr(c,x-98,y,197,H-y,0,['#5A3A6E','#64427A'][i%2],7)
        if t>tm: y-=26*hop(t)
        c.drawCircle(x,y-200,170,radial(x,y-200,170,COL[l],200 if on or t>tm else 0))
        S(c,x,y-90*q,.62 if on else .57,t,l,spy=True,mouth='o' if on else('smallo' if t>tm else 'flat'),ph=i,R=(40,-150) if t>tm else None,look=(0,0))
    if t>tm: flash(c,t-tm,.12)
def t1(c,t):
    tm=at(0,"c'est")-.08
    if t<tm: T_(c,'TU CONNAIS\nLEUR SECRET ?',300,1,112)
    else: T_(c,'UN MESSAGE\nSECRET !',300,(t-tm)/.18,126,'#FF6F6F')
def s2(c,t,d):
    te=at(1,'et')-.08; 
    if t<te:
        cam(c,1.0+.05*t,540,900); decor(c,'ecole'); k=int((t/.2)%7); ov(c,214+k*108,700-k*6,74,120,fill('#FFE14D',70),0)
        for x,h,i in((190,'couettes',1),(890,'frange',0)): g(c,x,1400,.92,t,top=('#FFD35C','#FF9DB5')[i],hair=h,hc=('#D9A03A','#7A4B2E')[i],cils=i==1,mouth='talk',look=(0,-.5),ph=i,jupe='#C8433F' if i else None)
        gars(c,540,1430-16*hop(t),1.08,t,mouth='talk',look=(0,-.5),L=(-130,-260),R=(130,-260)); notes(c,t,540,980,7,440,380,.9,.7); T_(c,'DEPUIS L\'ÉCOLE !',340,(t-.05)/.2,104)
    else:
        v=t-te; cam(c,1.0+.04*v,540,1000); decor(c,'noir'); rayons(c,540,900,t,'#8FE0FF',40); gars(c,540,1560,1.75,t,mouth='smallo',look=(.5*math.sin(v*3),-.5),wide=1.25,brow=1,L=(-120,-120),R=(70,-215))
        for i,(x,y) in enumerate(((170,700),(910,690),(130,1020),(950,1020))): c.save(); q=pop((v-i*.16)/.2); c.translate(x,y); c.scale(q,q); c.rotate(12*math.sin(t*4+i)); text(c,'?',0,60,190,C4[i],20); c.restore()
        T_(c,'TU DEMANDES... QUOI ?',340,v/.2,92,'#FFFFFF')
def s3(c,t,d):
    tl=at(2,'les')-.1; ts=at(2,'semaines')-.15; cam(c,1.0+.06*t/d,540,950); decor(c,'cloitre')
    if t<tl: guido(c,540,1410,1.2,t,mouth='smile',look=(.3*math.sin(t*3),0),walk=7); notes(c,t,820,900,4,160,300,.8,.6); T_(c,'IL Y A 1000 ANS',345,t/.2,118); T_(c,'EN ITALIE',470,(t-at(2,'italie'))/.2,84,'#FFFFFF'); return
    for i,(x,y) in enumerate(((180,1390),(540,1420),(900,1390))):
        dort=i==1 and t>ts; enfant(c,x,y,1.0,t,i,mouth='talk' if not dort else 'smallo',blink=True if dort else None,tilt=8*math.sin(t*2) if dort else 5*math.sin(t*5+i*2),look=(0,-.3),L=(-60,-130),R=(60,-130),objR=lambda c:(c.translate(-60,0),feuille_(c,.62)))
    for i in range(5): u=(t*.8+i/5)%1; c.save(); c.translate(150+i*195,960-180*u); c.rotate(40*math.sin(t*5+i)); note(c,0,0,.8,['#8A8896','#C8433F','#6E6A8C'][i%3],i%2,160); c.restore()
    n=1+int(max(0,t-ts)/.14); k=pop((t-tl)/.2); c.save(); c.translate(540,640); c.scale(k,k); c.rotate(2*math.sin(t*20) if t>ts else 0); rr(c,-190,-120,380,250,20,'#FFFFFF',9); rr(c,-190,-120,380,70,20,'#C8433F',9); text(c,'SEMAINE',0,-66,48); text(c,str(min(n,8)),0,104,150,'#3B2A2E'); c.restore()
    T_(c,'UN SEUL CHANT !' if t>at(2,'apprendre') else 'DES SEMAINES...',345,(t-(at(2,'apprendre') if t>at(2,'apprendre') else tl))/.2,108,'#FFFFFF')
def s4(c,t,d):
    te=at(3,'et')-.08; td=at(3,'dans')-.1; cam(c,1.0+.05*t/d,540,950); decor(c,'scripto'); bougie(c,110,1100,t)
    if t<te:
        x=540+170*math.sin(t*1.8); guido(c,x,1410,1.25,t,walk=8,look=(math.cos(t*1.8),.2),mouth='flat',brow=-1,R=(70,-215)); q=pop((t-.1)/.2); c.save(); c.translate(x+10,720); c.scale(q,q); text(c,'...' if t<at(3,'cherche')-.05 else '?',0,60,200,'#FFFFFF',20); c.restore()
        T_(c,'GUIDO, LE MOINE' if t<at(3,'cherche')-.05 else 'UNE ASTUCE ?',345,(t if t<at(3,'cherche')-.05 else t-at(3,'cherche')+.05)/.2,104)
    else:
        v=t-te; u=pop((t-td)/.3)
        if t>td: rayons(c,660,820,t,'#FFE9A8',70)
        guido(c,300,1410,1.15,t,look=(.7,-.5),mouth='grin',wide=1.2,brow=1,L=(-130,-280),R=(150,-260)); ampoule(c,300,790-20*hop(t),1,(v)/.2)
        if u>0:
            parch(c,735,800,500,520,4,u); c.save(); c.translate(735,800); c.rotate(4); c.scale(u,u); [text(c,l,0,-160+i*68,44,'#6A4028',st='ital') for i,l in enumerate(PH)]; c.restore()
        T_(c,'TROUVÉ !' if t<td else 'UN VIEUX CHANT LATIN',345,(v if t<td else t-td)/.2,128 if t<td else 92,'#FFE14D' if t<td else '#FFFFFF'); flash(c,v,.1)
def s5(c,t,d):
    cam(c,1.0,540,960); decor(c,'scripto'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1A1030',90)); parch(c,540,850,980,900,0,pop(t/.25+.2)); k=int((t-TD)/DEMO) if t>=TD else -1; tp=at(4,'plus')
    for i in range(6):
        y=1210-i*136; x=100+i*82; vu=t>.12+i*.07; on=(i==k); ok=i<=k
        if not vu: continue
        rr(c,x-10,y+6,300,16,8,COL[SY[i]],5); h='#3B2A2E' if on or ok else '#8A6A4E'; z=52; f=font(z,'ital'); a=len(('ut','re','mi','fa','sol','la')[i]); w1=f.measureText(PH[i][:a]); z2=1.14 if on else 1
        c.save(); c.translate(x,y-8); c.scale(z2,z2)
        if ok: rr(c,-10,-46,w1+20,62,12,COL[SY[i]],4)
        text(c,PH[i][:a],0,0,z,'#3B2A2E' if ok else h,st='ital',align=1); text(c,PH[i][a:],w1,0,z,h,st='ital',align=1); c.restore()
        if ok: q=max(0,1-abs(t-TD-i*DEMO-.14)/.2); note(c,x-38,y-14-30*q,.62,COL[SY[i]],0,0,8)
    if k<0 and t>tp: u=ease((t-tp)/.4); c.drawLine(780,1190,lerp(780,960,u),lerp(1190,620,u),line(OUT,34)); c.drawLine(780,1190,lerp(780,960,u),lerp(1190,620,u),line('#FF6F6F',20)); u>.95 and poly(c,[(985,540),(1010,660),(905,630)],'#FF6F6F',7)
    gars(c,870,1420,.66,t,look=(-.7,-.5),mouth='smile' if k<0 else 'grin',wide=1.1,R=(150,-300))
    T_(c,'ÉCOUTE BIEN...' if t<at(4,'commence') else('TOUJOURS PLUS HAUT !' if k<0 else 'ÇA MONTE !'),320,(t if t<at(4,'commence') else(t-at(4,'commence') if k<0 else t-TD))/.2,100 if k<0 else 128,'#FFFFFF' if k<0 else '#FFE14D')
def s6(c,t,d):
    tu=at(5,'ut')-.1; cam(c,1.0+.03*t/d,540,950); decor(c,'scripto'); rayons(c,540,800,t,'#FFE9A8',40)
    if t<tu:
        parch(c,640,830,780,820,0); u=ease((t-at(5,'juste'))/.5)
        for i in range(6):
            y=540+i*116; a=len(('ut','re','mi','fa','sol','la')[i]); f=font(58,'ital'); w1=f.measureText(PH[i][:a]); rr(c,390-12-6*u,y-52,w1+24+12*u,72,14,COL[SY[i]],5+3*u); text(c,PH[i][:a],390,y,58,'#3B2A2E',st='ital',align=1); c.save(); c.translate(390+w1+40*u+700*ease((t-at(5,'chaque'))/.5),y); text(c,PH[i][a:],0,0,58,0xFF8A6A4E if u<.5 else '#C9A878',st='ital',align=1); c.restore()
        guido(c,150,1440,.92,t,look=(.7,-.4),mouth='grin',R=(150,-330)); T_(c,'JUSTE LE DÉBUT !',335,(t-at(5,'juste'))/.2,108)
    else:
        for i,l in enumerate(SY):
            ta=at(5,l.lower())-.04; v=t-ta; x=190+(i%3)*350; y=940+(i//3)*455
            if v<0: continue
            k=pop(v/.2+.15); S(c,x,y-60*max(0,1-abs(v-.16)/.18)-(12*hop(t) if v>.5 else 0),.72*k,t,l,mouth='o' if v<.45 else 'grin',ph=i,L=(-176,-280) if v<.45 else None,R=(182,-280) if v<.45 else None)
        T_(c,'UT RÉ MI FA SOL LA',325,(t-tu)/.2,98)
def s7(c,t,d):
    tc=at(6,"c'est")-.1; ts=at(6,'six')-.1; tr=at(6,'remplace')-.1; td=at(6,'car')-.08; cam(c,1.0+.04*t/d,540,950)
    if t<ts:
        decor(c,'noir'); rayons(c,660,900,t,'#FF9A9A',46); S(c,700,1410,1.35,t,'UT' if t<at(6,'do')-.08 else 'DO',mouth='grin' if t>tc else 'flat',look=(-.5,0),L=(-210,-200) if t>tc else None); gars(c,260,1410,1.05,t,look=(.7,-.4),mouth='smallo' if t<tc else 'grin',wide=1.25,brow=1,R=(70,-215) if t<tc else(150,-260)); flash(c,t-at(6,'do')+.08,.14)
        T_(c,'« UT » ?!' if t<tc else 'L\'ANCIEN NOM DU DO',340,(t+.1 if t<tc else t-tc)/.2,140 if t<tc else 92)
    elif t<td:
        decor(c,'scene_'); v=t-tr; u=ease(v/.55); S(c,lerp(430,-260,u),1400-220*math.sin(math.pi*u),1.2,t,'UT',mouth='o',wide=1.25,tilt=-50*u,L=(-180,-320),R=(190,-320),brow=1); S(c,lerp(1300,600,ease((t-tr+.35)/.5)),1410,1.3,t,'DO',mouth='grin',marche=12 if v<.2 else 0,L=(-260,-240)); 
        T_(c,'600 ANS PLUS TARD' if t<tr else 'DEHORS, UT !',340,(t-ts if t<tr else v)/.2,98 if t<tr else 118,'#FFFFFF' if t<tr else '#FF9A9A')
    else:
        decor(c,'scene_'); v=t-td; rayons(c,540,900,t,'#FFE9A8',50); S(c,780,1410,1.15,t,'DO',mouth='o',L=(-190,-300),R=(190,-300),ph=1); g(c,310,1410,1.2,t,top='#9A62B8',jupe='#6B4488',hair='chignon',hc='#7A4B2E',cils=True,mouth='o',blink=False,look=(0,-.3),L=(-150,-250),R=(150,-250)); notes(c,t,320,900,6,260,330,.9,.8); T_(c,'DOOOO !',345,v/.2,150)
def s8(c,t,d):
    tc=at(7,'ce')-.1; cam(c,1.0+.05*t/d,540,950)
    if t<tc:
        decor(c,'cloitre'); [S(c,92+i*126,1400,.43,t,l,mouth='smile' if i!=5 else 'o',look=(.8,0),ph=i) for i,l in enumerate(('DO','RÉ','MI','FA','SOL','LA'))]; u=ease(t/.8); S(c,lerp(1250,930,u),1410-30*hop(t)*(u>.95),.70,t,'SI',mouth='grin' if u>.9 else 'o',marche=16 if u<1 else 0,look=(-.6,0)); T_(c,'ET LE SI ?' if t<at(7,'ajouté') else 'EN RETARD !',345,(t if t<at(7,'ajouté') else t-at(7,'ajouté'))/.2,124)
    else:
        v=t-tc; decor(c,'choeur'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#1A1030',110)); rayons(c,540,700,t,'#FFE9A8',56); ti=at(7,'initiales')-.1
        for j,(m,y) in enumerate((('Sancte',590),('Iohannes',785))):
            k=pop((v-j*.2)/.22); f=font(150,'ital'); w=f.measureText(m); w0=f.measureText(m[0]); c.save(); c.translate(540,y); c.scale(k,k); b=t>ti+j*.25
            if b: rr(c,-w/2-20,-136,w0+34,172,24,COL['SI'],8)
            text(c,m,-w/2,0,150,'#FFFFFF',22,st='ital',align=1); text(c,m[0],-w/2,0,150,'#FFE14D' if b else '#FFFFFF',22,st='ital',align=1); c.restore()
        S(c,540,1420,.86,t,'SI',mouth='grin',L=(-190,-330),R=(194,-330)); T_(c,'S + I = SI !' if t>ti else 'SAINT JEAN',345,(t-ti if t>ti else v)/.2,120)
def s9(c,t,d):
    tc=at(8,'chantent')-.1; cam(c,1.0+.05*t/d+.01*hop(t),540,950); decor(c,'cloitre'); rayons(c,540,800,t,'#FFF6C8',60)
    for i,(x,y) in enumerate(((180,1390),(900,1390),(540,1430))): enfant(c,x,y-20*hop(t+i*.1)*(t>tc),1.02,t,i,mouth='grin' if t<tc else 'o' if math.sin(t*9)>-.5 else 'talk',look=(0,-.1 if t>tc else .6),wide=1.15 if t<tc else 1,blink=False,L=(-60,-130),R=(60,-130),objR=lambda c:(c.translate(-60,0),feuille_(c,.62)))
    if t>tc:
        for i in range(7): u=(t*.5+i/7)%1; S(c,-80+1240*u,900-170*u+40*math.sin(t*5+i),.34,t,(SY+['SI'])[i],mouth='grin',ombre=False,ph=i,tilt=10*math.sin(t*4+i))
    T_(c,'MIRACLE !' if t<tc else 'DU PREMIER COUP !',345,(t-at(8,'miracle')+.1 if t<tc else t-tc)/.2,136 if t<tc else 102)
def s10(c,t,d):
    tg=at(9,'guido')-.1
    if t<tg:
        cam(c,1.05+.06*t,540,1000); decor(c,'scripto'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#C8281E',50)); rayons(c,540,900,t,'#FF5C4D',46)
        for i,(x,y,s) in enumerate(((200,1390,1.1),(880,1390,1.1),(540,1430,1.25))): moine(c,x+5*math.sin(t*40+i),y,s,t,i,brow=-1,mouth='talk',rouge=.6,wide=1.05,L=(-150,-250 if i!=2 else -120),R=(150,-120 if i!=2 else -290)); [ov(c,x+q*60*s,y-540*s-60*((t*1.5+q*.2+i*.3)%1),26,22,fill('#FFFFFF',150),0) for q in(-1,1)]
        T_(c,'TROP NOUVEAU !',345,(t-.1)/.2,118,'#FFE14D')
    else:
        v=t-tg; cam(c,1.0+.05*v,540,950); decor(c,'collines'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#33406E',120)); rr(c,-40,560,330,700,10,'#8E8296',9); svg(c,'M 40 1260 L 40 860 Q 130 740 220 860 L 220 1260 Z','#4A3038',9); 
        [moine(c,x,1270,.5,t,i,brow=-1,mouth='talk',R=(170,-250),rouge=.5) for i,x in enumerate((90,190))]
        c.drawRect(skia.Rect.MakeLTRB(0,1260,W,H),fill('#5E7E58')); c.drawLine(0,1260,W,1260,line(OUT,6)); guido(c,430+170*v,1420,1.1,t,walk=8,mouth='sad',brow=1,look=(.3,.5),R=(120,-200),objR=lambda c:(c.drawLine(-60,60,90,-170,line(OUT,20)),c.drawLine(-60,60,90,-170,line('#A87048',10)),ov(c,100,-170,60,54,'#C8433F',7),[ov(c,100+q*26,-170+r*18,8,8,'#FFFFFF',0) for q,r in((-1,-1),(1,0),(0,1))]))
        for i in range(46): x=(i*97+t*120)%1150-30; y=(i*211+t*1500)%1950; c.drawLine(x,y,x-10,y+44,line('#CFE4FF',5,150))
        T_(c,'IL DOIT PARTIR...',345,v/.2,108,'#FFFFFF')
def pape(c,x,y,s,t,**k):
    c.save(); c.translate(x,y); c.scale(s,s); g(c,0,0,1,t,**{**dict(top='#FFFDF8',soutane=True,hair='cotes',hc='#E8E4EC',echarpe='#E9C46A',pieds='#C8433F',cravate=None),**k}); b=math.sin(t*3)*2.5; c.translate(0,b); c.rotate(k.get('look',(0,0))[0]*3)
    svg(c,'M -112 -412 Q -130 -560 0 -650 Q 130 -560 112 -412 Q 0 -372 -112 -412 Z','#FFFDF8',8); svg(c,'M -112 -440 Q 0 -398 112 -440',None,22,'#E9C46A'); c.drawLine(0,-632,0,-420,line('#E9C46A',18)); c.restore()
def s11(c,t,d):
    tp=at(10,'pape')-.28; te=at(10,'il')-.1; ta=at(10,'et')-.1; cam(c,1.0+.05*t/d,540,950); decor(c,'palais')
    if t<tp:
        c.drawRect(skia.Rect.MakeWH(W,H),fill('#1A0A20',110)); rayons(c,540,850,t,'#FFE9A8',56); ombre_de(c,lambda c:pape(c,540,1420,1.3,t,blink=False)); q=pop((t-.15)/.2); c.save(); c.translate(540,1040); c.scale(q,q); text(c,'?',0,70,230,'#FFE14D',22); c.restore(); T_(c,'QUELQU\'UN LE VEUT...',345,(t-.1)/.2,92,'#FFFFFF')
    elif t<te: v=t-tp; rayons(c,540,850,t,'#FFE9A8',80); pape(c,540,1420,1.3,t,mouth='grin',L=(-170,-270),R=(170,-270),blink=False); flash(c,v,.15); confetti(c,t,26); T_(c,'LE PAPE !',330,v/.18,150)
    else:
        ok=t>ta; rayons(c,540,850,t,'#FFE9A8',50); pape(c,350,1420,1.15,t,mouth='o' if math.sin(t*9)>-.4 else 'talk',look=(.1,.5 if not ok else -.3),blink=False,L=(-60,-140) if not ok else(-170,-290),R=(60,-140) if not ok else(170,-290),objR=(lambda c:(c.translate(-60,0),feuille_(c,.7))) if not ok else None); guido(c,830,1410,1.05,t,look=(-.7,-.1),mouth='grin',L=(-130,-250) if ok else None,R=(130,-250) if ok else None); notes(c,t,420,880,7,320,330,.9,.8)
        if ok: coeurs(c,t,540,900,7,420,330)
        T_(c,'IL ADORE !' if ok else 'IL ESSAIE...',330,(t-(ta if ok else te))/.2,140 if ok else 112)
def s12(c,t,d):
    tm=at(11,'mets')-.1; tt=at(11,'et',1)-.1; cam(c,1.0+.05*t/d,540,900); decor(c,'noir'); rayons(c,540,850,t,'#FFD98A',36)
    if t<tm:
        c.save(); c.translate(540,780); c.rotate(3*math.sin(t*6)); rr(c,-330,-210,660,420,20,'#FFF3D2',9); svg(c,'M -330 -200 L 0 60 L 330 -200',None,10); ov(c,0,60,86,86,'#C8433F',9); text(c,'?',0,98,110,'#FFFFFF'); c.restore(); gars(c,540,1430,.95,t,mouth='o',look=(0,-.8),wide=1.25,brow=1,L=(-150,-300),R=(150,-300)); [S(c,x,1410,.62,t,l,spy=True,mouth='smallo',R=(40,-150)) for x,l in((150,'UT'),(930,'LA'))]; T_(c,'ET LE SECRET ?',340,(t-.05)/.2,112,'#FF9A9A')
    else:
        for i,l in enumerate(SY):
            u=ease((t-tm-i*.06)/.25+.45); y=1400-i*0; S(c,100+i*174,lerp(2200,1420,u)-20*hop(t+i*.1),.53,t,l,spy=True,mouth='grin',ph=i)
        parch(c,540,735,900,510,0,pop((t-tm)/.25+.4)); n=int(max(0,(t-tm-.1)/.17))
        for i in range(min(6,n)): text(c,PH[i],540,566+i*76,58,'#3B2A2E',st='ital')
        if t>tt: v=t-tt; X=lerp(-120,1200,ease(v/.9)); c.drawRect(skia.Rect.MakeXYWH(X-60,500,120,520),fill('#8FE0FF',130)); loupe(c,X,760,120)
        T_(c,'BOUT À BOUT...' if t<tt else 'TRADUCTION...',335,(t-(tm if t<tt else tt))/.2,112,'#FFFFFF')
def s13(c,t,d):
    tn=at(12,'nettoie')-.1; tp=at(12,'pour')-.1; tv=at(12,'à')-.1
    if t<tp:
        cam(c,1.0+.04*t,540,950); decor(c,'choeur'); rayons(c,540,800,t,'#FFF3A8',70)
        gars(c,540,1640,1.9,t,mouth='grin',look=(0,-.2),blink=t>tn and math.sin(t*6)>0,wide=1.1,L=(-90,-90),R=(90,-90))
        if t>tn:
            for i in range(9): q=(t*1.2+i/9)%1; ov(c,540+230*math.sin(i*2.3),1190-240*q,26+18*(i%3),26+18*(i%3),fill('#FFFFFF',int(200*(1-q))),4,'#8FC1E8')
        a=math.sin(t*16)*34*(t>tn); S(c,210,1400,.8,t,'UT',mouth='grin',look=(.7,-.1),R=(300+a,-290),objR=lambda c:brosse(c,62)); S(c,900,1400,.8,t,'MI',mouth='grin',look=(-.7,-.1),L=(-180,-300)); 
        T_(c,'« SAINT JEAN...' if t<tn else 'NETTOIE NOS LÈVRES',345,(t+.05 if t<tn else t-tn)/.2,118 if t<tn else 96,'#FFE14D' if t<tn else '#FFFFFF')
    else:
        v=t-tp; cam(c,1.0+.02*v+.015*hop(t)*(t>tv),540,950); decor(c,'choeur'); rayons(c,540,900,t,'#FFF3A8',100); gars(c,540,1430,1.25,t,mouth='o',look=(0,-.5),blink=t>tv,L=(-170,-300),R=(170,-300)); [S(c,x,y-26*hop(t+i*.1),.66,t,l,mouth='o' if t>tv else 'grin',ph=i,L=(-176,-300),R=(182,-300)) for i,(x,y,l) in enumerate(((130,1400,'UT'),(950,1400,'LA'),(210,1010,'RÉ'),(870,1010,'SOL')))]; notes(c,t,540,900,9,460,360,1,.9)
        if t>tv: confetti(c,t,46); flash(c,t-tv,.14)
        T_(c,'POUR QU\'ON CHANTE...' if t<tv else 'À PLEINE VOIX ! »',345,(v if t<tv else t-tv)/.2,98 if t<tv else 118)
def s14(c,t,d):
    te=at(13,'et')-.1; cam(c,1.0+(.05*t/d if t<te else .12+.05*(t-te)),540,950); decor(c,'choeur')
    if t<te:
        rayons(c,540,800,t,'#FFF6C8',50); moine(c,540,1300,1.1,t,2,barbe=None,hc='#7A4B2E',top='#6E7FB0',mouth='smile' if t<at(13,'devait') else 'smallo',sueur=t>at(13,'devant'),look=(.5*math.sin(t*3),.2),L=(-60,-130),R=(60,-130),objR=lambda c:(c.translate(-60,0),feuille_(c,.62)))
        for i in range(6): g(c,90+i*180,1500-(i%2)*20,.62,t,top=['#C8433F','#4C8FC9','#E9C46A'][i%3],hair=['court','long','chignon'][i%3],hc=['#3A2A2C','#7A4B2E','#B9B7C2'][i%3],dos=True,ph=i)
        T_(c,'ON RACONTE QUE...' if t<at(13,'devait') else 'TOUT LE MONDE ATTEND',345,(t if t<at(13,'devait') else t-at(13,'devait'))/.2,104 if t<at(13,'devait') else 90,'#FFFFFF')
    else:
        v=t-te; moine(c,540,1420,1.25,t,2,barbe=None,hc='#7A4B2E',top='#6E7FB0',mouth='o',rouge=.45,sueur=True,wide=1.3,brow=1,blink=False,look=(0,.2),L=(-70,-215),R=(70,-215)); grenouille(c,845,1400,.95,t); q=pop((t-at(13,'plus')+.1)/.18); c.save(); c.translate(640,660); c.scale(q,q); c.rotate(-5+3*math.sin(t*20)); bulle(c,'COUAC !',0,0,1,100,tail=(-70,190)); c.restore(); T_(c,'PLUS DE VOIX !',345,v/.2,128,'#FF9A9A'); flash(c,v,.1)
def s15(c,t,d):
    tp=at(14,'portait')-.1; te=at(14,'elle')-.1; cam(c,1.0+.04*t/d+.008*hop(t),540,960); decor(c,'scene_'); rayons(c,640,850,t,'#FFE9A8',56); L_=['LÉ','TO','SA','LU','NO','MA','JU','IN']; i=int(t/.34)%8
    S(c,710,1410-22*hop(t),1.45,t,'?' if t<tp else L_[i],h=list(COL.values())[i%8] if t>tp else '#FFFFFF',mouth='grin',look=(-.2,0),L=(-200,-300),R=(206,-300)); gars(c,240,1410,1.0,t,mouth='talk' if t<d-1.5 else 'grin',look=(.5,-.3),wide=1.1,R=(150,-270),L=(-110,-110)); confetti(c,t,30)
    T_(c,'ET TOI ?' if t<tp else('LA NOTE « TON PRÉNOM »' if t<te else 'ÉCRIS TA NOTE !'),345,(t if t<tp else(t-tp if t<te else t-te))/.2,140 if t<tp else(84 if t<te else 118),'#FFE14D' if t<te else '#FFFFFF')
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15]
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
