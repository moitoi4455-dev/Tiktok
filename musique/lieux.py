"""Decors de la video"""
from gens import *
import moteur
JP=None
def jp(c,s,x,y,sz,h='#FFFFFF',o=0,oc='#2A1C22'):
    global JP
    if JP is None: JP=skia.Typeface.MakeFromFile('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
    f=skia.Font(JP,sz); w=f.measureText(s)
    if o: c.drawString(s,x-w/2,y,f,line(oc,o))
    c.drawString(s,x-w/2,y,f,fill(h))
def lampion(c,x,y,s=1,h='#E6483D'):
    c.drawLine(x,y-90*s,x,y-50*s,line(OUT,5)); ov(c,x,y,56*s,62*s,h,5)
    for q in(-30,0,30): c.drawArc(skia.Rect.MakeLTRB(x-56*s,y+q*s-10*s,x+56*s,y+q*s+10*s),0,180,False,line('#8E2A24',3,150))
    rr(c,x-24*s,y-68*s,48*s,12*s,4,OUT,0); rr(c,x-24*s,y+56*s,48*s,12*s,4,OUT,0)
def etoiles(c,n,seed,y1,a=230):
    random.seed(seed)
    for i in range(n): r=random.uniform(1.5,4.5); c.drawCircle(random.uniform(0,W),random.uniform(0,y1),r,fill('#FFFFFF',int(random.uniform(.4,1)*a)))
def haut_parleur(c,x,y,s,t):
    k=1+.06*math.sin(t*16); c.save(); c.translate(x,y); c.scale(s,s)
    for i in range(3):
        q=(t*1.4+i/3)%1; r=120+190*q
        for a in(200,-20): c.drawArc(skia.Rect.MakeLTRB(-r,-r*.8,r,r*.8),a-22 if a>0 else a-2,44,False,line('#FFE14D',12,int(255*(1-q))))
    c.scale(k,k); rr(c,-120,-96,240,192,26,'#4A4E5C',7); ov(c,-46,6,58,58,'#2B2A38',6); ov(c,-46,6,26*k,26*k,'#8A8896',5); ov(c,62,-34,30,30,'#2B2A38',6); ov(c,62,-34,11,11,'#8A8896',4); ov(c,62,46,12,12,'#FF5C4D',4); c.restore()
def magasin(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1150,['#FFF3D6','#FFDDA8']))
    for x in range(0,W+1,180): c.drawLine(x,0,x,300,line('#E8C48C',5,130))
    rr(c,-20,196,1120,26,0,'#C8433F')
    # etageres
    random.seed(12)
    for X,WW in((-30,330),(780,340)):
        rr(c,X,560,WW,620,10,'#C98F5F')
        for j in range(4):
            y=700+j*148; rr(c,X+10,y,WW-20,16,4,'#8A5A3A',5); x=X+22
            while x<X+WW-60:
                w=random.choice([40,52,64]); h=random.uniform(56,108); k=random.choice(['#E98B7B','#8FC1E8','#FFD35C','#8FCB8A','#C9A0DC','#FFFFFF','#F6A623']); z=random.random()
                if z<.35: rr(c,x,y-h,w,h,8,k,5); rr(c,x+7,y-h*.62,w-14,h*.3,4,'#FFFFFF',0)
                elif z<.7: rr(c,x+w*.28,y-h-6,w*.44,24,4,'#4A4E5C',4); rr(c,x,y-h+14,w,h-14,18,k,5)
                else: ov(c,x+w/2,y-30,w/2,30,k,5)
                x+=w+10
    # porte vers la rue, la nuit
    rr(c,340,640,400,560,8,'#5A6B8C'); rr(c,362,662,356,538,4,grad(660,1200,['#1D2450','#6C5B94']))
    for x,h2,k in((380,180,'#2A3164'),(450,280,'#353C74'),(540,210,'#2A3164'),(620,330,'#353C74')):
        c.drawRect(skia.Rect.MakeXYWH(x,1200-h2,78,h2),fill(k))
        for a in range(2):
            for b in range(int(h2/46)): c.drawRect(skia.Rect.MakeXYWH(x+14+a*32,1200-h2+16+b*44,16,20),fill('#FFE28A',200))
    # noren
    for i,k in enumerate('ありがとう'): x=350+i*78; rr(c,x,632,72,150,6,'#33466F',5); jp(c,k,x+36,732,52)
    rr(c,330,618,420,20,8,'#8A5A3A',5)
    c.drawRect(skia.Rect.MakeLTRB(0,1190,W,H),grad(1190,H,['#EFE3CB','#CDB48C'])); c.drawLine(0,1190,W,1190,line(OUT,6))
    for i in range(7): c.drawLine(540+(i-3)*150,1190,540+(i-3)*420,H,line('#3B2A2E',4,50))
    for y in(1290,1430,1620,1840): c.drawLine(0,y,W,y,line('#3B2A2E',4,50))
    for x in(130,950): lampion(c,x,440,1.15)
