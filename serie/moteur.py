"""Moteur de dessin commun aux deux parties (skia-python). Unites : pixels 1080x1920, personnages : pieds en (0,0)."""
import skia, math, random
W,H=1080,1920
OUT=0xFF3B2A2E
def col(h,a=255):
    if isinstance(h,int): return h
    h=h.lstrip('#'); return (a<<24)|int(h,16)
def fill(h,a=255): return skia.Paint(AntiAlias=True,Color=col(h,a))
def line(h=OUT,w=6,a=255): return skia.Paint(AntiAlias=True,Color=col(h,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def grad(y0,y1,cs,x0=0,x1=0): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[col(x) for x in cs]))
def radial(x,y,r,h,a,a2=0): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[col(h,a),col(h,a2)]))
def ov(c,x,y,rx,ry,p,o=6,oc=OUT):
    r=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry); c.drawOval(r,p if isinstance(p,skia.Paint) else fill(p))
    if o: c.drawOval(r,line(oc,o))
def rr(c,x,y,w,h,r,p,o=6,oc=OUT):
    q=skia.Rect.MakeXYWH(x,y,w,h); c.drawRoundRect(q,r,r,p if isinstance(p,skia.Paint) else fill(p))
    if o: c.drawRoundRect(q,r,r,line(oc,o))
def poly(c,pts,p,o=6,close=True,oc=OUT):
    a=skia.Path(); a.moveTo(*pts[0]); [a.lineTo(*q) for q in pts[1:]]
    if close: a.close()
    if p is not None: c.drawPath(a,p if isinstance(p,skia.Paint) else fill(p))
    if o: c.drawPath(a,line(oc,o))
def svg(c,d,p,o=6,oc=OUT):
    a=skia.Path(); a=skia.ParsePath.FromSVGString(d) if hasattr(skia,'ParsePath') else parse(d)
    if p is not None: c.drawPath(a,p if isinstance(p,skia.Paint) else fill(p))
    if o: c.drawPath(a,line(oc,o))
def parse(d):
    tk=d.replace(',',' ').split(); a=skia.Path(); i=0
    n=dict(M=2,L=2,Q=4,C=6,Z=0)
    while i<len(tk):
        k=tk[i]; v=[float(z) for z in tk[i+1:i+1+n[k]]]; i+=1+n[k]
        dict(M=a.moveTo,L=a.lineTo,Q=a.quadTo,C=a.cubicTo,Z=a.close)[k](*v)
    return a
