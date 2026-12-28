"""Personnages libres (memes proportions que moteur.perso) + objets"""
from moteur import *
def cheveux_dos(c,h,hc):
    if h in('court','raide','frange'): ov(c,0,-340,152,134,hc)
    if h=='long': svg(c,'M -148 -330 Q -150 -480 0 -484 Q 150 -480 148 -330 Q 176 -240 138 -178 Q 100 -190 92 -230 L -92 -230 Q -100 -190 -138 -178 Q -176 -240 -148 -330 Z',hc)
    if h=='chignon': ov(c,0,-492,50,46,hc); ov(c,0,-344,156,138,hc)
    if h=='couettes':
        for d in(-1,1): ov(c,d*150,-372,46,52,hc)
        ov(c,0,-344,152,134,hc)
    if h=='catogan': ov(c,0,-340,154,136,hc); svg(c,'M 104 -250 Q 190 -240 176 -150 Q 140 -170 100 -220 Z',hc); svg(c,'M 112 -262 L 150 -286 L 156 -240 Z M 112 -262 L 78 -286 L 80 -238 Z','#C8433F',4)
    if h=='cotes':
        for d in(-1,1): ov(c,d*136,-318,30,48,hc)
    if h=='boucles':
        for a in range(-20,201,22): q=math.radians(a); ov(c,math.cos(q)*132,-340-math.sin(q)*118,46,44,hc,5)
        ov(c,0,-344,140,126,hc,0)
def cheveux_av(c,h,hc):
    if h in(None,'cotes','aucun'): return
    c.save(); a=skia.Path(); a.addOval(skia.Rect.MakeLTRB(-144,-460,144,-200)); c.clipPath(a,True)
    if h=='raide': svg(c,'M -160 -480 L 160 -480 L 160 -352 L 104 -366 L 60 -352 L 16 -368 L -30 -352 L -76 -368 L -160 -350 Z',hc,5)
    elif h=='frange': svg(c,'M -160 -480 L 160 -480 L 160 -340 Q 70 -420 -20 -366 Q -90 -350 -160 -330 Z',hc,5)
    elif h=='boucles':
        for q in(-96,-32,32,96): ov(c,q,-446,46,44,hc,5)
    else: ov(c,-78,-466,142,72,hc,5); ov(c,96,-468,110,74,hc,5)
    c.restore(); c.drawOval(skia.Rect.MakeLTRB(-142,-458,142,-202),line(OUT,6))
def chapeau(c,k,h,h2):
    if k=='bonnet':
        svg(c,'M -140 -372 Q -138 -506 0 -508 Q 138 -506 140 -372 Z',h)
        for q in(-70,0,70): svg(c,f'M {q} -392 Q {q*.95} -460 {q*.5} -500',None,4,h2)
        rr(c,-148,-404,296,48,24,h2); ov(c,0,-520,36,34,'#FFFFFF')
    if k=='tam':   # beret ecossais
        svg(c,'M -172 -418 Q -190 -520 0 -522 Q 190 -520 172 -418 Q 0 -372 -172 -418 Z',h)
        for q in(-90,-20,60): c.drawLine(q,-512+abs(q)*.2,q*1.2,-404,line(h2,9,150))
        c.drawLine(-150,-462,150,-462,line(h2,9,150)); rr(c,-136,-424,272,36,14,h2); ov(c,0,-526,28,26,'#E0584C')
    if k=='casq':  # casquette de marin
        svg(c,'M -140 -404 Q -156 -506 0 -508 Q 156 -506 140 -404 Z',h); rr(c,-138,-420,276,36,10,h2)
        svg(c,'M -96 -386 Q 0 -340 96 -386 Q 0 -404 -96 -386 Z','#2B2A38',5); ov(c,0,-446,18,18,'#FFD35C',4)
    if k=='scout':
        ov(c,0,-404,206,36,h); svg(c,'M -98 -414 Q -100 -520 -30 -508 Q 0 -492 30 -508 Q 100 -520 98 -414 Q 0 -394 -98 -414 Z',h); svg(c,'M -98 -432 Q 0 -410 98 -432',None,14,h2)
    if k=='mou':   # chapeau de feutre
        ov(c,0,-404,186,34,h); svg(c,'M -100 -412 Q -108 -524 0 -506 Q 108 -524 100 -412 Q 0 -394 -100 -412 Z',h); svg(c,'M -99 -430 Q 0 -408 99 -430',None,20,h2)
    if k=='casque_audio':
        c.drawArc(skia.Rect.MakeLTRB(-166,-520,166,-180),195,150,False,line(OUT,30)); c.drawArc(skia.Rect.MakeLTRB(-166,-520,166,-180),195,150,False,line(h,18))
        for d in(-1,1): rr(c,d*158-26,-366,52,96,22,h2)