def devanture(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#171C44','#5B4E86'])); etoiles(c,60,3,500)
    rr(c,60,470,960,760,8,'#7A5A62'); rr(c,20,440,1040,60,10,'#5A3A3E')
    rr(c,270,286,540,140,14,'#C8433F',7); jp(c,'おみせ',540,388,92)
    rr(c,150,560,780,670,6,grad(560,1230,['#FFE9B0','#FFC978']))
    for x in(210,330,690,810): rr(c,x,760,90,470,6,'#D89A5A',5); [rr(c,x+12,800+q*110,66,70,8,['#E98B7B','#8FC1E8','#8FCB8A','#FFD35C'][q],4) for q in range(4)]
    c.drawRect(skia.Rect.MakeLTRB(0,1230,W,H),grad(1230,H,['#6E6A8C','#3C3A5C'])); c.drawLine(0,1230,W,1230,line(OUT,6))
    for x in(110,970): lampion(c,x,620,1.05)
def salon_nuit(c):
    moteur.salon(c)
    # guirlande
    for d in(0,1):
        svg(c,f'M {d*540} 60 Q {d*540+270} 230 {d*540+540} 60',None,6,'#5E9B4C')
        for i in range(9): u=i/8; x=d*540+540*u; y=60+4*85*u*(1-u); poly(c,[(x-26,y),(x+26,y),(x,y+54)],['#E6483D','#FFD35C','#4C8FC9','#8FCB8A'][i%4],4)
def salon_fen(c):
    moteur.salon(c); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,W,1087)); c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#F7D9A8','#F2BF8D']))
    for x in range(30,W,90): c.drawLine(x,0,x,1100,line('#FFFFFF',14,60))
    c.restore(); c.drawLine(0,1088,W,1088,line(OUT,6))
    rr(c,120,500,840,420,14,'#FFFFFF',7); rr(c,144,524,792,372,6,grad(524,896,['#120F38','#4A3476']),5); random.seed(3)
    for i in range(40): c.drawCircle(random.uniform(150,930),random.uniform(530,890),random.uniform(1.5,4),fill('#FFFFFF',200))
    rr(c,96,912,888,28,8,'#FFFFFF',6)
    for d in(0,1):
        svg(c,f'M {d*540} 60 Q {d*540+270} 230 {d*540+540} 60',None,6,'#5E9B4C')
        for i in range(9): u=i/8; x=d*540+540*u; y=60+4*85*u*(1-u); poly(c,[(x-26,y),(x+26,y),(x,y+54)],['#E6483D','#FFD35C','#4C8FC9','#8FCB8A'][i%4],4)
def horloge(c,x,y,r,mn,h='#FFFDF8'):
    ov(c,x,y,r+16,r+16,'#8A5A3A',7); ov(c,x,y,r,r,h,5)
    for i in range(12): a=i*math.pi/6; c.drawLine(x+math.sin(a)*r*.82,y-math.cos(a)*r*.82,x+math.sin(a)*r*.93,y-math.cos(a)*r*.93,line(OUT,r*.05))
    a=math.radians(mn*6); b=math.radians(-30*(1-mn/60) if mn<=60 else 0)
    c.drawLine(x,y,x+math.sin(b)*r*.5,y-math.cos(b)*r*.5,line(OUT,r*.1)); c.drawLine(x,y,x+math.sin(a)*r*.76,y-math.cos(a)*r*.76,line('#C8433F',r*.075)); ov(c,x,y,r*.08,r*.08,OUT,0)
def nuit_titre(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,H,['#241B52','#6A3F86','#C96A86'])); etoiles(c,90,9,1100)
    for i in range(5):
        y=360+i*92; p=skia.Path(); p.moveTo(-20,y); p.cubicTo(300,y-90,700,y+90,1100,y-20); c.drawPath(p,line('#FFFFFF',4,70))
    c.drawRect(skia.Rect.MakeLTRB(0,1330,W,H),grad(1330,H,['#3A2560','#22163F'])); c.drawLine(0,1330,W,1330,line(OUT,6))