F={}
def font(sz,st='bold'):
    k=(round(sz,1),st)
    if k not in F:
        p={'bold':'DejaVuSans-Bold.ttf','ital':'DejaVuSerif-BoldItalic.ttf'}[st]
        F[k]=skia.Font(skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/'+p),sz)
    return F[k]
def text(c,s,x,y,sz,h='#FFFFFF',o=0,oc='#2A1C22',st='bold',mx=None,align=0):
    f=font(sz,st); w=f.measureText(s)
    if mx and w>mx: sz=sz*mx/w; f=font(sz,st); w=f.measureText(s)
    x0=x-w/2 if align==0 else x
    if o: c.drawString(s,x0,y,f,line(oc,o))
    c.drawString(s,x0,y,f,fill(h)); return w
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def pop(u):
    if u<=0: return 0
    u=min(1,u); return 1+2.7*(u-1)**3+1.7*(u-1)**2
def lerp(a,b,u): return a+(b-a)*u
def bulle(c,s,x,y,u,sz=50,tail=None,h='#FFFFFF',tc='#3B2A2E'):
    """etiquette blanche qui apparait en rebond ; tail = point vise"""
    k=pop(u)
    if k<=0: return
    ls=s.split('\n'); f=font(sz); w=max(f.measureText(l) for l in ls)+56; hh=len(ls)*sz*1.2+36
    c.save(); c.translate(x,y); c.scale(k,k)
    if tail: 
        dx,dy=tail[0]-x,tail[1]-y; sg=1 if dy>0 else -1; bx=max(-w/2+50,min(w/2-50,dx*.5))
        poly(c,[(bx-24,sg*(hh/2-8)),(dx,dy),(bx+24,sg*(hh/2-8))],h)
    rr(c,-w/2,-hh/2,w,hh,34,h)
    if tail: poly(c,[(bx-20,sg*(hh/2-12)),(bx+20,sg*(hh/2-12)),(bx+18,sg*(hh/2-1)),(bx-18,sg*(hh/2-1))],h,0)
    for i,l in enumerate(ls): text(c,l,0,-hh/2+18+sz*(.95+1.2*i),sz,tc)
    c.restore()

# ---------------------------------------------------------------- personnages
SKIN='#FFD9BC'; SKIN2='#F9CDB0'
def bras(c,sx,sy,hx,hy,colr,obj=None,bend=24):
    side=1 if sx>0 else -1
    p=skia.Path(); p.moveTo(sx,sy); p.quadTo((sx+hx)/2+side*bend,(sy+hy)/2+10,hx,hy)
    c.drawPath(p,line(OUT,50)); c.drawPath(p,line(colr,39))
    if obj: c.save(); c.translate(hx,hy); obj(c); c.restore()
    ov(c,hx,hy,23,22,SKIN,5)
def bouche(c,m,t,y=-238):
    if m=='talk': m='o' if math.sin(t*19)>0 else 'smallo'
    if m=='smile': svg(c,f'M -26 {y-4} Q 0 {y+22} 26 {y-4}',None,7)
    elif m=='grin': svg(c,f'M -34 {y-10} Q 0 {y-2} 34 {y-10} Q 26 {y+28} 0 {y+28} Q -26 {y+28} -34 {y-10} Z','#8E2F3C'); svg(c,f'M -26 {y-6} Q 0 {y+2} 26 {y-6} L 22 {y+4} Q 0 {y+10} -22 {y+4} Z','#FFFFFF',0)
    elif m=='o': ov(c,0,y+4,17,21,'#8E2F3C')
    elif m=='smallo': ov(c,0,y+2,12,9,'#8E2F3C')
    elif m=='sad': svg(c,f'M -22 {y+10} Q 0 {y-10} 22 {y+10}',None,7)
    elif m=='flat': svg(c,f'M -18 {y+3} L 18 {y+3}',None,7)
def perso(c,x,y,s,k,t,look=(0,0),mouth='smile',blink=None,L=None,R=None,tilt=0,suit=False,brow=0,wide=1.0,objL=None,objR=None,walk=0,dos=False,ombre=True,ph=0,flat=1.0,backR=False,sueur=False,robe=False,genou=False,rouge=0,larmes=False,backL=False):
    """k : garcon, mamie, papi, papi_jeune, mariee (Jeanne jeune), jeanne ; L/R = position des mains"""
    # partie 2 : mamie_jeune (chignon brun), jeanne_p (Jeanne en robe verte, enfant ou adulte), robe=True : mamie en robe de mariee
    mj=k=='mamie_jeune'; jp=k=='jeanne_p'; k={'mamie_jeune':'mamie','jeanne_p':'mariee'}.get(k,k)
    CH='#7A4B2E' if mj else '#B9B7C2'
    c.save(); c.translate(x,y); c.scale(s,s)
    if ombre: c.drawOval(skia.Rect.MakeLTRB(-118,-20,118,22),fill('#20131C',60))
    if blink is None: blink=((t*0.31+ph*.37+.25)%1)<0.035
    br=math.sin(t*3+ph)
    if walk: c.translate(0,-abs(math.sin(t*walk))*16); c.rotate(math.sin(t*walk)*3.5)
    c.rotate(tilt)
    top={'garcon':'#23A6A0','mamie':'#9A62B8','papi':'#D2843F','papi_jeune':'#33466F','mariee':'#FFFDF8','jeanne':'#6FAE6B'}[k]
    if suit: top='#33466F'
    if robe: top='#FFFDF8'
    if jp: top='#7CB86F'
    # derriere
    if (k=='mariee' and not jp) or robe: svg(c,'M -120 -470 C -230 -300 -200 -90 -215 -8 Q 0 26 215 -8 C 200 -90 230 -300 120 -470 Z',fill('#FFFFFF',150),4,'#CFC3C8')
    # jambes
    if k in('garcon','papi','papi_jeune'):
        pc={'garcon':'#4B6EA8','papi':'#6A5648','papi_jeune':'#28375A'}[k]
        if suit: pc='#28375A'
        if genou:
            for q,pc2 in((parse('M -36 -96 L -44 -26 L -120 -22'),pc),(parse('M 36 -96 L 104 -84 L 104 -30'),pc)): c.drawPath(q,line(OUT,62)); c.drawPath(q,line(pc2,50))
            ov(c,-142,-22,20,30,'#FFFFFF'); ov(c,116,-14,44,20,'#FFFFFF'); c.translate(0,14)
        for d in(-1,1) if not genou else():
            up=max(0,math.sin(t*walk)*d)*22 if walk else 0
            rr(c,d*36-27,-78-up,54,62,12,pc); 
            ov(c,d*42,-14-up,42,20,'#FFFFFF' if not(suit or k=='papi_jeune') else '#FFFFFF')
    elif (k!='mariee' or jp) and not robe:
        for d in(-1,1):
            up=max(0,math.sin(t*walk)*d)*18 if walk else 0
            rr(c,d*30-15,-60-up,30,44,8,SKIN2); ov(c,d*34,-14-up,36,19,'#FFFFFF')
    # bras de derriere le dos
    if backR and R: bras(c,66,-178,R[0],R[1],top,objR)
    # corps
    if backL and L: bras(c,-66,-178,L[0],L[1],top,objL)
    if (k=='mariee' and not jp) or robe: svg(c,'M -58 -212 L 58 -212 Q 70 -130 150 -14 Q 0 18 -150 -14 Q -70 -130 -58 -212 Z',top); [c.drawPath(parse(f'M {q} -125 Q {q*1.3} -70 {q*1.7} -16'),line('#DCD0D6',5)) for q in(-38,0,38)]; svg(c,'M -62 -140 Q 0 -122 62 -140',None,9,'#8FC1E8')
    elif k in('mamie','jeanne') or jp:
        sk='#6B4488' if k=='mamie' else('#5E9B4C' if jp else '#7B5B48')
        svg(c,'M -66 -120 L 66 -120 L 98 -40 Q 0 -26 -98 -40 Z',sk)
        rr(c,-76,-214,152,120,44,top)
        if k=='mamie' and dos: pass
        elif k=='mamie': [ov(c,0,-178+q*28,6,6,'#FFE9A8',3) for q in range(3)]
        else: svg(c,'M -22 -212 L 0 -170 L 22 -212 Z','#FFF6E6'); c.drawLine(0,-170,0,-96,line(OUT,5)); [ov(c,13,-150+q*26,5,5,'#FFFFFF',3) for q in range(2)]
    else:
        rr(c,-78,-214,156,152,46,top)
        if suit or k=='papi_jeune':
            svg(c,'M -30 -212 L 0 -120 L 30 -212 Z','#FFFFFF'); svg(c,'M -34 -212 L -4 -118 L -40 -160 Z',top,5); svg(c,'M 34 -212 L 4 -118 L 40 -160 Z',top,5)
            svg(c,'M 0 -186 L -26 -200 L -26 -172 Z','#C8433F',4); svg(c,'M 0 -186 L 26 -200 L 26 -172 Z','#C8433F',4)
            ov(c,48,-150,9,9,'#FFD35C',3)
        elif k=='garcon':
            if not dos: svg(c,'M -44 -76 L -34 -122 L 34 -122 L 44 -76 Z','#1C8C87',5); c.drawLine(-18,-196,-18,-158,line('#FFFFFF',6)); c.drawLine(18,-196,18,-162,line('#FFFFFF',6))
            else: svg(c,'M -58 -210 Q 0 -120 58 -210 Z','#1C8C87',5)
        else: svg(c,'M -76 -112 L 76 -112',None,8,'#A8622A'); svg(c,'M -76 -96 L 76 -96',None,5,'#F0B06E')
    L=L or(-96,-98+br*3); R=R or(96,-98-br*3)
    if not backL: bras(c,-66,-178,L[0],L[1],top,objL)
    if not backR: bras(c,66,-178,R[0],R[1],top,objR)
    # tete
    c.save(); c.translate(0,br*2.5); lx,ly=look; c.rotate(lx*3)
    if k=='mamie': ov(c,0,-496,54,50,CH); svg(c,'M -26 -516 Q 0 -492 28 -512',None,4,'#5A3622' if mj else '#8E8B99'); ov(c,0,-344,156,138,CH)
    if k=='jeanne':
        for a in range(-20,201,22): q=math.radians(a); ov(c,math.cos(q)*132,-340-math.sin(q)*118,46,44,'#F3EFEA',5)
        ov(c,0,-344,140,126,'#F3EFEA',0)
    if k=='mariee': svg(c,'M -148 -330 Q -150 -480 0 -484 Q 150 -480 148 -330 Q 176 -240 138 -178 Q 100 -190 92 -230 L -92 -230 Q -100 -190 -138 -178 Q -176 -240 -148 -330 Z','#B5593A')
    if k in('papi','papi_jeune'):
        hc='#F4F1EC' if k=='papi' else '#7A4B2E'
        for d in(-1,1): ov(c,d*134,-318,26,44,hc)
    if k in('garcon',): 
        for d in(-1,1): ov(c,d*138,-300,20,26,SKIN,5)
    ov(c,0,-330,142,128,(CH if k=='mamie' else '#6B4226') if dos else SKIN)
    if not dos:
        fx,fy=lx*20,ly*10
        if k in('mamie','mariee','jeanne'):
            hc={'mamie':'#8A5836' if mj else '#C6C4CE','mariee':'#C4653F','jeanne':'#FFFDF8'}[k]
            c.save(); a=skia.Path(); a.addOval(skia.Rect.MakeLTRB(-144,-460,144,-200)); c.clipPath(a,True)
            ov(c,-78,-466,142,72,hc,5); ov(c,96,-468,110,74,hc,5); c.restore()
            c.drawOval(skia.Rect.MakeLTRB(-142,-458,142,-202),line(OUT,6))
        if rouge: c.drawOval(skia.Rect.MakeLTRB(-140,-456,140,-204),fill('#FF4A4A',int(120*rouge)))
        c.save(); c.translate(fx,fy)
        for d in(-1,1):
            c.drawOval(skia.Rect.MakeLTRB(d*102-24,-272,d*102+24,-244),fill('#FF8E93',150))
            ex,ey=d*55,-310
            if blink: svg(c,f'M {ex-34} {ey} Q {ex} {ey+22} {ex+34} {ey}',None,8)
            else:
                r=46*wide; ov(c,ex,ey,r*.94,r,'#FFFFFF',5)
                px,py=ex+lx*15,ey+ly*15+2; pr=(27 if wide<=1.05 else 20)
                ov(c,px,py,pr,pr*1.1,'#2B1A1F',0); ov(c,px-9,py-11,9,9,'#FFFFFF',0); ov(c,px+8,py+9,5,5,'#FFFFFF',0)
                if k in('mariee','jeanne','mamie'): c.drawLine(ex+d*36,ey-32,ex+d*52,ey-44,line(OUT,6))
            if k in('mamie','papi'): c.drawCircle(ex,ey,53,line('#7A4A2B' if k=='mamie' else '#4A4E5C',8))
            if brow: 
                yb=ey-60; c.drawLine(ex-d*26,yb+ (10 if brow<0 else -10),ex+d*28,yb+(-8 if brow<0 else 8),line('#8E8B99' if k in('mamie','papi','jeanne') else '#5A3622',9))
        if k in('mamie','papi'): c.drawLine(-4,-314,4,-314,line('#7A4A2B' if k=='mamie' else '#4A4E5C',8))
        ov(c,0,-272,9,6,'#F2A48E',0)
        if k in('papi','papi_jeune'):
            bouche(c,mouth,t,-224); mc='#FFFFFF' if k=='papi' else '#7A4B2E'
            svg(c,'M 0 -262 Q 34 -276 62 -238 Q 30 -232 0 -246 Q -30 -232 -62 -238 Q -34 -276 0 -262 Z',mc,5)
        else: bouche(c,mouth,t)
        if k in('mariee','jeanne') and mouth in('smile','grin'):
            for d in(-1,1): svg(c,f'M {d*46} -254 Q {d*54} -240 {d*46} -228',None,5)
        if larmes:
            for d in(-1,1):
                for z in(0,.5):
                    q=(t*.9+z+d*.13)%1; X=d*(74+14*q); Y=-262+q*70; svg(c,f'M {X} {Y-14} Q {X+13} {Y+8} {X} {Y+13} Q {X-13} {Y+8} {X} {Y-14} Z','#8FD3F4',4)
        if sueur:
            q=(t*1.3)%1; svg(c,f'M 118 {-400+q*70} Q 134 {-372+q*70} 118 {-366+q*70} Q 102 {-372+q*70} 118 {-400+q*70} Z','#8FD3F4',4)
        c.restore()
    if k in('garcon','papi','papi_jeune'):
        b1,b2=('#F6A623','#E08A12') if k=='garcon' else('#2C9C9A','#1F7E7D')
        svg(c,'M -140 -372 Q -138 -506 0 -508 Q 138 -506 140 -372 Z',b1)
        for q in(-70,0,70): svg(c,f'M {q} -392 Q {q*.95} -460 {q*.5} -500',None,4,b2)
        rr(c,-148,-404,296,48,24,b2)
        ov(c,0,-520,36,34,'#FFFFFF')
        if k=='garcon' and not dos: svg(c,'M -40 -358 Q -20 -336 -6 -358 Q 12 -334 34 -358 Z','#6B4226',4)
    if k in('mariee','jeanne') or robe: fleur(c,-104,-424,1.0,'#5AA9E6')
    c.restore(); c.restore()
def fleur(c,x,y,s,h):
    for a in range(5): q=a*1.2566; ov(c,x+math.cos(q)*19*s,y+math.sin(q)*19*s,15*s,15*s,h,4*s)
    ov(c,x,y,11*s,11*s,'#FFD35C',3*s)
def bouquet(c,s=1.0,up=1):
    c.save(); c.scale(s,s*up)
    svg(c,'M -34 -36 L 34 -36 L 8 48 L -8 48 Z','#FFF3DC',5)
    for x,y,h in((-34,-48,'#FF7F9C'),(0,-74,'#FFC94D'),(34,-48,'#FF7F9C'),(-14,-44,'#FFFFFF'),(18,-40,'#B58BE0')): fleur(c,x,y,1,h)
    c.restore()

# ---------------------------------------------------------------- la photo (indice : l'ombre au chignon)
PW,PH=640,820
def photo_img():
    s=skia.Surface(PW*2,PH*2); c=s.getCanvas(); c.scale(2,2)
    rr(c,3,3,PW-6,PH-6,8,'#FBF3E2',5)
    c.save(); c.clipRect(skia.Rect.MakeXYWH(34,34,PW-68,PH-96),True)
    m=skia.ColorFilters.Matrix([.62,.30,.10,0,.05, .30,.58,.10,0,.03, .20,.26,.44,0,.0, 0,0,0,1,0])
    c.saveLayer(None,skia.Paint(ColorFilter=m))
    c.drawRect(skia.Rect.MakeWH(PW,PH),grad(0,430,['#BFE3F5','#F3F0DC']))
    for x,y,r in((60,330,110),(200,300,90),(470,300,100),(600,330,120)): ov(c,x,y,r,r*1.1,'#7FB069',5)
    rr(c,-20,330,700,70,4,'#EFE3CB',5)
    for x in range(0,680,56): c.drawLine(x,330,x,400,line(OUT,4))
    c.drawRect(skia.Rect.MakeLTRB(0,396,PW,PH),grad(396,PH,['#A9D27F','#8CBF63']))
    svg(c,'M 90 400 L 90 120 Q 320 -20 550 120 L 550 400',None,20,'#8A5A3A')
    for i in range(17):
        a=i/16; x=lerp(90,550,a); y=120-70*math.sin(math.pi*a); fleur(c,x,y,1.15,['#FF9DB5','#FFFFFF','#FFC94D'][i%3])
    perso(c,212,566,.80,'papi_jeune',0,mouth='grin',R=(112,-140),L=(-96,-98),blink=False)
    perso(c,418,566,.80,'mariee',0,mouth='grin',L=(-108,-150),R=(40,-130),objR=lambda c:bouquet(c,.8),blink=False)
    # ombre de la personne qui prend la photo : chignon + coudes leves
    c.save(); c.translate(300,PH-62)
    sh=skia.Path()
    for r in((-52,-150,52,-58),(-24,-184,24,-140)): sh.addOval(skia.Rect.MakeLTRB(*r))
    q=parse('M -40 -72 L -96 -44 L -122 -96 L -100 -108 L -84 -78 L -46 -92 Z M 40 -72 L 96 -44 L 122 -96 L 100 -108 L 84 -78 L 46 -92 Z M -84 20 L -70 -56 Q 0 -80 70 -56 L 84 20 Z')
    u=skia.Op(sh,q,skia.kUnion_PathOp); u=skia.Op(sh,parse('M -84 20 L -70 -56 Q 0 -80 70 -56 L 84 20 Z'),skia.kUnion_PathOp)
    for d in(-1,1): u=skia.Op(u,parse(f'M {d*44} -40 L {d*112} -52 L {d*124} -78 L {d*50} -128 L {d*40} -112 L {d*90} -76 L {d*56} -66 Z'),skia.kUnion_PathOp)
    c.drawPath(u,fill('#1E3A1A',120)); c.restore()
    c.restore(); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(34,34,PW-68,PH-96),line(OUT,4))
    return s.makeImageSnapshot()
