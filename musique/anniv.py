"""« Joyeux anniversaire » : la chanson qui rapportait 2 millions par an.
Usage : python3 anniv.py <voix> <travail> image|video [scenes]"""
import sys,os,subprocess,wave,math,numpy as np,skia
from multiprocessing import Pool
from outils import *
import moteur
VOIX,TR,MODE=(sys.argv+['voix','tr','rien'])[1:4] if len(sys.argv)>3 else ('voix','tr','rien')
ETIQ="L'HISTOIRE D'UNE CHANSON"; TP=1.09
# (coupe de tete en s, "mot debut_ms|..." mesures sur la voix brute)
B=[(.12,"Joyeux 200|anniversaire 600|rapportait 1300|deux 1800|millions 2000|de 2300|dollars 2400|par 2700|an_! 2950"),
(.06,"Dans 100|un 400|film, 500|la 1160|chanter 1300|pouvait 1800|coûter 2000|plus 2300|de 2450|dix 2600|mille 2800|dollars. 3080"),
(.11,"Alors, 130|des 888|restaurants 1100|inventaient 1600|leur 2030|propre 2220|chanson, 2600|pour 3321|ne 3430|pas 3530|payer_! 3700"),
(.10,"Mais 150|au 300|fait, 400|qui 1020|l'a 1130|inventée_? 1330"),
(.12,"États-Unis, 144|1893. 1071|Deux 2893|sœurs_: 3130|Patty, 3480|maîtresse 4193|en 4560|maternelle, 4680|et 5587|Mildred, 5750|pianiste. 6654"),
(.10,"Leur 127|chanson 400|ne 700|parle 820|pas 1100|d'anniversaire_: 1230|elle 2000|dit 2130|juste 2260|bonjour 2500|aux 2880|enfants_! 3000"),
(.14,"Puis 167|on 300|change 420|les 700|paroles, 820|on 1501|garde 1620|l'air, 1900|et 2480|il 2600|fait 2700|le 2820|tour 2920|du 3180|monde. 3280"),
(.11,"Presque 133|cent 500|ans 790|plus 940|tard, 1100|une 1700|grosse 1900|société 2200|rachète 2800|les 3180|droits, 3300|et 3865|fait 3990|payer. 4120"),
(.11,"Un 132|jour, 260|une 900|réalisatrice 1100|tourne 1900|un 2200|film 2320|sur 2600|cette 2800|chanson. 3000|On 3712|lui 3880|réclame 4000|1500 4320|dollars_! 4980"),
(.10,"Elle 127|attaque 400|en 700|justice. 820|Et 2015|là, 2180|dans 2670|un 2900|vieux 3000|livre 3300|de 3620|chansons, 3800|une 4695|seule 4900|ligne 5200|est 5470|floue. 5580|Bizarre... 6448"),
(.10,"Ses 180|avocats 400|trouvent 700|une 1000|édition 1120|plus 1500|ancienne. 1780|La 2567|ligne 2780|est 3080|lisible, 3220|et 3900|il 4030|n'y 4200|a 4330|aucune 4541|mention 4900|de 5300|droits 5400|d'auteur_! 5620"),
(.06,"En 100|2015, 220|le 1200|juge 1400|tranche_: 1700|la 2100|société 2220|n'a 2600|jamais 2800|eu 3180|les 3300|droits 3420|sur 3700|ces 3880|paroles_! 4000"),
(.06,"Elle 100|accepte 230|de 600|rendre 720|14 1000|millions. 1500|Et 2020|la 2350|chanson 2500|est 2880|enfin 3000|à 3270|tout 3360|le 3480|monde_! 3560"),
(.06,"Et 100|toi, 220|tu 773|la 860|chantes 980|juste, 1250|ou 1894|complètement 2020|faux_? 2480")]
def clipdur(i):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); return w.getnframes()/w.getframerate()
N=len(B); CD=[clipdur(i) for i in range(N)]
DEB=[.05]+[.15]*(N-1); QUE=[.28]*(N-1)+[1.25]
SD=[math.ceil((DEB[i]+CD[i]+QUE[i])*30)/30 for i in range(N)]; ST=[sum(SD[:i]) for i in range(N+1)]
def cale(i):
    ld,s=B[i]; ws=[z.rsplit(' ',1) for z in s.split('|')]; d=[DEB[i]+max(0,(float(b)/1000-ld)/TP) for a,b in ws]
    return [[d[j],(d[j+1] if j+1<len(ws) else DEB[i]+CD[i]+.25),ws[j][0].replace('_',' ')] for j in range(len(ws))]
MO=[cale(i) for i in range(N)]; MO[0][0][0]=0
def at(i,mot,k=0): return [a for a,b,w in MO[i] if w.lower().startswith(mot.lower())][k]
# ------------------------------------------------------------------ personnages de la video (inventes)
def patron(c,x,y,s,t,**k):
    g(c,x,y,s,t,**{**dict(top='#3A3F5C',bas='#2B2A38',cravate='#C8433F',hair='cotes',hc='#6A5648',barbe='moustache',bc='#6A5648',hat='mou',hatc=('#2B2A38','#C8433F'),pieds='#2B2A38',ph=2),**k})
def realis(c,x,y,s,t,**k):
    g(c,x,y,s,t,**{**dict(top='#E8743B',raye='#FFD9A0',bas='#33466F',hair='long',hc='#3A2A2C',lun='#C8433F',cils=True,ph=1),**k})
def patty(c,x,y,s,t,**k):
    g(c,x,y,s,t,**{**dict(top='#9C7BC4',jupe='#6B4F94',hair='chignon',hc='#7A4B2E',cils=True,cravate='#FFFFFF',pieds='#3A2A35'),**k})
def mildred(c,x,y,s,t,**k):
    g(c,x,y,s,t,**{**dict(top='#5E9B8A',jupe='#3F7466',hair='boucles',hc='#B5593A',cils=True,cravate='#FFE9A8',pieds='#3A2A35',ph=1.7),**k})
def enfant(c,x,y,s,t,i,**k):
    g(c,x,y,s,t,**{**dict(top=['#E98B7B','#8FC1E8','#FFD35C','#8FCB8A','#C9A0DC','#FFFFFF'][i%6],bas='#6A5648',hair=['couettes','court','frange','long','raide','boucles'][i%6],hc=['#C4653F','#3A2A2C','#7A4B2E','#D9A35C','#4A3328','#2B2430'][i%6],cils=i%6 in(0,3,5),jupe='#7B5B8C' if i%6 in(0,3,5) else None,ph=i*1.3,pieds='#4A3328'),**k})
JUGE=dict(top='#2B2A38',soutane=True,hair='boucles',hc='#EDE9E4',lun='#4A4E5C')
# ------------------------------------------------------------------ objets
def billet(c,x,y,s=1,a=0,fl=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s*fl); rr(c,-62,-32,124,64,8,'#8FCB7A',5); rr(c,-50,-21,100,42,6,'#C6E8B0',3,'#4C8A46'); text(c,'$',0,16,44,'#2F6B34'); c.restore()
def pluie_billets(c,t,n=16,v=420,y1=1300):
    for i in range(n):
        x=(i*211.7)%1000+40+36*math.sin(t*3+i); y=((i*307)%1500+t*(v+i%5*60))%1500-120
        if y<y1: billet(c,x,y,.72+.16*(i%3),30*math.sin(t*2.6+i*1.9),.45+.55*abs(math.cos(t*4+i)))