def pierres(c,y1,seed,c1,c2):
    random.seed(seed); c.drawRect(skia.Rect.MakeWH(W,y1),grad(0,y1,[c1,c2]))
    for j in range(int(y1/86)+1):
        x=-random.uniform(0,90)
        while x<W: w=random.uniform(90,170); rr(c,x,j*86,w-8,78,18,fill('#FFFFFF',random.randint(4,26)),3,'#3B2A2E40'.replace('40','') ); x+=w
def taverne(c):
    pierres(c,1210,4,'#5C4A52','#8E6E62'); c.drawRect(skia.Rect.MakeWH(W,1210),fill('#4A2F3A',60))
    for y in(200,): rr(c,-20,y,1120,54,6,'#5A3A2E')
    for x in(110,520,930): rr(c,x,-20,56,230,6,'#5A3A2E')
    # fenetre : lande sous la lune
    rr(c,80,330,360,400,180,'#5A3A2E',7); c.save(); p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(104,354,312,352),156,156); c.clipPath(p,True)
    c.drawRect(skia.Rect.MakeXYWH(100,350,320,360),grad(350,710,['#222B5C','#7A6BA8'])); ov(c,320,450,44,44,'#FFF3C9',0); svg(c,'M 90 640 Q 190 540 270 610 Q 350 560 430 640 L 430 720 L 90 720 Z','#3C5A48',5); 
    c.restore(); c.drawLine(260,350,260,710,line('#5A3A2E',14)); c.drawLine(100,540,420,540,line('#5A3A2E',14))
    # cheminee
    rr(c,620,470,420,740,16,'#6E5A5E',7); rr(c,580,440,500,64,10,'#5A3A2E',7); rr(c,700,720,260,490,120,'#241820',7)
    for x,k in((640,'#D2843F'),(730,'#8FA7B8'),(960,'#D2843F')): rr(c,x,370,50,70,12,k,5)
    planches(c,1210,'#8A5E44','#55382E')
    c.drawCircle(830,1080,620,radial(830,1080,620,'#FFB24D',130))
def feu(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for a in(-18,16): c.save(); c.rotate(a); rr(c,-110,-22,220,40,18,'#7A4F38'); c.restore()
    for i,(k,w,h) in enumerate((('#FF6B2C',100,230),('#FFA22C',70,170),('#FFE36B',38,100))):
        q=math.sin(t*9+i*1.7)*16; r=math.sin(t*13+i)*14
        svg(c,f'M {-w} -20 Q {-w-14+r} {-h*.5} {-w*.35} {-h*.62} Q {-w*.2+q} {-h*.8} {q} {-h+r} Q {w*.35} {-h*.72} {w*.4} {-h*.52} Q {w+14+r} {-h*.4} {w} -20 Q 0 16 {-w} -20 Z',k,5 if i==0 else 0)
    c.restore()
def bureau(c):
    planches(c,0,'#8A5A3A','#5E3B2C',14); c.drawCircle(880,420,760,radial(880,420,760,'#FFC96B',150))
def bougie(c,x,y,t):
    ov(c,x,y+126,90,26,'#C99A3A'); rr(c,x-34,y,68,130,10,'#FFF6E6'); c.drawLine(x,y,x,y-20,line(OUT,6)); q=math.sin(t*11)*5
    c.drawCircle(x,y-50,130,radial(x,y-50,130,'#FFE9A8',150)); svg(c,f'M {x-20} {y-26} Q {x-26} {y-62} {x+q} {y-104} Q {x+26} {y-62} {x+20} {y-26} Q {x} {y-8} {x-20} {y-26} Z','#FFB23C',5)
def collines(c,ciel=('#8ED0F2','#FFF1D6')):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,900,ciel)); ov(c,850,330,84,84,'#FFF3B0',0)
    for x,y,r in((150,360,66),(236,336,86),(330,370,60),(620,250,46),(690,236,60),(760,256,44)): ov(c,x,y,r,r*.68,fill('#FFFFFF',230),0)
    svg(c,'M -20 860 Q 200 520 460 800 Q 700 480 1100 830 L 1100 1100 L -20 1100 Z','#8FA7B8'); svg(c,'M -20 940 Q 300 720 620 920 Q 860 770 1100 930 L 1100 1300 L -20 1300 Z','#7FB069')
    random.seed(6)
    for i in range(34): x=random.uniform(0,W); y=random.uniform(930,1010); ov(c,x,y,20,12,random.choice(['#B58BE0','#9A62B8','#C9A0DC']),3)