def photo2_img():
    '''photo finale : papi et mamie maries, Jeanne a cote, ombre du garcon (bonnet a pompon)'''
    s=skia.Surface(PW*2,PH*2); c=s.getCanvas(); c.scale(2,2)
    rr(c,3,3,PW-6,PH-6,8,'#FFFFFF',5); c.save(); c.clipRect(skia.Rect.MakeXYWH(34,34,PW-68,PH-96),True)
    c.drawRect(skia.Rect.MakeWH(PW,PH),grad(0,430,['#8ED0F2','#FDEBC8']))
    for x,y,r in((60,330,110),(200,300,90),(470,300,100),(600,330,120)): ov(c,x,y,r,r*1.1,'#7FB069',5)
    rr(c,-20,330,700,70,4,'#EFE3CB',5)
    for x in range(0,680,56): c.drawLine(x,330,x,400,line(OUT,4))
    c.drawRect(skia.Rect.MakeLTRB(0,396,PW,PH),grad(396,PH,['#A9D27F','#8CBF63']))
    svg(c,'M 90 400 L 90 120 Q 320 -20 550 120 L 550 400',None,20,'#8A5A3A')
    for i in range(17):
        a=i/16; x=lerp(90,550,a); y=120-70*math.sin(math.pi*a); fleur(c,x,y,1.15,['#FF9DB5','#FFFFFF','#FFC94D'][i%3])
    perso(c,528,520,.60,'jeanne',0,mouth='grin',blink=False,L=(-120,-250),look=(-.5,0))
    perso(c,176,566,.76,'papi',0,mouth='grin',suit=True,R=(112,-140),blink=False)
    perso(c,366,566,.76,'mamie',0,mouth='grin',robe=True,L=(-108,-150),R=(40,-130),objR=lambda c:bouquet(c,.8),blink=False)
    c.save(); c.translate(300,PH-62)
    u=parse('M -78 20 L -64 -50 Q 0 -72 64 -50 L 78 20 Z')
    for z in(skia.Rect.MakeLTRB(-54,-146,54,-52),skia.Rect.MakeLTRB(-19,-184,19,-146)): q=skia.Path(); q.addOval(z); u=skia.Op(u,q,skia.kUnion_PathOp)
    q=skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(-60,-120,60,-100),8,8); u=skia.Op(u,q,skia.kUnion_PathOp)
    for d in(-1,1): u=skia.Op(u,parse(f'M {d*44} -40 L {d*112} -52 L {d*124} -78 L {d*50} -128 L {d*40} -112 L {d*90} -76 L {d*56} -66 Z'),skia.kUnion_PathOp)
    c.drawPath(u,fill('#1E3A1A',130)); c.restore(); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(34,34,PW-68,PH-96),line(OUT,4)); return s.makeImageSnapshot()