def g(c,x,y,s,t,top='#4C8FC9',bas='#4B5A7A',hair='court',hc='#3A2A2C',hat=None,hatc=('#5E9B4C','#3F7436'),barbe=None,bc='#F4F1EC',lun=None,L=None,R=None,look=(0,0),mouth='smile',wide=1.0,brow=0,blink=None,walk=0,tilt=0,objL=None,objR=None,ph=0,cils=False,jupe=None,soutane=False,echarpe=None,cravate=None,raye=None,gilet=None,ombre=True,dos=False,larmes=False,sueur=False,pieds='#FFFFFF',skin=SKIN,rouge=0,joues=True):
    c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-118,-20,118,22),fill('#20131C',60))
    if blink is None: blink=((t*0.31+ph*.37+.25)%1)<0.035
    br=math.sin(t*3+ph)
    if walk: c.translate(0,-abs(math.sin(t*walk+ph))*18); c.rotate(math.sin(t*walk+ph)*4)
    c.rotate(tilt)
    for d in(-1,1):
        up=max(0,math.sin(t*walk+ph)*d)*24 if walk else 0
        if jupe or soutane: rr(c,d*30-15,-60-up,30,44,8,skin if jupe else '#2B2A38'); ov(c,d*34,-14-up,36,19,pieds)
        else: rr(c,d*36-27,-78-up,54,62,12,bas); ov(c,d*42,-14-up,42,20,pieds)
    if jupe: svg(c,'M -66 -120 L 66 -120 L 98 -40 Q 0 -26 -98 -40 Z',jupe)
    if soutane:
        svg(c,'M -62 -212 L 62 -212 Q 84 -120 104 -26 Q 0 -8 -104 -26 Q -84 -120 -62 -212 Z',top)
        if not dos:
            for q in range(5): ov(c,0,-182+q*34,5,5,'#8A8896',2)
            rr(c,-20,-214,40,18,6,'#FFFFFF',4)
    else:
        rr(c,-78,-214,156,120 if jupe else 152,46,top)
        if raye:
            c.save(); p=skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(-76,-212,152,148),44,44); c.clipPath(p,True)
            for q in range(4): c.drawLine(-90,-184+q*32,90,-184+q*32,line(raye,11))
            c.restore(); c.drawRoundRect(skia.Rect.MakeXYWH(-78,-214,156,152),46,46,line(OUT,6))
        if gilet and not dos: svg(c,'M -34 -212 L 0 -110 L 34 -212 Z','#FFFDF8',5); svg(c,'M -76 -150 Q -60 -80 0 -70 L 0 -108 L -36 -210 Q -70 -205 -76 -150 Z',gilet,5); svg(c,'M 76 -150 Q 60 -80 0 -70 L 0 -108 L 36 -210 Q 70 -205 76 -150 Z',gilet,5)
        if cravate and not dos: svg(c,'M 0 -186 L -28 -202 L -28 -170 Z',cravate,4); svg(c,'M 0 -186 L 28 -202 L 28 -170 Z',cravate,4)
    if echarpe: svg(c,'M -70 -208 Q 0 -168 70 -208 L 62 -186 Q 0 -146 -62 -186 Z',echarpe,5); not dos and svg(c,'M -8 -172 L 22 -172 L 30 -104 L -2 -104 Z',echarpe,5)
    L=L or(-96,-98+br*3); R=R or(96,-98-br*3)
    bras(c,-66,-178,L[0],L[1],top,objL); bras(c,66,-178,R[0],R[1],top,objR)
    c.save(); c.translate(0,br*2.5); lx,ly=look; c.rotate(lx*3)
    cheveux_dos(c,hair,hc)
    if hair in('cotes','aucun'):
        for d in(-1,1): ov(c,d*138,-300,20,26,skin,5) if hair=='aucun' else None
    ov(c,0,-330,142,128,(hc if hair not in('cotes','aucun') else skin) if dos else skin)
    if not dos:
        cheveux_av(c,hair,hc)
        if rouge: c.drawOval(skia.Rect.MakeLTRB(-140,-456,140,-204),fill('#FF4A4A',int(120*rouge)))
        c.save(); c.translate(lx*20,ly*10)
        if barbe=='barbe': svg(c,'M -124 -292 Q -120 -170 -40 -150 Q 0 -126 40 -150 Q 120 -170 124 -292 Q 86 -246 44 -258 Q 0 -274 -44 -258 Q -86 -246 -124 -292 Z',bc,5)
        for d in(-1,1):
            if joues: c.drawOval(skia.Rect.MakeLTRB(d*102-24,-272,d*102+24,-244),fill('#FF8E93',150))
            ex,ey=d*55,-310
            if blink: svg(c,f'M {ex-34} {ey} Q {ex} {ey+22} {ex+34} {ey}',None,8)
            else:
                r=46*wide; ov(c,ex,ey,r*.94,r,'#FFFFFF',5); px,py=ex+lx*15,ey+ly*15+2; pr=27 if wide<=1.05 else 20
                ov(c,px,py,pr,pr*1.1,'#2B1A1F',0); ov(c,px-9,py-11,9,9,'#FFFFFF',0); ov(c,px+8,py+9,5,5,'#FFFFFF',0)
                if cils: c.drawLine(ex+d*36,ey-32,ex+d*52,ey-44,line(OUT,6))
            if lun: c.drawCircle(ex,ey,53,line(lun,8))
            if brow: yb=ey-60; c.drawLine(ex-d*26,yb+(10 if brow<0 else -10),ex+d*28,yb+(-8 if brow<0 else 8),line(bc if barbe else hc,9))
        if lun: c.drawLine(-4,-314,4,-314,line(lun,8))
        ov(c,0,-272,9,6,'#F2A48E',0)
        if barbe:
            bouche(c,mouth,t,-218 if barbe=='barbe' else -224); svg(c,'M 0 -262 Q 34 -276 62 -238 Q 30 -232 0 -246 Q -30 -232 -62 -238 Q -34 -276 0 -262 Z',bc,5)
        else: bouche(c,mouth,t)
        if larmes:
            for d in(-1,1):
                for z in(0,.5):
                    q=(t*.9+z+d*.13)%1; X=d*(74+14*q); Y=-262+q*70; svg(c,f'M {X} {Y-14} Q {X+13} {Y+8} {X} {Y+13} Q {X-13} {Y+8} {X} {Y-14} Z','#8FD3F4',4)
        if sueur: q=(t*1.3)%1; svg(c,f'M 118 {-400+q*70} Q 134 {-372+q*70} 118 {-366+q*70} Q 102 {-372+q*70} 118 {-400+q*70} Z','#8FD3F4',4)
        c.restore()
    if hat: chapeau(c,hat,*hatc)
    c.restore(); c.restore()
