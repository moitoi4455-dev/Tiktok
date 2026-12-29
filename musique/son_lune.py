"""Musique (« Au clair de la lune », air traditionnel), voix de 1860 imitee par synthese, bruitages, mixage. Usage : python3 son_lune.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from lune import *
from instruments import *
tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T_=lambda i,mot,k=0: ST[i]+at(i,mot,k)
A=[(65,1),(65,1),(65,1),(67,1),(69,2),(67,2),(65,1),(69,1),(67,1),(67,1),(65,4)]           # en fa
BB=[(67,1),(67,1),(67,1),(67,1),(62,2),(62,2),(67,1),(65,1),(64,1),(62,1),(60,4)]
AH=[(53,57,60),(53,57,60),(53,57,60),(48,55,58)]; AH=[(53,57,60),(48,55,58),(53,57,60),(53,57,60)]; BH=[(48,55,60),(50,57,62),(55,59,62),(48,55,60)]
mn=lambda m:{69:68,57:56,64:63}.get(m,m)
def basson(m,d): return cuivre(m-12,d*.6)*1.2
def pizz(m,d): return guitare(m,1,.35)
def chante(m,d,g0=1):   # voix « aaa » de synthese : fort = grave si m bas
    q=np.arange(int(sr*(d+.05)))/sr; f=f_(m); vb=1+.012*np.sin(2*np.pi*5.5*q)*np.minimum(1,q/.15); ph=2*np.pi*np.cumsum(f*vb)/sr; y=0; k=2**((m-50)/24)
    for h in range(1,26):
        fr=f*h
        if fr>5200: break
        a=sum(w*np.exp(-((fr-c0*k)/(b0*k))**2) for c0,b0,w in((680,190,1),(1080,200,.7),(2500,350,.25)))+.05/h; y=y+a*np.sin(h*ph)
    e=np.minimum(1,q/.03)*np.minimum(1,np.maximum(0,(d+.05-q)/.06)); return y*e*.45
def joue(T,bt,mel,ac,vx,gm=.6,gh=.25,harm='arp',mineur=False,fin=1e9):
    p=0
    for m,l in mel:
        t0=T+p*bt
        if t0<fin: [pose(m_,t0,v((mn(m) if mineur else m)+o,l*bt*.97),gm*g_) for v,g_,o in vx]
        p+=l
    for k,a in enumerate(ac):
        t0=T+k*4*bt; a=tuple(mn(z) for z in a) if mineur else a
        if t0>=fin: break
        pose(m_,t0,guitare(a[0]-(12 if a[0]>48 else 0),1,1.3),gh*1.2)
        if harm=='arp': [pose(m_,t0+h*bt/2,guitare((a[0],a[1],a[2],a[1]+12,a[2],a[1],a[2],a[1])[h],1),gh*.55) for h in range(1,8) if t0+h*bt/2<fin]
        elif harm=='marche': [pose(m_,t0+h*bt,guitare(z,1,.5),gh*.65) for h in(1,3) for z in a]; pose(m_,t0+2*bt,guitare(a[2]-12,1,.8),gh)
        [pose(m_,t0,nappe(z,4*bt),gh*.35) for z in a]
# 1) accroche : carillon et flute ; puis le silence, juste une nappe
b1=(ST[2]-.05)/22; b1=ST[1]/11; joue(0,b1/1.0*1.0,A,AH[:3],[(boite,1.0,0),(flute,.45,0)],.70,.32)
[pose(m_,ST[1]+k*.78,boite(z,1),.40) for k,z in enumerate((65,60,57,53))]; [pose(m_,ST[1],nappe(z,3.0),.16) for z in(41,53,56,60)]
# 2) France 1860, la machine : air complet, guitare et basson
b2=(ST[5]-ST[2])/48; joue(ST[2],b2,A+A+BB,AH+AH+BH,[(guitare,1.0,0),(flute,.35,0),(pizz,.4,12)],.62,.28)
# 3) avril : flute seule, mysterieuse
b3=(ST[6]-ST[5])/8; joue(ST[5],b3,A[:6],AH[:2],[(flute,.9,-12),(boite,.35,12)],.6,.25)
# 4) impossible : descente ; machine : air en mineur
t4=T_(6,'Sa')-.1; [pose(m_,ST[6]+k*(t4-ST[6])/6,pizz(z,1),.5) for k,z in enumerate((62,65,68,67,62,56))]; b4=(ST[7]-t4)/8; joue(t4,b4,A[:6],AH[:2],[(basson,1,0),(pizz,.5,0)],.55,.28,'marche',True)
# 5) Edison : petite marche originale
b5=(ST[8]-ST[7])/16; joue(ST[7],b5,[(65,.5),(69,.5),(72,1),(70,.5),(69,.5),(67,1),(67,.5),(70,.5),(74,1),(72,2),(77,1),(74,.5),(72,.5),(70,1),(69,1),(67,.5),(69,.5),(65,2)],[(53,57,60),(55,58,62),(46,53,58),(53,57,60)],[(cuivre,.8,0),(pizz,.5,12)],.5,.32,'marche')
# 6) 2008 : arpege d'enquete
def enquete(a,b,g=.40):
    k=int(round((b-a)/.155)); s_=(b-a)/k
    for j in range(k):
        ch=[(50,57,62,65),(48,55,60,64),(46,53,58,62),(45,52,57,61)][j//8%4]; pose(m_,a+j*s_,pizz(ch[[0,1,2,3,2,1,2,3][j%8]]+12,1),g)
        if j%8==0: [pose(m_,a+j*s_,nappe(z,8*s_),.13) for z in ch[:3]]
tc=ST[9]+at(9,'chante')-.05; enquete(ST[8],tc-.15)
# 7) apres le chant aigu : petite valse etonnee ; erreur : emballement
tv=T_(9,'Une'); enquete(tv,ST[10],.32)
k=0; t0=ST[10]
while t0<ST[11]-.1: pose(m_,t0,pizz((65,69,72,77,75,72,69,66)[k%8]+(k//8),1),.42); k+=1; t0=ST[10]+.12*k-.0006*k*k
# 8) diapason
enquete(ST[11],T_(11,'diapason')-.1,.36); td=T_(11,'diapason')-.05; b8=(ST[12]-td)/8; joue(td,b8,A[:6],AH[:2],[(boite,.8,0)],.45,.28)
# 9) homme : accords suspendus, puis revelation
p0,p1=pause(12); th=ST[12]+p1-.05; te=T_(12,'Édouard')-.1
[pose(m_,th,nappe(z,te-th),.2) for z in(48,55,58,64)]; [pose(m_,th+.25*q,boite(z,1),.3) for q,z in enumerate((60,64,67,70,72,76,79)) if th+.25*q<te]
b9=(tot-1.7-te)/12.5; joue(te,b9,A,AH,[(accord,.55,0),(flute,.6,0),(boite,.6,12)],.62,.30)
m_=m_[:n]; ir=rng.standard_normal(int(.9*sr))*np.exp(-np.arange(int(.9*sr))/sr*6.5); ir*=.22/np.sqrt((ir**2).sum()); m_=m_+ss.fftconvolve(m_,ir)[:n]
g_=np.ones(n); L=[0,ST[1],ST[2],ST[5],ST[6],ST[7],ST[8],tc-.15,tv,ST[10],ST[11],ST[12],th,te,tot]
for a,b in zip(L,L[1:]):
    i,j=int(a*sr),int(b*sr); q=np.sqrt((m_[i:j]**2).mean()); g_[i:j]=.13/q if (a,b) not in((tc-.15,tv),(ST[12],th)) else 0
g_=ss.fftconvolve(np.pad(g_,(2205,2205),'edge'),np.ones(4411)/4411,'valid')[:n]; m_=np.tanh(m_*g_*1.1)
# la « voix de 1860 » : vite et aigu, puis deux fois plus lent et une octave plus bas
vx=np.zeros(n+sr*2)
def phrase(T,bt,o,g,fin):
    p=0
    for m,l in A:
        if T+p*bt>=fin-.05: break
        pose(vx,T+p*bt,chante(m+o,min(l*bt,fin-T-p*bt)*.96),g); p+=l
bt=.165; phrase(tc+.05,bt,7,1.0,tv+.10); phrase(T_(10,'la'),bt,7,.38,ST[11]-.1)
s0=ST[12]+pause(12)[0]-.10; phrase(s0,2*bt,-5,1.15,th+.1); phrase(th+.35,2*bt,-5,.30,te-.1)
b_,a_=ss.butter(2,[260/(sr/2),3400/(sr/2)],'band'); vx=ss.lfilter(b_,a_,vx)[:n]; act=ss.fftconvolve((np.abs(vx)>.004).astype(float),np.ones(4410)/4410,'same').clip(0,1)
cr=rng.standard_normal(n)*.012+(rng.random(n)>.9996)*rng.uniform(-.35,.35,n); vx=vx/np.abs(vx).max()*.55+ss.lfilter(b_,a_,cr)*act*.8
v=np.zeros(n+sr)
for i in range(N): w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; pose(v,ST[i]+DEB[i],a)
v=v[:n]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.28*sr))/(.28*sr),'same'); duck=1-.55*np.clip(env*1.6,0,1); q=np.arange(n)/sr
niv=np.interp(q,[0,1.0,1.8,te,te+.2,ST[14],tot-1.4,tot-1.0,tot],[1.5,1.25,.66,.62,.78,.70,.72,.95,.95])
fx=np.zeros(n+sr*2)
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
def pop_(T,g=.13): x=np.arange(int(.09*sr))/sr; pose(fx,T,np.sin(2*np.pi*np.cumsum(np.linspace(420,980,len(x)))/sr)*np.exp(-x*32),g)
def souffle(T,g=.10): z=bq(.3,500,5000,0); pose(fx,T,z*np.sin(np.pi*np.linspace(0,1,len(z)))**2,g)
def coup(T,g=.5): pose(fx,T,bq(.35,60,420,13),g); pose(fx,T,bq(.05,800,5000,50),g*.6)
def ting(T,f=1500,g=.1): x=np.arange(int(.9*sr))/sr; pose(fx,T,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.7*f*x))*np.exp(-x*6),g)
souffle(T_(0,'vieux')-.15,.14); [pose(fx,ST[1]+.1+k*.1,bq(.04,1200,7000,70),.13) for k in range(10)]; coup(T_(1,'personne')-.1,.3); pop_(T_(1,'pu'))
for k in range(16): pose(fx,ST[2]+.1+k*.13,bq(.06,300,2200,45),.16)      # sabots
[pose(fx,T_(2,'un')+k*.2,bq(.05,1500,6000,60),.18) for k in range(4)]; pop_(T_(2,'rêve')-.1); souffle(T_(3,'un')-.2)
[ting(T_(3,w),f) for w,f in(('un',1200),('une',1500),('pointe',1900))]
for k in range(8): pose(fx,ST[4]+.1+k*.29,bq(.22,1800,6500,4)*np.sin(np.linspace(0,np.pi,int(.22*sr))),.10)   # la pointe gratte
[pop_(T_(4,'Chaque')+.1+k*.18) for k in range(3)]; pose(fx,ST[5]+.12,bq(.05,900,6000,55),.3); souffle(T_(5,'quel')-.2,.14); ting(T_(5,'«')-.05,2100)
coup(T_(6,'On')-.05,.45); ting(T_(6,'écrire'),1800); coup(T_(6,'pas',1),.35); [pose(fx,ST[7]+.1+k*.1,bq(.04,1200,7000,70),.13) for k in range(9)]; souffle(T_(7,'Ed')-.25,.14); ting(T_(7,'rejoue'),1700)
z=bq(1.3,900,5000,1.2); pose(fx,T_(7,'C'),z*(rng.random(len(z))>.4),.07)
pose(fx,ST[8]+.4,bq(.5,150,1200,3),.22); ting(T_(8,'retr'),1600); x=np.arange(int(1.5*sr))/sr; pose(fx,T_(8,'et'),np.sin(2*np.pi*np.cumsum(500+500*x)/sr)*.5*(np.sin(2*np.pi*14*x)>0),.035)
souffle(tc-.2,.14); [pop_(T_(9,w,k)-.05) for w,k in(('femme',0),('enfant',0))]; coup(ST[10]+.02,.45)
for k in range(2): x=np.arange(int(.14*sr))/sr; pose(fx,ST[10]+.12+k*.2,np.sign(np.sin(2*np.pi*620*x))*np.exp(-x*6),.05)
souffle(T_(11,'À')-.05,.12); x=np.arange(int(2.2*sr))/sr; [pose(fx,T,np.sin(2*np.pi*440*x)*np.exp(-x*1.4),g) for T,g in((T_(11,'diap'),.16),(T_(11,'qui'),.10))]
x=np.arange(int(.9*sr))/sr; pose(fx,ST[12]+.12,np.sin(2*np.pi*np.cumsum(900*np.exp(-x*1.9))/sr)*np.linspace(1,0,len(x)),.09)
coup(th+.02,.4); coup(te,.35); ting(te+.05,1400,.12); souffle(T_(13,'Nous')-.2,.16); ting(T_(13,'si'),2000); pop_(T_(14,'quoi'))
fx=fx[:n]; mu=m_*niv*duck*.80; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.7
y=v*.98+(mu+fx*.8+vx*.95)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(N): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8),'chant',rm(vx[a:b]*.62))
print('chant aigu',rm(vx[int(tc*sr):int(tv*sr)]*.95),'chant grave',rm(vx[int(s0*sr):int(th*sr)]*.95),'1re s',rm(mu[:sr]),'crete',np.abs(y).max(),'nan',np.isnan(y).any(),'b9',b9)