def dos_img():
    s=skia.Surface(PW*2,PH*2); c=s.getCanvas(); c.scale(2,2)
    rr(c,3,3,PW-6,PH-6,8,'#F3E4C4',5); random.seed(3)
    for _ in range(9): c.drawCircle(random.uniform(40,600),random.uniform(40,780),random.uniform(10,46),fill('#D9BE8C',50))
    return s.makeImageSnapshot()
_I={}
def photo(c,x,y,s,rot=0,sx=1,verso=False,n=1):
    if 'p' not in _I: _I['p']=photo_img(); _I['d']=dos_img(); _I['2']=photo2_img()
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*sx,s)
    rr(c,-PW/2+10,-PH/2+14,PW,PH,10,fill('#20131C',70),0)
    c.drawImageRect(_I['d' if verso else('2' if n==2 else 'p')],skia.Rect.MakeXYWH(-PW/2,-PH/2,PW,PH),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); c.restore()

# ---------------------------------------------------------------- decors (mis en cache)
_B={}
def decor(c,name):
    if name not in _B:
        s=skia.Surface(W,H); DEC[name](s.getCanvas()); _B[name]=s.makeImageSnapshot()
    c.drawImage(_B[name],0,0)
def planches(c,y0,c1,c2,n=5):
    c.drawRect(skia.Rect.MakeLTRB(0,y0,W,H),grad(y0,H,[c1,c2]))
    y=y0;st=60
    for i in range(n+2):
        c.drawLine(0,y,W,y,line('#3B2A2E',4,90))
        for x in range((i%2)*170-60,W,340): c.drawLine(x,y,x-10,y+st,line('#3B2A2E',4,70))
        y+=st; st*=1.18