def note(c,x,y,s,h='#FFE14D',k=0,a=0,w=6):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s)
    if k==0:
        svg(c,'M 16 0 L 16 -92 Q 60 -76 54 -30 Q 44 -58 28 -58 L 28 0 Z',h,w); c.save(); c.rotate(-18); ov(c,4,6,26,19,h,w); c.restore()
    else:
        poly(c,[(-22,0),(-22,-92),(62,-112),(62,-14),(48,-14),(48,-78),(-8,-64),(-8,0)],h,w)
        for q,z in((-32,4),(38,-12)): c.save(); c.translate(q,z); c.rotate(-18); ov(c,0,0,25,18,h,w); c.restore()
    c.restore()
def notes(c,t,x,y,n=6,w=300,h=420,s=.8,v=.45,cols=('#FFE14D','#FFFFFF','#FF9DB5')):
    for i in range(n):
        q=(t*v+i/n)%1; note(c,x+w*math.sin(i*2.4+.6)*(.35+.65*q)+16*math.sin(t*4+i),y-h*q,s*min(1,q*7+.15)*(1-max(0,q-.8)*5)*(.8+.15*(i%3)),cols[i%len(cols)],i%2,14*math.sin(t*3+i))
def telph(c,a=0):
    c.save(); c.rotate(a); rr(c,-20,-74,40,86,10,'#2B2A38',5); rr(c,-13,-66,26,66,5,'#BFE3F5',0); c.restore()