def gateau(c,x,y,s,t,n=5,allume=True):
    c.save(); c.translate(x,y); c.scale(s,s); ov(c,0,6,250,34,'#FFFFFF')
    rr(c,-200,-130,400,136,22,'#F7B7C8'); rr(c,-150,-230,300,110,20,'#FFF3DC')
    for w,y0,k in((200,-130,'#FFFFFF'),(150,-230,'#FF8FA8')):
        p=f'M {-w} {y0+20} '; m=6
        for i in range(m): a=-w+2*w*i/m; b=-w+2*w*(i+1)/m; p+=f'Q {(a+b)/2} {y0+72} {b} {y0+24} '
        svg(c,p+f'L {w} {y0} L {-w} {y0} Z',k,5)
    for i in range(6): ov(c,-165+i*66,-28,13,13,['#FFD35C','#8FC1E8','#8FCB8A'][i%3],4)
    for i in range(n):
        q=(i-(n-1)/2)*(250/n); rr(c,q-9,-292,18,64,5,['#8FC1E8','#FFD35C','#8FCB8A'][i%3],4)
        if allume: f=5*math.sin(t*13+i*2); svg(c,f'M {q-13} -300 Q {q-15} -326 {q+f} -348 Q {q+15} -326 {q+13} -300 Q {q} -290 {q-13} -300 Z','#FFB23C',4); ov(c,q,-306,5,8,'#FFF3C9',0)
    c.restore()
def etiq_prix(c,x,y,s,txt,a=0,h='#FFE14D',tc='#C8433F',u=1):
    k=pop(u)
    if k<=0: return
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s*k,s*k); w=max(font(90).measureText(txt)+110,300)
    poly(c,[(-w/2-70,0),(-w/2,-82),(w/2,-82),(w/2,82),(-w/2,82)],h,8); ov(c,-w/2-22,0,15,15,'#FFFFFF',6); text(c,txt,14,33,90,tc); c.restore()
def facture(c,h,txt='FACTURE'):
    rr(c,-88,0,176,h,6,'#FFFFFF',5); text(c,txt,0,42,31,'#C8433F'); y=66
    while y<h-22: c.drawLine(-66,y,30,y,line('#8E8B99',5)); c.drawLine(48,y,66,y,line('#C8433F',5)); y+=24
def camera(c,x,y,s,t,d=1):
    c.save(); c.translate(x,y); c.scale(s*d,s)
    for q in(-80,0,80): c.drawLine(0,-250,q,0,line(OUT,20)); c.drawLine(0,-250,q,0,line('#8A5A3A',10))
    for q,r in((-52,58),(46,48)): 
        ov(c,q,-428,r,r,'#4A4E5C'); [ov(c,q+math.cos(t*4+a)*r*.55,-428+math.sin(t*4+a)*r*.55,9,9,'#D7DCE4',3) for a in(0,2.1,4.2)]
    rr(c,-110,-384,210,136,16,'#5A6078'); poly(c,[(100,-350),(160,-384),(160,-250),(100,-284)],'#2B2A38'); ov(c,-66,-318,15,15,'#FF4A4A' if math.sin(t*9)>0 else '#8E2F3C',5); c.restore()
def clap(c,u=0):
    c.save(); rr(c,-84,-60,168,112,8,'#2B2A38',5); [c.drawLine(-64,-22+q*26,64,-22+q*26,line('#FFFFFF',4)) for q in range(3)]
    c.translate(-84,-62); c.rotate(-28*u); rr(c,0,-30,170,28,5,'#FFFFFF',5); [poly(c,[(14+q*42,-28),(34+q*42,-28),(24+q*42,-4),(4+q*42,-4)],OUT,0) for q in range(4)]; c.restore()
def piano(c,x,y,s,t,joue=True):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-230,-420,460,420,14,'#8A5A3A',7); rr(c,-206,-392,412,130,8,'#A87048',5); rr(c,-110,-376,220,104,6,'#FFFDF8',5)
    for j in range(3): c.drawLine(-94,-352+j*28,94,-352+j*28,line('#8E8B99',3))
    for i in range(5): note(c,-80+i*38,-330+18*math.sin(i*2),.34,OUT,0,0,2)
    rr(c,-250,-250,500,66,8,'#6E4634',6); rr(c,-232,-240,464,42,4,'#FFFFFF',4)
    for i in range(1,14): c.drawLine(-232+i*33.1,-240,-232+i*33.1,-198,line(OUT,3))
    for i in range(13):
        if i%7 not in(2,6): rr(c,-232+(i+1)*33.1-9,-240,18,25,2,OUT,0)
    if joue: k=int(t*6)*5%14; c.drawRect(skia.Rect.MakeXYWH(-230+k*33.1,-238,29,38),fill('#FFD35C',190))
    for q in(-210,180): rr(c,q,-184,30,184,6,'#6E4634',5)
    c.restore()
def loupe(c,x,y,r,a=40):
    c.save(); c.translate(x,y); c.rotate(a); c.drawLine(0,r,0,r+190,line(OUT,46)); c.drawLine(0,r,0,r+190,line('#8A5A3A',32)); c.drawCircle(0,0,r,fill('#D8F2FC',60)); c.drawCircle(0,0,r,line(OUT,34)); c.drawCircle(0,0,r,line('#E9C46A',20)); c.drawArc(skia.Rect.MakeLTRB(-r*.7,-r*.7,r*.7,r*.7),190,60,False,line('#FFFFFF',10,200)); c.restore()
def partition(c,w,h,t,titre_='',flou=False,ligne='',mention=False,vieux=True,surl=0):
    """page de recueil centree en (0,0)"""
    rr(c,-w/2,-h/2,w,h,10,'#F3E2B8' if vieux else '#FFFDF8',7); random.seed(int(w)); [c.drawCircle(random.uniform(-w*.4,w*.4),random.uniform(-h*.4,h*.4),random.uniform(20,50),fill('#D9BE8C',60)) for _ in range(5)] if vieux else None
    text(c,titre_,0,-h/2+66,48,'#3B2A2E',mx=w-60)
    ly=-h/2+124
    if surl>0: rr(c,-w/2+26,ly-40,(w-52)*surl,58,10,fill('#FFE14D',190),0)
    if ligne:
        if flou:
            p=skia.Paint(AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,11)); p.setColor(col('#3B2A2E')); f=font(33); W_=f.measureText(ligne); k=min(1,(w-80)/W_); c.save(); c.scale(k,k); c.drawString(ligne,-W_/2,ly/k,f,p); c.restore()
        else: text(c,ligne,0,ly,33,'#3B2A2E',mx=w-80)
    n=int((h-230)//130)
    for j in range(n):
        y0=-h/2+190+j*130
        for i in range(5): c.drawLine(-w/2+36,y0+i*15,w/2-36,y0+i*15,line('#8A6B4E',3,190))
        m=int((w-120)//74)
        for i in range(m): note(c,-w/2+74+i*74,y0+[60,60,45,60,30,38,60,60,45,60,15,30][(i+j*6)%12]+2,.46,'#3B2A2E',0,0,2)
def coffre(c,x,y,s,u=0):
    """u=1 : ouvert"""
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-190,-380,380,380,22,'#6A7288',8); rr(c,-154,-344,308,308,10,'#2B2A38',6)
    if u>.02: c.drawCircle(0,-190,300,radial(0,-190,300,'#FFE9A8',int(170*u)))
    c.save(); c.translate(-154,0); c.scale(max(.12,1-.88*u),1); rr(c,0,-344,308,308,10,'#8E97AE',7); ov(c,170,-190,64,64,'#5A6078',7); [c.drawLine(170,-190,170+math.cos(a)*58,-190+math.sin(a)*58,line('#D7DCE4',12)) for a in(.5,2.07,3.64,5.21)]; c.restore(); c.restore()
def marteau(c,a=0): 
    c.save(); c.rotate(a); c.drawLine(0,10,0,-130,line(OUT,26)); c.drawLine(0,10,0,-130,line('#A87048',15)); rr(c,-74,-196,148,78,14,'#8A5A3A',6); [rr(c,q,-200,18,86,6,'#E9C46A',4) for q in(-52,34)]; c.restore()
def sac(c,x,y,s,a=0):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); svg(c,'M -40 -150 Q -130 -70 -110 0 Q 0 26 110 0 Q 130 -70 40 -150 Z','#C9A56A',7); svg(c,'M -56 -190 Q 0 -160 56 -190 L 36 -146 L -36 -146 Z','#C9A56A',6); c.drawLine(-42,-148,42,-148,line('#8A5A3A',12)); text(c,'$',0,-28,100,'#4C6B34'); c.restore()
def globe(c,x,y,r,t):
    ov(c,x,y,r,r,'#5AB0E6',8); c.save(); p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r)); c.clipPath(p,True)
    for i in range(6):
        q=((i/6*4+t*.9)%4-1.0)*r*1.25; X=x+q-r*.6; Y=y+[-.45,.2,-.1,.5,-.6,.35][i]*r; z=r*[.42,.36,.5,.3,.34,.42][i]
        svg(c,f'M {X-z} {Y} Q {X-z*.6} {Y-z*.8} {X} {Y-z*.5} Q {X+z*.9} {Y-z*.7} {X+z*.8} {Y+z*.1} Q {X+z*.3} {Y+z*.8} {X-z*.2} {Y+z*.5} Q {X-z*.8} {Y+z*.6} {X-z} {Y} Z','#7CC46A',5)
    c.drawArc(skia.Rect.MakeLTRB(x-r*.8,y-r*.8,x+r*.8,y+r*.8),195,60,False,line('#FFFFFF',14,150)); c.restore(); c.drawCircle(x,y,r,line(OUT,8))