def grenier(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#5A3E48','#A8714F']))
    for i in range(9): x=i*135; c.drawLine(x,0,x,1200,line('#3B2A2E',4,70))
    planches(c,1190,'#B37B4E','#7A4F38')
    poly(c,[(0,0),(430,0),(0,760)],'#6B4636'); poly(c,[(W,0),(650,0),(W,760)],'#6B4636')
    for q in(0,1,2): poly(c,[(0,300+q*190),(300-q*88,60+q*170),(300-q*88,86+q*170),(0,330+q*190)],'#8A5B42',4); poly(c,[(W,300+q*190),(W-300+q*88,60+q*170),(W-300+q*88,86+q*170),(W,330+q*190)],'#8A5B42',4)
    c.drawCircle(540,250,560,radial(540,250,560,'#FFE9A8',150))
    ov(c,540,250,120,120,'#FFF3C9',14,'#4A2F2A'); c.drawLine(540,130,540,370,line('#4A2F2A',10)); c.drawLine(420,250,660,250,line('#4A2F2A',10))
    # cartons, abat-jour, toiles
    for x,y,w,h in((-40,980,230,230),(20,820,170,160),(890,1000,230,210)): rr(c,x,y,w,h,8,'#D6A46C'); c.drawRect(skia.Rect.MakeXYWH(x+w/2-16,y,32,h),fill('#F1D39B',180))
    poly(c,[(900,850),(1010,850),(1050,960),(860,960)],'#E98B7B'); rr(c,946,960,18,42,4,'#7A4F38')
    for d,x in((1,0),(-1,W)):
        for r in(90,150,210): c.drawArc(skia.Rect.MakeLTRB(x-r,-r,x+r,r),0,180,False,line('#FFFFFF',3,70))
        for a in(20,45,70): q=math.radians(a); c.drawLine(x,0,x+d*220*math.cos(q),220*math.sin(q),line('#FFFFFF',3,70))
def salon(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#F7D9A8','#F2BF8D']))
    for x in range(30,W,90): c.drawLine(x,0,x,1100,line('#FFFFFF',14,60))
    rr(c,-20,1090,1120,110,0,'#A86F4A'); planches(c,1195,'#C98F5F','#93603F')
    ov(c,540,1430,560,110,'#C65D5D'); ov(c,540,1430,480,86,'#F0B79A',4)
    # petits cadres
    for x,y,w,h,k in((70,330,220,260,'chat'),(790,330,220,260,'maman'),(90,660,190,190,'mer'),(800,660,190,190,'fleur')):
        rr(c,x,y,w,h,8,'#8A5A3A'); rr(c,x+20,y+20,w-40,h-40,4,'#D8ECF3',4); X,Y=x+w/2,y+h/2
        if k=='chat': ov(c,X,Y+34,52,46,'#F0A860'); poly(c,[(X-46,Y+16),(X-40,Y-40),(X-10,Y-6)],'#F0A860',5); poly(c,[(X+46,Y+16),(X+40,Y-40),(X+10,Y-6)],'#F0A860',5); ov(c,X-18,Y+26,7,9,OUT,0); ov(c,X+18,Y+26,7,9,OUT,0); svg(c,f'M {X-10} {Y+48} Q {X} {Y+58} {X+10} {Y+48}',None,5)
        if k=='maman': ov(c,X,Y+8,62,66,'#8A4B32',5); ov(c,X,Y+16,48,46,SKIN,5); ov(c,X-17,Y+12,7,9,OUT,0); ov(c,X+17,Y+12,7,9,OUT,0); svg(c,f'M {X-14} {Y+32} Q {X} {Y+46} {X+14} {Y+32}',None,5)
        if k=='mer': c.drawRect(skia.Rect.MakeXYWH(x+22,Y+8,w-44,h/2-30),fill('#5AA9E6')); poly(c,[(X-30,Y+20),(X+30,Y+20),(X+18,Y+38),(X-18,Y+38)],'#C8433F',4); poly(c,[(X,Y-44),(X,Y+14),(X+30,Y+14)],'#FFFFFF',4)
        if k=='fleur': fleur(c,X,Y-8,1.7,'#FF7F9C'); c.drawLine(X,Y+22,X,Y+66,line('#5E9B4C',8))
def cuisine(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1250,['#7A4B52','#D98B5F']))
    rr(c,90,330,300,360,12,'#5A3A3E'); rr(c,112,352,256,316,6,grad(352,668,['#2B3566','#6C5B94'])); ov(c,300,430,30,30,'#FFF3C9',0)
    for x,y in((150,400),(200,500),(250,380),(170,600),(330,560)): ov(c,x,y,4,4,'#FFFFFF',0)
    c.drawLine(240,352,240,668,line('#5A3A3E',12)); c.drawLine(112,510,368,510,line('#5A3A3E',12))
    rr(c,660,390,350,24,4,'#5A3A2E'); rr(c,660,590,350,24,4,'#5A3A2E')
    for x,h,k in((690,'#E9C46A',70),(770,'#C8433F',90),(850,'#2C9C9A',60),(930,'#E9C46A',84)): rr(c,x,390-k,58,k,10,h)
    for x,h in((700,'#FFFFFF'),(800,'#BFE3F5'),(900,'#FFFFFF')): ov(c,x+30,552,46,38,h)
    planches(c,1230,'#A86F4A','#6E4634')
    c.drawCircle(540,620,620,radial(540,620,620,'#FFE0A0',130))
def village(c,sky=('#8ED0F2','#FDEBC8')):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1100,sky))
    for x,y,r in((170,230,60),(240,210,80),(320,240,56),(800,330,54),(870,310,72),(940,336,50)): ov(c,x,y,r,r*.72,fill('#FFFFFF',230),0)
    svg(c,'M 0 900 Q 270 700 560 860 Q 830 720 1080 880 L 1080 1300 L 0 1300 Z','#9CCB7A',5)