def ruisseau(c):
    collines(c); c.drawRect(skia.Rect.MakeLTRB(0,1040,W,H),grad(1040,H,['#9CCB7A','#6EA653'])); c.drawLine(0,1040,W,1040,line(OUT,5))
    svg(c,'M 470 1040 Q 300 1130 -40 1190 L -40 1960 L 1120 1960 L 1120 1190 Q 720 1130 610 1040 Z',grad(1040,1700,['#BFE6F7','#4FA3DA']),7)
    for i in range(22): x=(i*197)%900+60; y=1200+(i*83)%620; svg(c,f'M {x} {y} Q {x+28} {y-14} {x+56} {y} Q {x+84} {y+14} {x+112} {y}',None,5,'#E6F7FD')
    for x,y,r in((60,1230,70),(1010,1220,80),(930,1300,46),(40,1700,90)): ov(c,x,y,r,r*.62,'#B7B4C0')
    random.seed(2)
    for i in range(20): x=random.choice([random.uniform(0,340),random.uniform(760,W)]); fleur(c,x,random.uniform(1070,1120),.7,random.choice(['#B58BE0','#FFFFFF','#FFD35C']))
def mer(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,900,['#F2A07F','#FFE0B0'])); ov(c,760,820,120,120,'#FFF3C9',0)
    for x,y,r in((180,360,60),(260,336,80),(350,366,54),(860,470,50),(930,450,66)): ov(c,x,y,r,r*.6,fill('#FFFFFF',190),0)
    c.drawRect(skia.Rect.MakeLTRB(0,880,W,H),grad(880,H,['#4F9AD0','#1E4F86'])); c.drawLine(0,880,W,880,line(OUT,5))
    [c.drawLine(760-q,900+i*34,760+q,900+i*34,line('#FFE9A8',9,150-i*14)) for i,q in enumerate((104,84,96,62,70,40,26))]
def vagues(c,t,y0,n,amp=1):
    for j in range(n):
        y=y0+j*96; k=.7+.25*j; d=-1 if j%2 else 1
        for i in range(-1,7): x=i*230*k+((t*60*d+j*90)%(230*k)); svg(c,f'M {x} {y} Q {x+44*k} {y-26*k*amp} {x+88*k} {y} Q {x+132*k} {y+18*k} {x+176*k} {y}',None,6,'#BFE3F5')