def nappe_(c,y,h='#D9534F'):
    svg(c,f'M -20 {y} L 1100 {y} L 1100 1960 L -20 1960 Z',h,7); p=f'M -20 {y} L 1100 {y} L 1100 {y+50} '
    for i in range(8): x=1100-i*140; p+=f'Q {x-70} {y+110} {x-140} {y+50} '
    svg(c,p+'Z','#FFFDF8',6)
def lettres(c,s,x,y,sz,t,cols,amp=10):
    f=font(sz); W_=sum(f.measureText(q)+4 for q in s); X=x-W_/2
    for i,q in enumerate(s): w=f.measureText(q); text(c,q,X+w/2,y+amp*math.sin(t*6+i*.8),sz,cols[i%len(cols)],20); X+=w+4
# ------------------------------------------------------------------ decors
def fete(c):
    moteur.salon(c)
    for d in(0,1):
        svg(c,f'M {d*540} 210 Q {d*540+270} 380 {d*540+540} 210',None,6,'#8A5A3A')
        for i in range(9): u=i/8; x=d*540+540*u; y=210+4*85*u*(1-u); poly(c,[(x-28,y),(x+28,y),(x,y+58)],['#E6483D','#FFD35C','#4C8FC9','#8FCB8A'][i%4],4)
def studio(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#2A2740','#4A4468'])); planches(c,1200,'#6E5A6A','#40344A')
    rr(c,120,520,840,690,8,'#F2C48D',8); 
    for x in range(150,950,80): c.drawLine(x,526,x,1204,line('#FFFFFF',12,70))
    rr(c,410,600,260,240,8,'#8A5A3A'); rr(c,430,620,220,200,4,grad(620,820,['#8ED0F2','#FDEBC8']),4)
    for x,d in((90,1),(990,-1)):
        c.drawLine(x,300,x,1240,line(OUT,18)); c.drawLine(x,300,x,1240,line('#8E97AE',9)); poly(c,[(x,300),(x+d*420,1200),(x+d*120,1200)],fill('#FFF3C9',46),0); c.save(); c.translate(x,300); c.rotate(-24*d); rr(c,-60,-54,120,104,14,'#4A4E5C',7); rr(c,-46,40,92,20,6,'#FFF3C9',5); c.restore()
def resto(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#B5443C','#E0764A']))
    for i in range(10): c.drawRect(skia.Rect.MakeXYWH(i*108+(0),880,54,330),fill('#FFFFFF',40))
    rr(c,-20,860,1120,24,0,'#FFE9C8'); 
    for y in range(3):
        for x in range(12): c.drawRect(skia.Rect.MakeXYWH(x*92-6,1190+y*0,92,8),fill(OUT))
    c.drawRect(skia.Rect.MakeLTRB(0,1200,W,H),fill('#FFF3DC'))
    y=1200;h=60;j=0
    while y<H:
        for x in range(-6,8): 
            if (x+j)%2: k0=(y-900)/300; k1=(y+h-900)/300; poly(c,[(540+x*150*k0,y),(540+(x+1)*150*k0,y),(540+(x+1)*150*k1,y+h),(540+x*150*k1,y+h)],'#C8433F',0)
        y+=h; h*=1.25; j+=1
    c.drawLine(0,1200,W,1200,line(OUT,6))
    for x in(180,540,900): c.drawLine(x,190,x,330,line(OUT,8)); svg(c,f'M {x-90} 410 Q {x-80} 320 {x} 320 Q {x+80} 320 {x+90} 410 Z','#FFD35C',7); c.drawCircle(x,440,190,radial(x,440,190,'#FFF3C9',130))
    for x,k in((60,'#8FC1E8'),(760,'#8FCB8A')): rr(c,x,560,260,200,10,'#5A3A2E',7); rr(c,x+20,580,220,160,4,k,4); ov(c,x+130,668,66,40,'#FFFFFF',5); ov(c,x+130,660,42,24,'#F0B23C',4)
def ecole_ext(c):
    collines(c); c.drawRect(skia.Rect.MakeLTRB(0,1040,W,H),grad(1040,H,['#A9D27F','#6EA653'])); c.drawLine(0,1040,W,1040,line(OUT,5))
    svg(c,'M 470 1130 L 640 1130 Q 700 1400 900 1960 L 180 1960 Q 400 1400 470 1130 Z','#E8D3AE',6)
    rr(c,260,760,560,380,6,'#C8543F',7)
    for y in range(790,1130,34):
        for x in range(270+(y//34%2)*30,800,60): c.drawLine(x,y,x+34,y,line('#8E3428',4,150))
    poly(c,[(210,770),(330,600),(750,600),(870,770)],'#5A4A5C',7); rr(c,470,470,140,150,6,'#FFF6E6',7); poly(c,[(446,476),(540,370),(634,476)],'#5A4A5C',7)
    rr(c,478,900,124,240,10,'#6E4634',6); ov(c,582,1024,9,9,'#FFD35C',3)
    for x in(310,660): rr(c,x,850,120,160,8,'#FFFFFF',6); rr(c,x+12,862,96,136,4,'#BFE3F5',4); c.drawLine(x+60,862,x+60,998,line('#FFFFFF',8)); c.drawLine(x+12,930,x+108,930,line('#FFFFFF',8))
def classe(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#F6E3C5','#EBC99A'])); rr(c,-20,1000,1120,210,0,'#A87048',6); [c.drawLine(x,1006,x,1204,line('#7A4F38',5)) for x in range(40,W,90)]; planches(c,1205,'#C98F5F','#8A5A3C')
    rr(c,220,470,640,400,12,'#8A5A3A',8); rr(c,244,494,592,352,6,'#35654F',5); rr(c,240,868,600,20,6,'#A87048',5)
    for x in(30,900): rr(c,x,500,150,300,10,'#FFFFFF',6); rr(c,x+14,514,122,272,4,grad(514,786,['#8ED0F2','#FDEBC8']),4); c.drawLine(x+75,514,x+75,786,line('#FFFFFF',9)); c.drawLine(x+14,650,x+136,650,line('#FFFFFF',9))
    for i in range(9): x=i*135; svg(c,f'M {x} 210 Q {x+67} 270 {x+135} 210',None,5); ov(c,x+67,262,26,26,['#E98B7B','#8FC1E8','#FFD35C','#8FCB8A'][i%4],5)
def bureau_patron(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#3A3F5C','#6A6488'])); rr(c,90,420,900,620,10,'#2B2A38',8); c.save(); c.clipRect(skia.Rect.MakeLTRB(110,440,970,1020)); c.translate(0,-70); newyork(c,False); c.restore()
    for x in(396,684): c.drawLine(x,424,x,1036,line('#2B2A38',18))
    c.drawRect(skia.Rect.MakeLTRB(0,1190,W,H),grad(1190,H,['#8E3A48','#5A2432'])); c.drawLine(0,1190,W,1190,line(OUT,6)); rr(c,-20,1140,1120,52,0,'#2B2A38',5)
def tribunal(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#7A5238','#A8744C']))
    for x in(20,290,560,830): rr(c,x,440,230,520,8,'#946242',6); rr(c,x+26,470,178,460,6,'#A87048',4)
    for x in(-30,960): rr(c,x,200,150,1010,8,'#EFE3CB',7); [c.drawLine(x+q,250,x+q,1180,line('#CDB48C',7)) for q in(40,75,110)]; rr(c,x-20,200,190,54,10,'#FFF6E6',6)
    ov(c,540,520,96,96,'#E9C46A',7); c.drawLine(540,470,540,575,line(OUT,8)); c.drawLine(484,492,596,492,line(OUT,8)); [svg(c,f'M {x-26} 535 Q {x} 566 {x+26} 535 Z','#FFF3C9',5) or c.drawLine(x,492,x,535,line(OUT,4)) for x in(488,592)]
    planches(c,1205,'#8A5A3C','#553624')
def biblio(c):
    c.drawRect(skia.Rect.MakeWH(W,H),fill('#5A3A2E')); random.seed(21)
    for j in range(7):
        y=330+j*150; x=-10
        while x<W:
            w=random.uniform(26,58); h=random.uniform(84,124); 
            if random.random()<.92: rr(c,x,y-h,w,h,5,random.choice(['#B5443C','#3F7466','#C99A3A','#4A5A8C','#7A5A8C','#D8C39A','#8E3A48']),4); c.drawLine(x+6,y-h+22,x+w-6,y-h+22,line('#FFE9A8',4))
            x+=w+3
        rr(c,-20,y,1120,24,0,'#8A5A3A',6)
    planches(c,1240,'#8A5A3C','#553624'); c.drawCircle(540,800,700,radial(540,800,700,'#FFC96B',90))
moteur.DEC.update(fete=fete,studio=studio,resto=resto,ecole_ext=ecole_ext,classe=classe,bureau_patron=bureau_patron,tribunal=tribunal,biblio=biblio)
# ------------------------------------------------------------------ scenes
C4=('#FFE14D','#FF9DB5','#8FE0FF','#B6F09A')
def s1(c,t,d):
    cam(c,1.0+.05*t/d,540,960); decor(c,'fete'); tm=at(0,'deux')-.1; pluie_billets(c,t+1.2,10 if t<tm else 26,430,1300)
    perso(c,190,1330,.98,'mamie',t,mouth='o' if math.sin(t*12)>0 else 'grin',look=(.6,.1),L=(-120,-250),blink=False)
    h=lerp(230,640,ease(t/1.6)); patron(c,915,1330,1.0,t,look=(-.7,.1),mouth='grin',L=(-178,-168+12*math.sin(t*9)),objL=lambda c:(c.translate(-72,-44),c.scale(.95,.95),facture(c,h)),blink=False)
    perso(c,500,1200,1.02,'garcon',t,look=(.6 if t>.4 else 0,.1),mouth='o',wide=1.22,brow=1,blink=False,L=(-130,-300+20*math.sin(t*10)),R=(130,-300-20*math.sin(t*10)))
    nappe_(c,1290); gateau(c,430,1345,.80,t)
    notes(c,t+.5,300,620,4,220,240,.7)
def t1(c,t):
    titre(c,'2 MILLIONS $',330,1 if t<at(0,'deux') else .5+(t-at(0,'deux'))/.25,128); titre(c,'PAR AN !?',462,1,92,'#FFFFFF')
def s2(c,t,d):
    tc=at(1,'chanter')-.1; tp=at(1,'plus')-.1; e=t>tp; q=10*math.sin(t*50)*max(0,1-(t-tp)*3) if e else 0
    c.translate(q,0); cam(c,1.02+.05*t/d,540,980); decor(c,'studio')
    enfant(c,385,1215,.68,t,1,mouth='o' if t>tc and math.sin(t*14)>0 and not e else('grin' if not e else 'o'),look=(.3,.2) if not e else (0,-.6),wide=1.2 if e else 1); enfant(c,695,1215,.68,t,0,mouth='o' if t>tc and math.sin(t*14+1)>0 and not e else('grin' if not e else 'o'),look=(-.3,.2) if not e else(0,-.6),wide=1.2 if e else 1)
    rr(c,400,1130,280,24,8,'#8A5A3A'); [rr(c,x,1150,20,90,4,'#8A5A3A',5) for x in(420,640)]; gateau(c,540,1130,.52,t,3)
    if t>tc and not e: notes(c,t,540,960,6,300,330,.7)
    camera(c,950,1440,.92,t,-1)
    g(c,165,1420,.98,t,top='#5E9B4C',bas='#6A5648',hair='court',hc='#D9A35C',hat='casquette' if 0 else None,echarpe='#C8433F',look=(.5,-.3) if not e else(.2,-.7),mouth='talk' if not e else 'o',wide=1 if not e else 1.24,brow=1 if e else 0,R=(140,-280),objR=lambda c:(c.translate(20,-50),c.scale(.8,.8) or clap(c,abs(math.sin(t*5)) if t<.9 else .2)),L=(-110,-300) if e else None,blink=False,sueur=e)
    if t<tp: titre(c,'DANS UN FILM...',330,(t-.05)/.25,104,'#FFFFFF')
    else: etiq_prix(c,560,380,1.2,'+ 10 000 $',-5,u=(t-tp)/.25)
    flash(c,t-tp)
def s3(c,t,d):
    tr=at(2,'inv')-.1; tp=at(2,'pour')-.1; cam(c,1.02+.05*t/d,540,980); decor(c,'resto'); w=6*math.sin(t*9)
    for i,(x,h,hc) in enumerate(((130,'court','#3A2A2C'),(375,'chignon','#C4653F'),(620,'frange','#7A4B2E'))):
        q=(math.sin(t*14+i)+1)/2; j=abs(math.sin(t*8+i))*24 if t>tr else 0; ch=t>tp
        g(c,x,1255-j,.80,t,top='#FFFDF8',gilet='#2C9C9A',cravate='#C8433F',bas='#2B2A38',hair=h,hc=hc,cils=i==1,hat='tam' if False else None,mouth=('o' if math.sin(t*13+i*2)>0 else 'grin') if not ch else 'smile',look=(.7,.25),tilt=w*(1 if i%2 else -1) if not ch else 0,L=(-40-50*q,-210),R=(40+50*q,-210) if not(ch and i==1) else (26,-232),ph=i,blink=False if not ch else (math.sin(t*2)>.6 and i==2))
    # client
    perso(c,915,1430,.98,'garcon',t,look=(-.6,-.3),mouth='flat' if t<tp else 'grin',wide=1.15,blink=False,L=(-110,-110),R=(110,-110),sueur=t<tp)
    nappe_(c,1385,'#2C7C8C'); gateau(c,560,1425,.50,t,1)
    if t<tr: titre(c,'AU RESTO',560-250,(t-.05)/.25,120,'#FFFFFF')
    elif t<tp: titre(c,'« NOTRE CHANSON\nÀ NOUS ! »',300,(t-tr)/.25,92); notes(c,t,540,820,9,470,330,.85)
    else:
        titre(c,'0 $',350,(t-tp)/.25,190,'#B6F09A'); 
    flash(c,t-tp)
def s4(c,t,d):
    decor(c,'nuit_titre'); tq=at(3,'qui')-.08; notes(c,t,540,1000,6,460,700,.7,.3,('#FFFFFF','#FFD35C'))
    for i,(x,y) in enumerate(((170,720),(910,740),(240,980),(850,990))): k=pop((t-.1-i*.12)/.25); text(c,'?',x,y+16*math.sin(t*6+i),150*k+1,'#FFE14D',22*k)
    perso(c,540,1405,1.2+.06*pop((t-tq)/.25),'garcon',t,look=(.7*math.sin(t*4),-.5),mouth='smallo' if t<tq else 'o',wide=1.12,brow=1,R=(64,-196),L=(-60,-120),blink=False)
    gateau(c,540,640,.58,t,3); titre(c,'QUI L\'A INVENTÉE ?',370,(t-tq+.15)/.25,104,'#FFFFFF')
def s5(c,t,d):
    t2=at(4,'Deux')-.12; tm=at(4,'et')-.1; tp=at(4,'pianiste')-.1
    if t<t2:
        cam(c,1.0+.10*t/t2,540,940); decor(c,'ecole_ext'); c.save(); c.translate(540,486); c.rotate(22*math.sin(t*7)); svg(c,'M -34 80 Q -30 10 0 8 Q 30 10 34 80 Z','#E9C46A',6); ov(c,0,86,11,11,'#8A5A3A',4); c.restore()
        for i in range(5): enfant(c,(-160+i*250+t*250)%1400-160,1400 if i%2 else 1250,.78 if i%2 else .56,t,i,walk=13,look=(.7,-.2),mouth='grin',L=(-120,-230),R=(120,-230),blink=False)
        titre(c,'ÉTATS-UNIS',330,(t-.05)/.25,116,'#FFFFFF'); titre(c,'1893',540,(t-at(4,'1893'))/.25,210); return
    v=t-t2
    if t<tm:
        cam(c,1.0+.05*v,540,980); decor(c,'classe'); text(c,'1 + 1 = 2',540,640,84,'#FFFFFF'); text(c,'2 + 2 = 4',540,770,84,'#FFFFFF')
        u=ease((t-at(4,'Patty')+.1)/.35); mx=lerp(735,1330,u)
        patty(c,lerp(345,470,u),1330,1.06,t,look=(.4*(1-u),0),mouth='talk' if u>.5 else 'grin',R=(150,-330) if u>.5 else(96,-150),objR=(lambda c:(c.drawLine(0,0,80,-190,line(OUT,16)),c.drawLine(0,0,80,-190,line('#A87048',8)))) if u>.5 else None,blink=False); mildred(c,mx,1330,1.06,t,look=(-.4,0),mouth='grin',L=(-96,-150),blink=False)
        if u<.5: titre(c,'DEUX SŒURS',400,(v-.05)/.25,120)
        else:
            for i in range(4): enfant(c,120+i*280,1440,.62,t,i+2,dos=True)
            bulle(c,'PATTY',760,960,(t-at(4,'Patty'))/.25,72,(620,1020)); titre(c,'MAÎTRESSE',400,(t-at(4,'ma'))/.25,120)
        flash(c,v); return
    v=t-tm; cam(c,1.05+.05*v,540,1000); decor(c,'maison_m'); piano(c,720,1330,1.05,t); mildred(c,330,1390,1.14,t,look=(.7,.1),mouth='smile' if t<tp else 'grin',L=(130,-190+16*math.sin(t*12)),R=(196,-205-16*math.sin(t*12+1)),tilt=3*math.sin(t*4),blink=False)
    notes(c,t,700,860,8,330,420,.9); bulle(c,'MILDRED',330,770,(t-at(4,'Mildred'))/.25,72,(330,870)); titre(c,'PIANISTE',400,(t-tp)/.25,130); flash(c,v)
def s6(c,t,d):
    ta=at(5,"d'ann")-.1; tb=at(5,'elle')-.1; tj=at(5,'bonjour')-.05; b=t>tb
    cam(c,1.0+.07*t/d,540,1000); decor(c,'classe')
    if not b:
        gateau(c,540,820,.72,t,3) if t>.35 else text(c,'♪ ♫ ♪',540,710,130,'#FFFFFF'); croix(c,300,820,780,530,(t-ta)/.25,34); 
        if t>ta: croix(c,300,530,780,820,(t-ta-.15)/.25,34)
    else: notes(c,t,540,1000,8,440,420,.8); k=1+.05*math.sin(t*10); c.save(); c.translate(540,690); c.scale(k,k); text(c,'BONJOUR !',0,30,112*max(.01,pop((t-tj)/.25)) if t>tj else 1,'#FFE14D',0,mx=500); c.restore()
    patty(c,135,1165,.84,t,look=(.7,0),mouth='talk',R=(130,-300+24*math.sin(t*8)),blink=False); mildred(c,945,1165,.84,t,look=(-.7,0),mouth='talk',L=(-130,-300-24*math.sin(t*8)),blink=False)
    for i in range(4):
        j=abs(math.sin(t*8+i))*26 if b else 0; w_=60*math.sin(t*13+i)
        enfant(c,190+i*234,1425-j,.86 if i%2 else .92,t,[1,0,5,2][i],look=(.2*math.sin(t*3+i),-.3),mouth='grin' if b else 'smallo',R=(120+w_*.4,-300) if b else None,blink=None if not b else False)
    if t<tb: titre(c,'PAS D\'ANNIVERSAIRE !',385,(t-ta)/.25,100,'#FF7F5C')
    else: titre(c,'JUSTE BONJOUR !',385,(t-at(5,'juste')+.05)/.25,112,'#B6F09A')
def s7(c,t,d):
    tc=at(6,'change')-.05; tg=at(6,'garde')-.1; te=at(6,'et')-.1
    if t<te:
        cam(c,1.0+.05*t,540,900); decor(c,'bureau'); bougie(c,960,430,t); c.save(); c.translate(540,800); c.rotate(-2); rr(c,-400,-400,800,900,16,'#F6E4BC',7)
        for j in range(3):
            y=-230+j*240
            for i in range(5): c.drawLine(-350,y+i*22,350,y+i*22,line('#8A6B4E',4,180))
            for i in range(7): h_=(t>tg); z=8*math.sin(t*9+i+j) if h_ else 0; note(c,-300+i*100,y+[88,88,66,88,22,44,66][(i+j*2)%7]+z,.62,'#C8433F' if h_ and (int(t*9)+i)%3==0 else '#3B2A2E',0,0,3)
            u=ease((t-tc-j*.10)/.4); 
            c.save(); c.translate(900*u,260*u*u); c.rotate(40*u); rr(c,-340,y+118,680,66,12,'#FFFFFF',5); text(c,'BONJOUR...',0,y+168,50,'#5A6B8C'); c.restore()
            if u>.4: k=pop((u-.4)/.6); c.save(); c.translate(0,y+151); c.scale(k,k); rr(c,-340,-33,680,66,12,'#FFE14D',5); text(c,'ANNIVERSAIRE...',0,17,50,'#C8433F'); c.restore()
        c.restore()
        titre(c,'NOUVELLES PAROLES' if t<tg else 'MÊME AIR !',330,(t-(tc if t<tg else tg))/.25,96 if t<tg else 130); return
    v=t-te; decor(c,'nuit_titre'); cam(c,1.0+.05*v,540,960); globe(c,540,960,300,t*1.6)
    for i in range(8):
        a=t*2.2+i*math.pi/4; x=540+430*math.cos(a); y=960+130*math.sin(a); z=.8+.3*math.sin(a)
        if math.sin(a)>-.35 or abs(x-540)>300: gateau(c,x,y+40,.24*z,t,3) if i%2 else note(c,x,y,1.1*z,C4[i//2%4],i//2%2)
    for i in range(4): a=-math.pi/2+(i-1.5)*.52; enfant(c,540+math.cos(a)*298,960+math.sin(a)*298-abs(math.sin(t*8+i))*20,.40,t,i+1,mouth='grin',tilt=math.degrees(a)+90,L=(-120,-280),R=(120,-280),ombre=False,blink=False)
    titre(c,'LE TOUR DU MONDE',330,(v-.05)/.25,100,'#FFFFFF'); flash(c,v)
def s8(c,t,d):
    t2=at(7,'une')-.1; tr=at(7,'rach')-.1; tp=at(7,'et')-.1
    if t<t2:
        u=ease(t/(t2-.25)); cam(c,1.05+.08*u,540,960); decor(c,'ny_ciel'); an=int(round(lerp(1893,1988,u))); c.save(); c.translate(540,830); rr(c,-330,-230,660,470,26,'#FFFDF8',9); rr(c,-330,-230,660,110,26,'#C8433F',9); [ov(c,q,-230,20,36,'#8E97AE',6) for q in(-200,0,200)]; text(c,str(an),0,118,196,'#3B2A2E'); c.restore()
        for i in range(4): q=(t*2.2+i/4)%1; c.save(); c.translate(540+500*q*(1 if i%2 else -1),1000+300*q*q); c.rotate(200*q*(1 if i%2 else -1)); rr(c,-70,-50,140,100,8,fill('#FFFDF8',int(255*(1-q))),4); c.restore()
        titre(c,'PRESQUE 100 ANS\nPLUS TARD',330,(t-.05)/.25,100,'#FFFFFF'); return
    v=t-t2
    if t<tp:
        cam(c,1.0+.05*v,540,980); decor(c,'bureau_patron'); u=ease((t-tr)/.5); coffre(c,800,1400,1.02,1-u*.98)
        patron(c,330,1410,1.2,t,look=(.7 if t>tr else 0,0),mouth='grin',L=(-130,-260+20*math.sin(t*6)),objL=lambda c:billet(c,0,-26,.9,-12),R=(150,-240),blink=False)
        k=1-.5*u; c.save(); c.translate(lerp(560,800,u),lerp(1000,1190,u)-120*math.sin(math.pi*u)); c.scale(k,k); 
        if u<.97: note(c,-20,40,2.2,'#FFE14D',1,8*math.sin(t*8))
        c.restore(); titre(c,'UNE GROSSE SOCIÉTÉ' if t<tr else 'À MOI, LES DROITS !',340,(t-(t2 if t<tr else tr))/.25,98); flash(c,v); return
    v=t-tp; cam(c,1.0+.05*v,540,980); decor(c,'collines_p')
    rr(c,640,820,330,560,14,'#FFD35C',8); rr(c,610,790,390,54,12,'#C8433F',7); rr(c,680,880,250,200,10,'#BFE3F5',7); c.save(); c.clipRect(skia.Rect.MakeLTRB(684,884,926,1076)); patron(c,805,1286,.74,t,look=(-.8,.2),mouth='talk',ombre=False,blink=False); c.restore(); rr(c,680,1110,250,84,10,'#FFFFFF',6); text(c,'PÉAGE',805,1172,62,'#C8433F')
    c.save(); c.translate(660,1230); c.rotate(-3+2*math.sin(t*20)*max(0,1-v*3)); [rr(c,-660+q*82,-20,82,40,2,'#C8433F' if q%2 else '#FFFFFF',5) for q in range(8)]; c.restore()
    perso(c,190,1400,.92,'papi',t,look=(.8,0),mouth='sad',brow=1,blink=False,R=(110,-150),objR=lambda c:(c.scale(.3,.3),gateau(c,0,0,1,t,3))); enfant(c,440,1410,.80,t,0,look=(.7,-.2),mouth='o',wide=1.15,L=(-120,-260),blink=False)
    titre(c,'IL FAUT PAYER !',350,(v-.05)/.22,118); flash(c,v)
def s9(c,t,d):
    tt=at(8,'tourne')-.1; to=at(8,'On')-.1; t15=at(8,'1500')-.08
    if t<to:
        cam(c,1.0+.08*t/to,540,980); decor(c,'fete'); enfant(c,930,1290,.86,t,0,look=(-.4,.2),mouth='o' if math.sin(t*12)>0 else 'grin',L=(-110,-260),blink=False); enfant(c,690,1290,.82,t,2,look=(-.2,.3),mouth='grin'); nappe_(c,1300,'#4C8FC9'); gateau(c,815,1335,.52,t,4)
        camera(c,420,1440,.98,t); realis(c,190,1430,1.12,t,look=(.8,0),mouth='talk' if t>tt else 'grin',R=(150,-280),L=(-110,-150),objL=lambda c:(c.scale(.8,.8),clap(c,abs(math.sin(t*5)))),blink=False)
        titre(c,'UN FILM SUR\nCETTE CHANSON',320,(t-tt)/.25,100,'#FFFFFF')
        if t<tt: titre(c,'UN JOUR...',330,(t-.05)/.25,120,'#FFFFFF')
        return
    v=t-to; u=pop(v/.35); q=9*math.sin(t*48)*max(0,1-(t-t15)*3) if t>t15 else 0; c.translate(q,0); cam(c,1.05+.06*v,540,960); decor(c,'fete'); c.drawRect(skia.Rect.MakeWH(W,H),fill('#3A1A4A',90))
    realis(c,330,1405,1.24,t,look=(.7,-.2),mouth='o',wide=1.25,brow=1,L=(-150,-330),R=(140,-120),sueur=True,blink=False)
    c.save(); c.translate(lerp(1300,770,u),620); c.rotate(4+2*math.sin(t*4)); c.scale(2.05,2.05); facture(c,330,'FACTURE'); rr(c,-86,206,172,74,6,'#FFE14D',5); text(c,'1500 $',0,257,39*max(.02,pop((t-t15)/.25)),'#C8433F'); c.restore()
    c.save(); c.translate(lerp(1300,1010,u),1010); bras(c,120,150,-50,0,'#3A3F5C'); c.restore()
    titre(c,'1500 $ !',380,(t-t15)/.22,170); flash(c,t-t15)
def s10(c,t,d):
    t2=at(9,'Et')-.12; tl=at(9,'une')-.1; tf=at(9,'floue')-.1; tb=at(9,'Bizarre')-.12
    if t<t2:
        cam(c,1.0+.05*t,540,980); decor(c,'tribunal'); g(c,540,1130,.92,t,look=(.6*math.sin(t*3),.2),mouth='flat',ombre=False,**JUGE); rr(c,280,960,520,300,10,'#6E4634',8); rr(c,250,930,580,46,10,'#8A5A3A',7); rr(c,440,1030,200,140,8,'#E9C46A',5); text(c,'JUGE',540,1122,60,'#6E4634')
        realis(c,220,1410,1.08,t,look=(.9,0),mouth='talk',brow=-1,R=(190,-240+8*math.sin(t*14)),L=(-100,-150),blink=False); patron(c,850,1410,1.08,t,look=(-.9,0),mouth='flat',brow=1,L=(-90,-150),R=(90,-150),sueur=True,blink=False)
        titre(c,'PROCÈS !',370,(t-at(9,'attaque'))/.25,170); return
    v=t-t2
    if t<tb:
        z=ease((t-tl)/.5); cam(c,1.0+.55*z,540,lerp(930,640,z)); decor(c,'bureau'); bougie(c,980,300,t); k=pop(v/.3); c.save(); c.translate(540,880); c.scale(k,k); c.rotate(-1.5)
        rr(c,-430,-470,860,960,20,'#8E3A48',9); partition(c,800,900,t,'RECUEIL DE CHANSONS',True,'Avec l\'autorisation de la société...',surl=ease((t-tl-.2)/.4)*(.9 if t>tl else 0)); c.restore()
        mx=540+230*math.sin(t*3.2)*(1-.75*z); my=lerp(960+120*math.sin(t*2.3),556,z); loupe(c,mx+20,my,lerp(150,116,z),-35)
        titre(c,'1927' if t<tl else('UNE SEULE LIGNE...' if t<tf else 'FLOUE !'),350,(t-(at(9,'vieux') if t<tl else tl if t<tf else tf))/.22,150 if t<tl else(92 if t<tf else 170)); flash(c,v); return
    v=t-tb; decor(c,'nuit_titre'); notes(c,t,540,1000,5,460,700,.6,.3,('#FFFFFF','#FFD35C')); perso(c,540,1420,1.34,'garcon',t,look=(.5*math.sin(t*4),0),mouth='flat',brow=-1,wide=1.05,R=(70,-196),L=(-100,-100),blink=False); titre(c,'BIZARRE...',480,(v+.05)/.22,140,'#FFE14D'); flash(c,v,.15)
def s11(c,t,d):
    tt=at(10,'trouv')-.05; t2=at(10,'La')-.1; ta=at(10,'il')-.1; tq=at(10,'aucune')-.08
    if t<t2:
        cam(c,1.0+.06*t,540,960); decor(c,'biblio'); 
        for x in(640,820): c.drawLine(x,1420,x-40,480,line(OUT,26)); c.drawLine(x,1420,x-40,480,line('#C98F5F',14))
        for i in range(8): y=1360-i*115; q=(1420-y)/940*40; c.drawLine(640-q,y,820-q,y,line(OUT,22)); c.drawLine(640-q,y,820-q,y,line('#C98F5F',11))
        u=ease((t-tt)/.4)
        def liv(c): c.scale(1+.5*u,1+.5*u); rr(c,-60,-80,120,150,8,'#8E3A48',6); rr(c,-40,-56,80,46,4,'#FFE9A8',4); text(c,'1922',0,-22,30,'#3B2A2E')
        g(c,715,1120,.92,t,top='#4A5A8C',bas='#33466F',cravate='#FFD35C',hair='court',hc='#C4653F',lun='#4A4E5C',look=(-.6,-.2) if u<.5 else(-.6,.4),mouth='smallo' if u<.5 else 'grin',L=(lerp(-120,-226,u),lerp(-330,-190,u)),objL=liv,R=(100,-200),ombre=False,wide=1.1,blink=False)
        if u>.1: [ov(c,520+80*math.cos(i*1.1)*(t-tt)*2.4,900+70*math.sin(i*1.1)*(t-tt)*2.4,26*(1-min(1,(t-tt)*.9)),20*(1-min(1,(t-tt)*.9)),'#EFE3CB',3) for i in range(7)]
        g(c,260,1410,1.08,t,top='#7A5A8C',jupe='#4A3A5C',cravate='#FFFFFF',hair='raide',hc='#3A2A2C',cils=True,look=(.7,-.6),mouth='o' if u>.5 else 'smallo',L=(-60,-160),R=(120,-300) if u>.5 else(60,-160),wide=1.12,blink=False)
        titre(c,'LES AVOCATS' if t<tt else 'ENCORE PLUS VIEUX !',330,(t-(.05 if t<tt else tt+.15))/.25,120 if t<tt else 92,'#FFFFFF' if t<tt else '#FFE14D'); return
    v=t-t2; z=ease((t-ta)/.4); cam(c,1.02+.12*z,540+60*z,900); decor(c,'bureau'); k=pop(v/.3)
    for x,an,f in((285,'1927',True),(795,'1922',False)):
        c.save(); c.translate(x,860); c.scale(k,k); c.rotate(-2 if f else 2); rr(c,-248,-350,496,720,16,'#8E3A48' if f else '#3F7466',8); partition(c,460,680,t,an,f,'Avec l\'autorisation de...',surl=0 if f else ease((v-.25)/.4)); c.restore()
    if t>tq: 
        k=pop((t-tq)/.25); c.save(); c.translate(795,1010); c.scale(k,k); ov(c,0,0,170,170,'#FFFFFF',10); text(c,'©',0,92,260,'#3B2A2E'); c.restore(); croix(c,670,1135,920,885,(t-tq-.25)/.25,20)
    titre(c,'LISIBLE !' if t<tq else 'AUCUN DROIT\nD\'AUTEUR !',380 if t<tq else 320,(t-(at(10,'lis')-.05 if t<tq else tq))/.22,140 if t<tq else 116); flash(c,v)
def s12(c,t,d):
    tt=at(11,'tranche')-.02; tl=at(11,'la')-.08; tj=at(11,'jamais')-.05
    if t<tl:
        cam(c,1.05+.12*ease(t/tl),540,960); decor(c,'tribunal'); u=ease((t-tt+.12)/.12); q=8*math.sin(t*60)*max(0,1-(t-tt)*4) if t>tt else 0; c.translate(0,q)
        g(c,540,1240,1.24,t,look=(0,0),mouth='flat' if t<tt else 'talk',brow=-1,R=(lerp(190,172,u),lerp(-350,-232,u)),objR=lambda c:marteau(c,lerp(-20,116,u)),L=(-130,-200),ombre=False,blink=False,**JUGE); rr(c,170,1130,740,700,12,'#6E4634',9); rr(c,130,1096,820,58,12,'#8A5A3A',8); rr(c,850,1064,130,34,10,'#A87048',6)
        if t>tt: [c.drawLine(935+math.cos(a)*125,1030+math.sin(a)*125,935+math.cos(a)*180,1030+math.sin(a)*180,line('#FFE14D',13)) for a in(-2.9,-2.3,-1.7,-1.1,-.5)]
        titre(c,'2015',400,(t-at(11,'2015'))/.25,210); flash(c,t-tt,.15); return
    v=t-tl; q=9*math.sin(t*50)*max(0,1-(t-tj)*3) if t>tj else 0; c.translate(q,0); cam(c,1.0+.05*v,540,980); decor(c,'tribunal')
    e=t>tj; patron(c,720,1405,1.24,t,look=(0,-.1) if not e else(-.5,.4),mouth='flat' if not e else 'sad',brow=1,sueur=True,wide=1.2 if e else 1,L=(-130,-330) if e else(-60,-150),R=(130,-330) if e else(60,-150),blink=False); realis(c,240,1405,1.10,t-0,look=(.6,-.1),mouth='smallo' if not e else 'grin',L=(-130,-340+30*math.sin(t*12)) if e else None,R=(120,-340-30*math.sin(t*12)) if e else None,blink=False)
    titre(c,'JAMAIS !' if e else 'LA SOCIÉTÉ...',380,(t-(tj if e else tl))/.22,190 if e else 116,'#FF7F5C' if e else '#FFFFFF'); flash(c,v,.15)
    if e:
        k=pop((t-tj-.25)/.25)
        if k>0: c.save(); c.translate(560,640); c.scale(k,k); c.rotate(-7); rr(c,-330,-70,660,140,18,fill('#FFFFFF',240),0); c.drawRoundRect(skia.Rect.MakeXYWH(-330,-70,660,140),18,18,line('#C8433F',12)); text(c,'PAS DE DROITS',0,25,68,'#C8433F'); c.restore()
def s13(c,t,d):
    t2=at(12,'Et')-.12; tm=at(12,'14')-.08
    if t<t2:
        cam(c,1.0+.05*t,540,980); decor(c,'bureau_patron'); pluie_billets(c,t,10,520,1250); coffre(c,850,1370,.9,1); 
        for i in range(6): sac(c,[620,760,900,690,830,760][i],[1410,1420,1410,1300,1300,1190][i],.78*max(.01,pop((t-.15-i*.12)/.25)))
        patron(c,280,1410,1.14,t,look=(.7,.2),mouth='sad',brow=1,R=(150,-200+20*math.sin(t*7)),L=(-100,-110),sueur=True,blink=False); titre(c,'14 MILLIONS $',370,(t-tm)/.25,122); return
    v=t-t2; cam(c,1.0+.05*v,540,980); decor(c,'fete'); notes(c,t,540,1180,14,480,800,1.1,.55,C4); confetti(c,t,50)
    j=lambda i:abs(math.sin(t*8+i))*26
    mildred(c,150,1240-j(3),.74,t,mouth='grin',L=(-120,-330),R=(120,-330),blink=False) if 0 else enfant(c,150,1240-j(3),.78,t,5,mouth='grin',L=(-120,-330),R=(120,-330),blink=False)
    enfant(c,390,1230-j(1),.76,t,1,mouth='grin',L=(-120,-330),R=(120,-330),blink=False); enfant(c,690,1230-j(2),.76,t,3,mouth='grin',L=(-120,-330),R=(120,-330),blink=False); enfant(c,930,1240-j(4),.78,t,4,mouth='grin',L=(-120,-330),R=(120,-330),blink=False)
    perso(c,190,1420-j(0),1.0,'mamie',t,mouth='grin',L=(-120,-320),R=(120,-320),blink=False); perso(c,890,1420-j(2),1.0,'papi',t,mouth='grin',L=(-120,-320),R=(120,-320),blink=False); realis(c,540,1420-j(1),1.06,t,mouth='grin',look=(0,-.3),L=(-130,-330),R=(130,-330),blink=False)
    titre(c,'À TOUT LE MONDE !',370,(t-at(12,'enfin'))/.25,104); flash(c,v,.25)
def s14(c,t,d):
    tj=at(13,'juste')-.1; tf=at(13,'ou')-.02; e=t>tf; q=7*math.sin(t*46) if e and t<tf+1.1 else 0; c.translate(q,0); cam(c,1.0+.05*t/d,540,980); decor(c,'fete')
    if not e: notes(c,t,540,820,7,420,330,.85)
    else:
        for i in range(9): q2=(t*.8+i/9)%1; note(c,540+(i-4)*110+50*math.sin(t*9+i),860-420*q2+60*math.sin(t*11+i),.95,['#B6F09A','#FF7F5C','#C9A0DC'][i%3],i%2,60*math.sin(t*8+i))
    perso(c,175,1390,.92,'papi',t,look=(.6,0),mouth='grin' if not e else 'o',brow=1 if e else 0,wide=1.2 if e else 1,L=(-120,-330) if e else(-100,-110),R=(120,-330) if e else None,blink=False); perso(c,905,1390,.92,'mamie',t,look=(-.6,0),mouth='grin' if not e else 'sad',brow=1 if e else 0,wide=1.2 if e else 1,L=(-134,-318) if e else None,R=(134,-318) if e else None,blink=False,ph=1)
    perso(c,540,1412,1.16,'garcon',t,look=(0,0 if t>2.4 else -.3),mouth=('smile' if t<tj else 'grin') if not e else 'o',tilt=0 if not e else 5*math.sin(t*16),R=(64,-196),L=(-120,-250) if e else None,objR=lambda c:(c.drawLine(0,-10,4,54,line(OUT,28)),c.drawLine(0,-10,4,54,line('#4A4E5C',17)),ov(c,0,-32,32,32,'#D7DCE4',6),c.drawLine(-28,-32,28,-32,line(OUT,4))),blink=False,brow=1 if e else 0,ombre=True)
    if not e and t>tj-.2: c.drawArc(skia.Rect.MakeLTRB(420,755,660,815),0,360,False,line(OUT,26)); c.drawArc(skia.Rect.MakeLTRB(420,755,660,815),0,360,False,line('#FFE14D',15))
    if e:
        c.save()   # vitre / image felee
        for a in(.3,1.2,2.2,3.4,4.3,5.5):
            p=skia.Path(); x,y=900,560; p.moveTo(x,y)
            for r in(1,2,3): x+=math.cos(a+(.5 if r%2 else -.4))*60; y+=math.sin(a+(.5 if r%2 else -.4))*60; p.lineTo(x,y)
            c.drawPath(p,line(OUT,12)); c.drawPath(p,line('#FFFFFF',6))
        c.restore()
    if t<tf: titre(c,'JUSTE ?',370,(t-tj)/.25,170,'#B6F09A')
    else: titre(c,'JUSTE',330,1,120,'#B6F09A',300,-3); titre(c,'OU FAUX ?',480,(t-tf)/.25,150,'#FF7F5C',560,4)
def maison_m(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#C9DCC8','#E8E0C0']))
    for y in range(40,1080,110):
        for x in range(30+(y//110%2)*60,W,120): ov(c,x,y,11,15,fill('#8FB79A',150),0)
    rr(c,-20,1080,1120,126,0,'#8A5A3A'); planches(c,1200,'#B37B4E','#7A4F38'); ov(c,500,1420,540,100,'#8E3A48'); ov(c,500,1420,470,78,'#D98B7B',4)
    rr(c,70,460,210,270,100,'#E9C46A',7); ov(c,175,595,76,100,'#5A6B8C',5); fleur(c,175,600,2,'#FF9DB5'); rr(c,820,560,190,24,6,'#8A5A3A',5); rr(c,860,470,60,92,20,'#4C8FC9',5); [fleur(c,870+i*20,450-i%2*26,1.1,'#FFC94D') for i in range(3)]
def collines_p(c):
    collines(c); c.drawRect(skia.Rect.MakeLTRB(0,1040,W,H),grad(1040,H,['#9CCB7A','#6EA653'])); c.drawLine(0,1040,W,1040,line(OUT,5)); c.drawRect(skia.Rect.MakeLTRB(0,1250,W,H),grad(1250,H,['#7A7888','#4A4858'])); c.drawLine(0,1250,W,1250,line(OUT,6)); [rr(c,x,1590,150,20,6,'#FFFFFF',0) for x in range(20,W,260)]
moteur.DEC.update(maison_m=maison_m,collines_p=collines_p)
SC=[s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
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