def sol(c,y=1230):
    c.drawRect(skia.Rect.MakeLTRB(0,y,W,H),grad(y,H,['#E8D3AE','#C9A97C'])); c.drawLine(0,y,W,y,line(OUT,6)); random.seed(5)
    for i in range(46):
        yy=random.uniform(y+30,H); k=(yy-y)/(H-y); rr(c,random.uniform(-40,W),yy,40+70*k,14+18*k,10,'#D9BE92',3,'#A98960')
def maison_papi(c):
    village(c); sol(c)
    rr(c,150,560,800,680,6,'#F7E2C0'); poly(c,[(90,580),(280,300),(820,300),(1010,580)],'#C8604A')
    for y in(370,440,510): c.drawLine(lerp(280,90,(y-300)/280)+10,y,lerp(820,1010,(y-300)/280)-10,y,line('#8E3E30',4))
    rr(c,430,800,210,440,14,'#8A5A3A'); rr(c,455,830,160,150,8,'#A87048',4); rr(c,455,1010,160,190,8,'#A87048',4); ov(c,610,1010,11,11,'#FFD35C',4)
    rr(c,400,1228,270,30,8,'#CFC3B4')
    rr(c,205,760,170,210,10,'#FFFFFF'); rr(c,222,777,136,176,4,'#7A5A62',4)
    rr(c,720,760,170,210,10,'#FFFFFF'); rr(c,737,777,136,176,4,'#BFE3F5',4); c.drawLine(805,777,805,953,line('#FFFFFF',9)); c.drawLine(737,865,873,865,line('#FFFFFF',9))
    for x in(205,720): rr(c,x-14,970,198,44,8,'#A86F4A'); [fleur(c,x+20+i*44,960,1.0,['#FF7F9C','#FFC94D'][i%2]) for i in range(4)]