def camp(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#131A44','#4A3F7C'])); etoiles(c,120,21,800); ov(c,850,330,70,70,'#FFF3C9',0); ov(c,824,314,62,62,'#1C2350',0)
    random.seed(8)
    for i in range(13): x=i*92-20; h=random.uniform(300,480); [poly(c,[(x-74+q*14,1080-q*h*.27),(x+74-q*14,1080-q*h*.27),(x,1080-h*.45-q*h*.27)],['#23483F','#2C574A','#35654F'][q],5) for q in range(3)]
    c.drawRect(skia.Rect.MakeLTRB(0,1070,W,H),grad(1070,H,['#4C7A4A','#2A4A38'])); c.drawLine(0,1070,W,1070,line(OUT,5))
    for x,k in((130,'#D2843F'),(950,'#C8604A')): poly(c,[(x-170,1190),(x+170,1190),(x,900)],k); poly(c,[(x-46,1190),(x+46,1190),(x,960)],'#3A2A35',5)
    c.drawCircle(540,1190,640,radial(540,1190,640,'#FFA23C',150))
def japon_nuit(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#0F1A40','#27507A'])); etoiles(c,120,33,800); ov(c,890,600,80,80,'#FFF6D8',0)
    svg(c,'M 200 900 Q 420 780 520 560 Q 545 530 575 560 Q 680 780 900 900 Z','#3A5C8C'); svg(c,'M 446 690 Q 500 610 520 560 Q 545 530 575 560 Q 600 620 648 690 L 604 666 L 566 700 L 530 664 L 490 700 Z','#FFFFFF',4)
    svg(c,'M -20 960 Q 260 820 560 930 Q 820 840 1100 950 L 1100 1200 L -20 1200 Z','#1E4A4A')
    c.drawRect(skia.Rect.MakeLTRB(0,1090,W,H),grad(1090,H,['#2F6A4C','#173A34'])); c.drawLine(0,1090,W,1090,line(OUT,5)); random.seed(7)
    for i in range(70): x=random.uniform(-20,W); y=random.uniform(1100,1880); h=random.uniform(40,90); svg(c,f'M {x} {y} Q {x+random.uniform(-20,20)} {y-h*.6} {x+random.uniform(-30,30)} {y-h}',None,6,'#4C9A62')
def coree(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1000,['#7FC4EE','#FFF1D6']))
    for x,y,r in((150,380,60),(230,356,80),(890,300,60),(960,320,50)): ov(c,x,y,r,r*.66,fill('#FFFFFF',230),0)
    svg(c,'M -20 900 Q 180 640 380 830 Q 560 560 780 820 Q 940 660 1100 880 L 1100 1200 L -20 1200 Z','#8FB7A0')
    rr(c,250,860,580,320,6,'#C8604A'); 
    for x in(270,400,640,770): rr(c,x,860,40,320,6,'#A83E34',5)
    rr(c,470,930,140,250,10,'#5A3A3E'); rr(c,240,840,600,44,6,'#3F8A76',5)
    svg(c,'M 130 850 Q 200 820 250 740 L 830 740 Q 880 820 950 850 Q 540 800 130 850 Z','#4A5672'); svg(c,'M 300 740 Q 340 710 370 650 L 710 650 Q 740 710 780 740 Q 540 706 300 740 Z','#4A5672')
    for q in range(300,800,50): c.drawLine(q,752,q-(540-q)*.05,806,line('#2F3850',5))
    c.drawRect(skia.Rect.MakeLTRB(0,1180,W,H),grad(1180,H,['#E8D3AE','#C9A97C'])); c.drawLine(0,1180,W,1180,line(OUT,5))
def newyork(c,scene=True):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#120F38','#5A3A7A'])); etoiles(c,90,41,700); random.seed(14); x=-20
    while x<W:
        w=random.uniform(90,150); h=random.uniform(330,640); rr(c,x,1120-h,w,h+80,4,random.choice(['#2A2558','#332C66','#241F4C']),5)
        if random.random()<.45: poly(c,[(x+w*.2,1120-h),(x+w*.8,1120-h),(x+w*.5,1120-h-110)],'#332C66',5); c.drawLine(x+w/2,1120-h-110,x+w/2,1120-h-180,line(OUT,7))
        for a in range(int(w/34)):
            for b in range(int(h/46)):
                if random.random()<.6: c.drawRect(skia.Rect.MakeXYWH(x+14+a*32,1120-h+20+b*44,15,22),fill('#FFE28A',random.randint(120,240)))
        x+=w-4
    if scene:
        planches(c,1180,'#B5703F','#6E3F2C')
        for d,X in((1,-20),(-1,1100)): svg(c,f'M {X} -20 L {X+d*210} -20 Q {X+d*230} 500 {X+d*90} 900 Q {X+d*150} 1080 {X+d*170} 1210 L {X} 1210 Z','#B5303A'); [c.drawPath(parse(f'M {X+d*q} -20 Q {X+d*q} 500 {X+d*q*.6} 1190'),line('#7E1F2A',5)) for q in(60,120,170)]
        rr(c,-20,-20,1120,130,0,'#B5303A')
        for i in range(12): ov(c,i*98,112,52,34,'#FFD35C',5)
    else: c.drawRect(skia.Rect.MakeLTRB(0,1180,W,H),grad(1180,H,['#3A3166','#1E1840'])); c.drawLine(0,1180,W,1180,line(OUT,5))
def feu_art(c,x,y,r,u,h):
    if not 0<u<1: return
    for i in range(16):
        a=i*math.pi/8; k=ease(u*1.5)*r; al=int(255*(1-max(0,u-.45)/.55)); g_=60*u*u
        c.drawLine(x+math.cos(a)*k*.55,y+math.sin(a)*k*.55+g_*.4,x+math.cos(a)*k,y+math.sin(a)*k+g_,line(h,9,al)); c.drawCircle(x+math.cos(a)*k,y+math.sin(a)*k+g_,9,fill('#FFFFFF',al))
def port_soir(c):
    moteur.port(c)
moteur.DEC.update(magasin=magasin,devanture=devanture,salon_nuit=salon_nuit,salon_fen=salon_fen,nuit_titre=nuit_titre,taverne=taverne,bureau=bureau,collines=collines,ruisseau=ruisseau,mer=mer,camp=camp,japon_nuit=japon_nuit,coree=coree,newyork=newyork,ny_ciel=lambda c:newyork(c,False))
