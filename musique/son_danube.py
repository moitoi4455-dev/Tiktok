"""Musique : theme du Beau Danube bleu (Johann Strauss II, 1867, domaine public), arrange et joue ici par synthese. Usage : python3 son_danube.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from danube import *
from instruments import *
tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T=lambda i,mot,k=0: ST[i]+at(i,mot,k)
q_=BAR/3
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
# theme : (temps depuis la levee, hauteur, duree, echo)
PH=[]
def phr(b,ns,e1,e2): # b = premier temps de la 1re mesure (en temps), levee juste avant
    a,m,z,top=ns; PH.extend([(b-1,a,1,0),(b,a,1,0),(b+1,m,1,0),(b+2,z,1,0),(b+3,top,2,0)]+[(b+k,p,.55,1) for k,p in((5,e1),(6,e1),(8,e2),(9,e2))])
phr(0,(62,66,69,69),81,78); phr(12,(62,66,69,69),81,79); phr(24,(61,64,71,71),83,79); phr(36,(61,64,71,71),83,78)
phr(48,(62,66,69,74),86,81); phr(60,(62,66,69,74),86,83)
PH+=[(71,64,1,0),(72,64,1,0),(73,67,1,0),(74,71,1,0),(75,71,4,0),(79,68,1,0),(80,69,1,0),(81,78,4,0),(85,74,1,0),(86,66,1,0),(87,66,2,0),(89,64,1,0),(90,71,2,0),(92,69,1,0),(93,62,2.5,0)]
D_,A7,G_,Em=(50,57,62,66),(45,55,61,64),(43,59,62,67),(40,55,59,64)
HA=[D_]*7+[A7]*8+[D_]*4+[D_]*3+[G_]*2+[Em]*3+[D_]*2+[A7]*2+[D_]
HA=HA[:32]
def cel(m,d): return boite(m,d)*.9
def cordes(m,d):
    x=np.arange(int(sr*(d+.12)))/sr; f=f_(m); e=np.minimum(1,x/.05)*np.minimum(1,np.maximum(0,(d+.12-x)/.12)); y=0
    for dt in(-.003,0,.003):
        ph=2*np.pi*f*(1+dt)*(x+.0007*np.sin(2*np.pi*5.6*x)/5.6*np.minimum(1,x/.3)*3)
        for h in range(1,9): y=y+np.sin(h*ph)/h**1.15*np.exp(-h*.06)
    return .28*e*y
def choeur(m,d):   # voix d'hommes « ah » synthetiques
    x=np.arange(int(sr*(d+.1)))/sr; f=f_(m-12); y=0
    for dt in(-.006,0,.005):
        ph=2*np.pi*np.cumsum(f*(1+dt)*(1+.008*np.sin(2*np.pi*5.2*x+dt*900)))/sr
        for h in range(1,18):
            a=sum(w*np.exp(-((f*h-c0)/b0)**2) for c0,b0,w in((650,170,1),(1080,200,.7),(2500,350,.25)))+.05/h; y=y+a*np.sin(h*ph)
    return .5*y*np.minimum(1,x/.05)*np.minimum(1,np.maximum(0,(d+.1-x)/.1))
def tim(m=38): x=np.arange(int(.6*sr))/sr; return np.sin(2*np.pi*np.cumsum(f_(m)*(1+.6*np.exp(-x*40)))/sr)*np.exp(-x*6)
def pizz(m,d): return guitare(m,1,.35)
mino=lambda m:m-1 if m%12 in(6,11) else m
def joue(t0,a,b,vx,gm=.5,gh=.3,harm='valse',b0=0,mi=False,oc=0,echo=(cel,.5),max_b=32):
    """joue de a a b ; t0 = 1er temps de la mesure b0 du theme"""
    f=mino if mi else(lambda m:m)
    for k,m,d,e in PH:
        s_=t0+(k-b0*3)*q_
        if s_<a-.02 or s_>b-.08 or k>=max_b*3: continue
        d=min(d*q_,b-s_)
        if e:
            if echo: pose(m_,s_,echo[0](f(m),d),gm*echo[1])
        else: [pose(m_,s_,v(f(m)+oc,d),gm*g_) for v,g_ in vx]
    for j in range(b0,max_b):
        s_=t0+(j-b0)*BAR; ac=HA[j]
        if s_>b-.1: break
        if s_<a-.02: continue
        if harm in('valse','plein'):
            pose(m_,s_,guitare(ac[0]-(12 if ac[0]>47 else 0),1,1.2),gh*1.5)
            for h in(1,2): 
                if s_+h*q_<b-.08: [pose(m_,s_+h*q_,guitare(f(z),1,.45),gh*.62) for z in ac[1:]]
        if harm=='plein': pose(m_,s_,tim(38 if ac is not A7 else 33),gh*1.0); [pose(m_,s_+h*q_,bq(.07,3500,9000,45),gh*.35) for h in(1,2)]; [pose(m_,s_,nappe(z,min(BAR,b-s_)),gh*.4) for z in ac[1:]]
        if harm=='nappe': [pose(m_,s_,nappe(f(z),min(BAR*1.1,b-s_)),gh*.75) for z in ac]
        if harm=='arp': [pose(m_,s_+h*q_/2,boite(f(z),1),gh*.55) for h,z in enumerate((ac[1],ac[2],ac[3],ac[3]+12,ac[3],ac[2])) if s_+h*q_/2<b-.08]
G0=q_+.02
# 1) accroche : les cinq notes tout de suite, tutti
c1=ST[1]; joue(G0,0,c1,[(cordes,1),(cuivre,.35),(cel,.5)],.6,.36,'plein')
joue(G0,c1,ST[2],[(basson:=lambda m,d:cuivre(m-12,d*.6)*1.1,1)],.55,.34,'valse',echo=(pizz,1.0))
joue(G0,ST[2],ST[3],[(flute,.9)],.5,.34,'nappe',mi=True,echo=(flute,.35))
joue(G0,ST[3],ST[4],[(choeur,1.2),(cordes,.25)],.55,.30,'valse',echo=(lambda m,d:choeur(m-12,d),.9))
tb=T(4,'transformé')-.05; t5=T(4,'on')-.1
joue(G0,ST[4],tb,[(flute,.6),(pizz,.7)],.5,.30,'valse'); joue(G0,tb,t5,[(cordes,.7)],.5,.3,'arp'); joue(G0,t5,ST[5],[(cordes,1),(cuivre,.4),(cel,.4)],.6,.38,'plein')
# 2) question
for i,z in enumerate((50,57,62,65,69,71,74,77,81,83)): pose(m_,ST[5]+.05+i*.24,boite(z-12,1),.55)
[pose(m_,ST[5],nappe(z,2.4),.30) for z in(38,50,56,62)]; td=T(5,"dans")-.1; [pose(m_,td,cordes(z,1.2),.40) for z in(50,57,64,68,74)]
# 3) Paris : le theme repart
t0=ST[6]+q_+.05; tj=T(6,'juste')-.1; te=T(6,'et')-.1; ts=T(6,'sans')-.1
joue(t0,ST[6],ts,[(flute,.8),(pizz,.5)],.5,.32,'valse'); joue(t0,ts,tj,[(flute,.6)],.42,.2,'nappe'); joue(t0,tj,te,[(cordes,1.1)],.55,.34,'valse',echo=(cordes,.6)); joue(t0,te,ST[7],[(cordes,1),(cuivre,.5),(cel,.4)],.6,.4,'plein')
tf=T(7,'un',1)-.1; joue(t0,ST[7],tf,[(cel,.8)],.5,.3,'arp'); joue(t0,tf,ST[8],[(cel,.8),(flute,.4),(cordes,.35)],.5,.36,'nappe',oc=0)
# 4) le disque ; la musique s'arrete net sur « n'est pas dessus »
stop=T(8,"n'est")-.05; joue(t0,ST[8],stop,[(pizz,.9),(cel,.5)],.5,.3,'arp')
x=np.arange(int(.45*sr))/sr
# 5) depart
t10=ST[9]; tl=T(9,"l'envoie")-.1; tv=T(9,'à')-.1
[pose(m_,t10,nappe(z,tl-t10),.35) for z in(38,45,50,57)]
for i in range(int((tl-t10)/.12)): pose(m_,t10+i*.12,pizz((50,57,62,66)[i%4]+12*(i//10),1),.18+.012*i)
[pose(m_,tl,cordes(z,1.1),.38) for z in(45,57,61,64,69)]; pose(m_,tl,tim(33),.6)
for i in range(16): pose(m_,tl+i*(tv-tl)/16,cel(57+[0,4,7,10,12,16,19,22][i%8]+(12 if i>7 else 0),1),.35)
joue(tv+q_*.5,tv,ST[10],[(cordes,.9),(cel,.6)],.55,.34,'plein',b0=16)
ta=T(10,'elle')-.1; joue(ST[10]+q_,ST[10],ta,[(pizz,1)],.5,.3,'arp',b0=20); joue(ta+q_*.4,ta,ST[11],[(cordes,1),(cuivre,.4),(cel,.4)],.55,.36,'plein',b0=24)
# 6) revelation du nom : roulement puis tutti jusqu'a l'accord final
rv=T(11,'le')-.02; 
for i in range(int((rv-ST[11])/.055)): pose(m_,ST[11]+i*.055,tim(33),.10+.30*i*.055/(rv-ST[11]))
t1=rv+q_; fin=t1+9*BAR; joue(t1,rv-.03,fin-.02,[(cordes,1),(cuivre,.5),(cel,.4),(flute,.3)],.6,.38,'plein',max_b=8)
[pose(m_,t1+7*BAR+h*q_,cordes(z,q_*.9),.5) for h,z in((3,76),(4,73),(5,69))]; pose(m_,t1+8*BAR,guitare(33,1,1.3),.5); [pose(m_,t1+8*BAR+h*q_,guitare(z,1,.45),.25) for h in(1,2) for z in A7[1:]]
[pose(m_,fin,v(z,1.0),g_) for z in(50,57,62,66,74) for v,g_ in((cordes,.35),(cuivre,.2),(cel,.25))]; pose(m_,fin,tim(26),.8)
print('accord final',round(fin,2),'/',round(tot,2))
m_=m_[:n]; ir=rng.standard_normal(int(.9*sr))*np.exp(-np.arange(int(.9*sr))/sr*6); ir*=.20/np.sqrt((ir**2).sum()); m_=m_+ss.fftconvolve(m_,ir)[:n]
Z=[(stop,ST[9])]; 
for a,b in Z: i,j=int(a*sr),int(b*sr); m_[i:j]*=np.exp(-np.arange(j-i)/sr*45)
L=sorted({0,c1,ST[2],ST[3],ST[4],tb,t5,ST[5],td,ST[6],ts,tj,te,ST[7],tf,ST[8],stop,ST[9],tl,tv,ST[10],ta,ST[11],rv,fin,tot}); g_=np.ones(n)
for a,b in zip(L,L[1:]):
    i,j=int(a*sr),int(b*sr); mu=abs(a-stop)<1e-6; g_[i:j]=.13/max(np.sqrt((m_[i:j]**2).mean()),1e-3) if not mu else g_[i-1]
    if abs(a-ST[11])<1e-6: g_[i:j]*=.8
g_=ss.fftconvolve(np.pad(g_,(441,441),'edge'),np.ones(883)/883,'valid')[:n]; m_=np.tanh(m_*g_*1.1)
v=np.zeros(n+sr)
for i in range(N): w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; pose(v,ST[i]+DEB[i],a)
v=v[:n]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.28*sr))/(.28*sr),'same'); duck=1-.55*np.clip(env*1.6,0,1); q=np.arange(n)/sr
niv=np.interp(q,[0,1.0,1.8,tot-1.5,tot-1.1,tot],[1.5,1.2,.68,.72,1.0,1.0])
fx=np.zeros(n+sr*2)
def pop_(T,g=.13): x=np.arange(int(.09*sr))/sr; pose(fx,T,np.sin(2*np.pi*np.cumsum(np.linspace(420,980,len(x)))/sr)*np.exp(-x*32),g)
def souffle(T,g=.10,d=.3): z=bq(d,500,5000,0); pose(fx,T,z*np.sin(np.pi*np.linspace(0,1,len(z)))**2,g)
def coup(T,g=.5): pose(fx,T,bq(.35,60,420,13),g); pose(fx,T,bq(.05,800,5000,50),g*.6)
def ting(T,f=1500,g=.1): x=np.arange(int(.9*sr))/sr; pose(fx,T,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.7*f*x))*np.exp(-x*6),g)
def plo(T,g=.4): pose(fx,T,bq(.9,250,3500,5),g); [pose(fx,T+.2+i*.07,np.sin(2*np.pi*(500+90*(i*7%5))*np.arange(int(.06*sr))/sr*(1+np.arange(int(.06*sr))/sr*6))*np.exp(-np.arange(int(.06*sr))/sr*45),.10) for i in range(9)]
def fus(T,d,g,a=200,b=1500): x=np.arange(int(d*sr))/sr; pose(fx,T,np.sin(2*np.pi*np.cumsum(a*(b/a)**(x/d))/sr)*np.sin(np.pi*x/d)**.7,g*.35); souffle(T,g,d)
pop_(.02,.2); plo(T(0,'piscine')-.10,.42); ting(T(1,'premières'),1300,.08); souffle(T(1,"C'est")-.3); coup(T(1,"C'est")-.1,.3); [pose(fx,T(1,'policier')+k*.11,bq(.07,2500,7000,30),.07) for k in range(7)]
pose(fx,ST[2],bq(5.6,300,900,0)*np.sin(np.pi*np.linspace(0,1,int(5.6*sr))),.07); coup(T(2,'perdre'),.35); x=np.arange(int(.7*sr))/sr; pose(fx,T(2,'moral'),np.sin(2*np.pi*np.cumsum(900*np.exp(-x*2.6))/sr)*np.exp(-x*1.5),.10); coup(T(2,'zéro'),.4)
pop_(T(3,'valse')-.1,.2); ting(T(3,'pour'),1700,.12); [pop_(T(3,'pour')+k*.09,.07) for k in range(8)]; plo(ST[4]+.05,.16); plo(T(4,'un'),.2); fus(tb,1.0,.14,150,700); coup(tb+1.0,.4); [ting(tb+1.0+k*.12,1500+200*k,.06) for k in range(3)]; souffle(t5-.2)
[pop_(ST[5]+.15+k*.3,.07) for k in range(6)]; fus(td-.05,1.0,.2,150,1400)
souffle(ST[6]+.1,.12,1.0); [pop_(ST[6]+.2+k*.2,.08) for k in range(6)]; pose(fx,T(6,'sans')+.3,bq(.4,1500,8000,4),.30); coup(te,.4)
z=bq(ST[7]-te,600,3200,0); pose(fx,te,z*np.sin(np.pi*np.linspace(0,1,len(z)))**.6,.16)
[pose(fx,ST[7]+k*.06,bq(.03,2500,8000,90),.10) for k in range(15)]; [pose(fx,tf+k*.045,bq(.02,1500,5000,120),.05) for k in range(40)]; ting(T(7,'la'),1900,.12)
coup(T(8,'1977')-.05,.35); fus(T(8,'une')-.1,1.1,.18); ting(T(8,'disque')-.1,2000,.14); [pop_(T(8,'extra')+k*.13,.12) for k in range(4)]
pose(fx,stop-.03,bq(.35,900,6000,7)*np.sin(2*np.pi*np.cumsum(np.linspace(30,9,int(.35*sr)))/sr),.35); coup(stop+.05,.5)
x=np.arange(int(.5*sr))/sr; [pose(fx,T(8,'dessus')+k*.24,cuivre(z,.2 if k<2 else .45),.30) for k,z in enumerate((57,56,55))]
coup(T(9,'2025')-.1,.35); pose(fx,ta_:=T(9,'une')-.1,bq(.8,100,500,1)*.6,.18); fus(tl,1.0,.28,250,2200); souffle(tv-.1,.16,1.4)
[pose(fx,ST[10]+.05+k*.045,bq(.02,2500,8000,110),.10) for k in range(20)]; ting(ST[10]+1.0,1600,.12); fus(ta,1.0,.26,300,1300); pop_(T(10,'partie')-.1,.2)
coup(rv,.35); ting(rv+.05,1500,.12); mi=T(11,"l'Autriche")-.1; [pose(fx,T(11,'et')+k*.5,bq(.03,1800,6000,90),.14) for k in range(int((mi-T(11,'et'))/.5)+1)]
for f in(330,392.5,523,662): x=np.arange(int(2.4*sr))/sr; pose(fx,mi,np.sin(2*np.pi*f/2*x)*np.exp(-x*2),.07)   # cloche de minuit
[(pose(fx,mi+a,bq(.5,80,900,8),.32),pose(fx,mi+a+.12,bq(.6,3000,9000,6),.12)) for a in(0,.5,.95,1.45)]
[pop_(T(12,'ils')+k*.18,.09) for k in range(5)]; coup(T(12,'ou')-.05,.25); pop_(tot-1.4,.25)
fx=fx[:n]; mu=m_*niv*duck*.8; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.7
y=v*.98+(mu+fx*.8)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(N): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8))
print('silence',[rm(mu[int((a+.1)*sr):int(b*sr)]) for a,b in Z],'1re s',rm(mu[:sr]),'crete',np.abs(y).max(),'nan',np.isnan(y).any())