def maison_jeanne(c):
    village(c,('#9CC7EE','#FFE3C9')); sol(c)
    rr(c,-20,430,1120,810,0,'#FFF1DF')
    random.seed(8)
    for i in range(16): rr(c,random.uniform(0,1000),random.uniform(460,1180),70,30,10,'#F3DCC0',3,'#D9BE9C')
    svg(c,'M -10 440 Q 540 380 1090 440 L 1090 330 Q 540 270 -10 330 Z','#B4654C')
    rr(c,344,568,392,672,20,'#CFC3B4'); rr(c,370,594,340,646,10,'#FFDFA6')
    for x in(60,830): rr(c,x,680,190,250,12,'#4C8FC9'); rr(c,x+22,702,146,206,4,'#FFF0C0',4); c.drawLine(x+95,702,x+95,908,line('#4C8FC9',10))
    for i in range(26): 
        a=i/25; x=300-90*math.sin(a*5); y=1230-a*640; ov(c,x-20,y,24,15,'#6FAE6B',4); 
        if i%3==0: fleur(c,x+12,y,.9,'#FF9DB5')
    for i in range(26):
        a=i/25; x=780+60*math.sin(a*5); y=1230-a*640; ov(c,x+20,y,24,15,'#6FAE6B',4)
        if i%3==1: fleur(c,x-8,y,.9,'#FF9DB5')
    rr(c,320,1226,440,34,8,'#BFB2A2')
def jardin(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,900,['#9AD4F3','#FFF1D6']))
    for x,y,r in((60,850,230),(330,790,190),(760,800,210),(1020,850,240)): ov(c,x,y,r,r*1.15,'#7FB069')
    rr(c,-20,900,1120,130,4,'#EFE3CB')
    for x in range(0,1100,92): c.drawLine(x,900,x,1030,line(OUT,5))
    c.drawRect(skia.Rect.MakeLTRB(0,1026,W,H),grad(1026,H,['#A9D27F','#74AB52'])); c.drawLine(0,1026,W,1026,line(OUT,5))
    svg(c,'M 190 1090 L 190 470 Q 540 200 890 470 L 890 1090',None,38); svg(c,'M 190 1090 L 190 470 Q 540 200 890 470 L 890 1090',None,26,'#8A5A3A')
    for i in range(41):
        a=i/40
        if a<.25: x,y=190,lerp(1060,470,a/.25)
        elif a>.75: x,y=890,lerp(470,1060,(a-.75)/.25)
        else: q=(a-.25)*2; x=(1-q)**2*190+2*q*(1-q)*540+q*q*890; y=(1-q)**2*470+2*q*(1-q)*200+q*q*470
        ov(c,x+16,y+14,24,15,'#6FAE6B',4); fleur(c,x,y,1.75,['#FF9DB5','#FFFFFF','#FFC94D'][i%3])
    random.seed(4)
    for i in range(26): fleur(c,random.uniform(0,W),random.uniform(1120,H),.8,['#FFFFFF','#FFD35C'][i%2])
def port(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,900,['#F6A98A','#FFE6B8'])); ov(c,800,600,110,110,'#FFF3C9',0)
    c.drawRect(skia.Rect.MakeLTRB(0,900,W,1300),grad(900,1300,['#5AA9E6','#3B7DB8'])); c.drawLine(0,900,W,900,line(OUT,4))
    for i in range(14): x=(i*173)%W; y=930+(i*61)%270; svg(c,f'M {x} {y} Q {x+30} {y-16} {x+60} {y} Q {x+90} {y+16} {x+120} {y}',None,5,'#BFE3F5')
    planches(c,1240,'#B98A5E','#7A5038')
    for x in(60,1000): rr(c,x-34,1170,68,120,16,'#5A3A3E')
def bateau(c,x,y):
    c.save(); c.translate(x,y)
    for q in(-90,60): rr(c,q,-330,84,170,8,'#C8433F'); rr(c,q,-330,84,40,8,OUT,0)
    rr(c,-210,-190,440,110,14,'#FFFDF8'); [ov(c,-160+i*66,-136,18,18,'#8ED0F2',5) for i in range(6)]
    svg(c,'M -360 -90 L 380 -90 L 300 90 L -290 90 Z','#33466F'); svg(c,'M -326 -10 L 344 -10',None,10,'#FFFFFF')
    c.restore()
def atelier(c):
    c.drawRect(skia.Rect.MakeWH(W,H),grad(0,1200,['#F9D3C5','#F6E3C5']))
    for y in range(60,1100,120):
        for x in range(40+(y//120%2)*70,W,140): fleur(c,x,y,.55,'#FFFFFF')
    rr(c,-20,1090,1120,120,0,'#FFF6E6'); planches(c,1205,'#D8A878','#A06F4C')
    rr(c,60,360,270,380,14,'#FFFFFF'); rr(c,82,382,226,336,6,grad(382,718,['#8ED0F2','#FDEBC8'])); c.drawLine(195,382,195,718,line('#FFFFFF',14)); c.drawLine(82,540,308,540,line('#FFFFFF',14))
    for d,x in((1,40),(-1,350)): svg(c,f'M {x} 340 L {x+d*96} 340 Q {x+d*60} 560 {x-d*4} 760 Z','#F2938C')
    rr(c,30,322,330,26,12,'#8A5A3A')
    rr(c,-60,1000,300,34,8,'#A8663D'); rr(c,-20,1034,30,210,6,'#8A5A3A'); rr(c,180,1034,30,210,6,'#8A5A3A')
    rr(c,40,930,130,72,20,'#4C8FC9'); rr(c,20,905,170,34,14,'#4C8FC9'); ov(c,176,922,20,20,'#FFD35C',4); c.drawLine(40,930,40,996,line(OUT,8))
    ov(c,560,1420,470,110,'#C98A92'); ov(c,560,1420,400,86,'#F6D7CE',4)
    for i in range(9): 
        x=i*135; svg(c,f'M {x} 120 Q {x+67} 190 {x+135} 120',None,5); poly(c,[(x+36,152),(x+98,152),(x+67,225)],['#FF9DB5','#FFD35C','#8FC1E8'][i%3],4)
def mannequin(c,x,y,s=1):
    '''la robe blanche sur son pied'''
    c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-120,-22,120,22),fill('#20131C',60))
    rr(c,-9,-120,18,120,4,'#8A5A3A'); ov(c,0,-6,70,16,'#8A5A3A'); rr(c,-20,-478,40,50,10,'#E9C9A0'); ov(c,0,-484,24,16,'#8A5A3A')
    svg(c,'M -84 -430 Q 0 -390 84 -430 Q 96 -340 62 -280 Q 120 -160 190 -40 Q 0 14 -190 -40 Q -120 -160 -62 -280 Q -96 -340 -84 -430 Z','#FFFDF8')
    for q in(-1,1): ov(c,q*92,-404,34,30,'#FFFDF8'); svg(c,f'M {q*30} -260 Q {q*60} -150 {q*90} -34',None,5,'#DCD0D6')
    svg(c,'M 0 -260 L 0 -24',None,5,'#DCD0D6'); svg(c,'M -64 -280 Q 0 -258 64 -280',None,16,'#8FC1E8'); 
    for i in range(5): ov(c,-120+i*60,-44+abs(i-2)*-4,9,9,'#8FC1E8',3)
    c.restore()
DEC=dict(jardin=jardin,port=port,atelier=atelier,grenier=grenier,salon=salon,cuisine=cuisine,maison_papi=maison_papi,maison_jeanne=maison_jeanne)
def buisson(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    svg(c,'M -260 60 Q -300 -60 -200 -90 Q -190 -180 -90 -160 Q -30 -230 50 -170 Q 150 -210 180 -110 Q 290 -90 260 60 Z','#5E9B4C')
    for a,b in((-170,-40),(-60,-90),(60,-60),(170,-30),(-20,-10),(-120,20),(110,20)): svg(c,f'M {a-22} {b} Q {a} {b-22} {a+22} {b}',None,5,'#3F7436')
    for a,b in((-200,-20),(-90,-110),(100,-110),(210,-40),(20,-40)): fleur(c,a,b,.9,'#FFFFFF')
    c.restore()
def cam(c,z,fx,fy):
    """z>=1 ; vise (fx,fy) sans sortir du decor"""
    hw,hh=W/2/z,H/2/z; fx=max(hw,min(W-hw,fx)); fy=max(hh,min(H-hh,fy)); c.translate(W/2,H/2); c.scale(z,z); c.translate(-fx,-fy)
_V={}
def finition(c,mots,t,etiq,dark=95):
    """vignette, etiquette du haut, legende mot par mot (y=1480)"""
    if dark not in _V: _V[dark]=skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,H/2),1180,[0,0,col('#1A0E18',dark)],[0,.62,1]))
    c.drawRect(skia.Rect.MakeWH(W,H),_V[dark])
    w=font(38).measureText(etiq)+64; rr(c,540-w/2,120,w,66,33,'#FFFFFF',5); text(c,etiq,540,167,38,'#C8433F')
    for a,b,m in mots:
        if a<=t<b:
            k=.86+.14*pop((t-a)/.12); c.save(); c.translate(540,1480); c.scale(k,k); text(c,m,0,34,100,'#FFFFFF',24,mx=940); c.restore()
def mots(ligne,dur,deb):
    ws=[]
    for w in ligne.replace('«','').replace('»','').split():
        if ws and all(ch in '?!:;.,…' for ch in w): ws[-1]+=' '+w if w!=':' else ''
        else: ws.append(w)
    ws=[w.strip(',.:;') if not w.endswith('...') else w for w in ws]
    p=[len(w)+2.2 for w in ws]; s=sum(p); r=[]; a=deb
    for w,q in zip(ws,p): b=a+dur*q/s; r.append([a,b,w]); a=b
    r[-1][1]+=.35; return r
