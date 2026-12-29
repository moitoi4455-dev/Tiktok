"""Musique (air de 1893, domaine public), bruitages, mixage. Usage : python3 son_anniv.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from anniv import *
from instruments import *
tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T_=lambda i,mot,k=0: ST[i]+at(i,mot,k)
# air en fa, 3 temps, levee d'un temps
MEL=[(60,.75),(60,.25),(62,1),(60,1),(65,1),(64,2),(60,.75),(60,.25),(62,1),(60,1),(67,1),(65,2),(60,.75),(60,.25),(72,1),(69,1),(65,1),(64,1),(62,1),(70,.75),(70,.25),(69,1),(65,1),(67,1),(65,2)]
AC=[(53,57,60),(48,55,58),(48,55,58),(53,57,60),(53,57,60),(46,53,58),(48,55,58),(53,57,60)]
mn=lambda m:{69:68,62:61,57:56}.get(m,m)
FIN2=[(60,.75),(60,.25)]+MEL[14:]
def basson(m,d): return cuivre(m-12,d*.6)*1.2
def pizz(m,d): return guitare(m,1,.35)
def valse(b,T,bt,mel,vx,gm,ac,gh,harm='valse',faux=1e9,sans_levee=False):
    p=-1.0
    for i,(m,l) in enumerate(mel):
        t0=T+p*bt
        if not(sans_levee and p<0): 
            for v,g_ in vx: pose(b,t0,v(m+((-1)**i*.55 if t0>faux else 0),l*bt),gm*g_)
        p+=l
    for k,a in enumerate(ac):
        t0=T+k*3*bt; dz=.4 if t0>faux else 0
        pose(b,t0,guitare(a[0]-(12 if a[0]>48 else 0),1,1.3),gh*1.2)
        if harm=='arp':
            for h,z in enumerate((a[1],a[2],a[1]+12,a[2],a[1])): pose(b,t0+(h+1)*bt/2,guitare(z,1),gh*.5)
        else: [pose(b,t0+h*bt,guitare(z+dz,1,.5),gh*.6) for h in(1,2) for z in a]
        if harm=='plein': [pose(b,t0,nappe(z,3*bt),gh*.5) for z in a]
# 1) fete, film, resto
b1=(ST[3]-.05)/24; valse(m_,.0,b1,MEL,[(boite,1.0),(flute,.35)],.62,AC,.30,'plein',sans_levee=True)
# 2) question : accord suspendu
for q,z in enumerate((60,64,67,70)): pose(m_,ST[3]+.05+q*.13,boite(z,1),.5)
[pose(m_,ST[3],nappe(z,1.9),.16) for z in(48,55,58,64)]
# 3) 1893 : un air entier puis la moitie, a l'ecole et au piano
b3=(ST[7]-ST[4])/36; valse(m_,ST[4],b3,MEL,[(guitare,1.0),(boite,.45)],.72,AC,.24,'arp'); valse(m_,ST[4]+24*b3,b3,MEL[:12],[(accord,.8),(flute,.5)],.70,AC[:4],.28,'plein')
# 4) la grosse societe : le meme air en mineur
b4=(ST[9]-ST[7])/24; valse(m_,ST[7],b4,[(mn(m),l) for m,l in MEL],[(basson,1.0),(pizz,.5)],.62,[tuple(mn(z) for z in a) for a in AC],.30)
# 5) enquete : arpege mysterieux
b5=(ST[11]-ST[9])/64
for k in range(64):
    ch=[(50,57,62,65),(48,55,60,64),(46,53,58,62),(45,52,57,61)][k//8%4]; pose(m_,ST[9]+k*b5,pizz(ch[[0,1,2,3,2,1,2,3][k%8]],1),.42)
    if k%8==0: [pose(m_,ST[9]+k*b5,nappe(z,8*b5),.13) for z in ch[:3]]
    if k%16==12: pose(m_,ST[9]+k*b5,boite(ch[3],1),.45); pose(m_,ST[9]+(k+1)*b5,boite(ch[3]+1,1),.35)
# 6) verdict : roulement, coup, puis montee
tr_=T_(11,'tranche'); r_=np.arange(int((tr_-ST[11]-.05)*sr))/sr; roul=rng.standard_normal(len(r_)); b_,a_=ss.butter(2,[120/(sr/2),900/(sr/2)],'band'); roul=ss.lfilter(b_,a_,roul); roul/=np.abs(roul).max(); pose(m_,ST[11],roul*(.5+.5*np.sign(np.sin(2*np.pi*17*r_)))*np.linspace(.12,.6,len(r_)),.7)
t6=T_(12,'Et')-.1; d6=t6-tr_-.2; suite=[(46,53,58),(48,55,60),(50,57,62),(48,55,64)]
for k in range(8):
    a=suite[k//2]; t0=tr_+.2+k*d6/8; pose(m_,t0,guitare(a[0],1,.8),.36); [pose(m_,t0+d6/16,guitare(z,1,.5),.22) for z in a]; k%2==0 and [pose(m_,t0,nappe(z,d6/4),.15) for z in a]
# 7) fete finale ; tout devient faux sur « ou completement faux »
tf=T_(13,'ou'); b7=(tot-.95-t6)/11; valse(m_,t6,b7,FIN2,[(accord,1.0),(cuivre,.45),(flute,.5)],.72,AC[4:],.30,'plein',faux=tf)
m_=m_[:n]; ir=rng.standard_normal(int(.9*sr))*np.exp(-np.arange(int(.9*sr))/sr*6.5); ir*=.22/np.sqrt((ir**2).sum()); m_=m_+ss.fftconvolve(m_,ir)[:n]
# egalise les sections puis normalise
g_=np.ones(n)
for a,b in((0,ST[3]),(ST[3],ST[4]),(ST[4],ST[7]),(ST[7],ST[9]),(ST[9],ST[11]),(ST[11],t6),(t6,tot)):
    i,j=int(a*sr),int(b*sr); g_[i:j]=.13/np.sqrt((m_[i:j]**2).mean())
g_=ss.fftconvolve(np.pad(g_,(2205,2205),'edge'),np.ones(4411)/4411,'valid')[:n]; m_=np.tanh(m_*g_*1.1)
v=np.zeros(n+sr)
for i in range(N):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; pose(v,ST[i]+DEB[i],a)
v=v[:n]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.28*sr))/(.28*sr),'same'); duck=1-.55*np.clip(env*1.6,0,1); q=np.arange(n)/sr
niv=np.interp(q,[0,1.0,1.8,ST[11],t6,t6+.3,ST[13],tf,tot],[1.05,.95,.62,.62,.62,.80,.70,.85,.95])
fx=np.zeros(n+sr*2)
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
def caisse(T,g=.12):   # tiroir-caisse
    x=np.arange(int(.9*sr))/sr; pose(fx,T,bq(.09,900,7000,35),g*1.6)
    for k in(0,.085): pose(fx,T+.07+k,sum(np.sin(2*np.pi*f*x) for f in(2093,2637,4186))*np.exp(-x*7)/3,g)
def pop_(T,g=.13): x=np.arange(int(.09*sr))/sr; pose(fx,T,np.sin(2*np.pi*np.cumsum(np.linspace(420,980,len(x)))/sr)*np.exp(-x*32),g)
def souffle(T,g=.10): z=bq(.3,500,5000,0); pose(fx,T,z*np.sin(np.pi*np.linspace(0,1,len(z)))**2,g)
def coup(T,g=.5): pose(fx,T,bq(.35,60,420,13),g); pose(fx,T,bq(.05,800,5000,50),g*.6)
caisse(.02,.10); caisse(T_(0,'deux')-.1); caisse(T_(1,'plus')-.1); pose(fx,ST[1]+.25,bq(.05,900,6000,55),.35)
for k in range(9): pose(fx,T_(2,'inv')+k*.225,bq(.05,700,4500,60),.17)   # mains
for k in range(4): pop_(ST[3]+.1+k*.12)
x=np.arange(int(1.4*sr))/sr
for k in range(3): pose(fx,ST[4]+.05+k*.5,sum(a*np.sin(2*np.pi*f*x) for a,f in((1,784),(.6,1572),(.35,2350)))*np.exp(-x*3.5),.055)   # cloche d'ecole
pop_(T_(4,'Patty')-.1); pop_(T_(4,'Mildred')); souffle(T_(4,'et')-.25)
for k in(0,.15): souffle(T_(5,"d'ann")-.12+k,.14)
pop_(T_(5,'bonjour')-.05); [souffle(T_(6,'change')-.02+k*.11,.10) for k in range(3)]; souffle(T_(6,'et')-.25)
for k in range(12): pose(fx,ST[7]+.1+k*.115,bq(.04,1200,7000,70),.16)   # calendrier
coup(T_(7,'rach')+.45,.35); caisse(T_(7,'fait')); pose(fx,ST[8]+.15,bq(.05,900,6000,55),.35); souffle(T_(8,'On')-.2,.14); caisse(T_(8,'1500')-.08,.14)
coup(T_(9,'attaque'),.30); souffle(T_(9,'Et')-.25); souffle(T_(9,'une')-.1,.12); pop_(T_(9,'Bizarre'),.16)
coup(T_(10,'trouv')+.1,.25); souffle(T_(10,'La')-.2); pop_(T_(10,'aucune')); souffle(T_(10,'aucune')+.15,.14)
coup(tr_,.75); coup(tr_+.28,.5); coup(T_(11,'jamais')+.2,.45)
for k in range(6): pose(fx,ST[12]+.17+k*.12,bq(.12,80,700,24),.32)
caisse(T_(12,'14')-.05); pop_(T_(12,'enfin'),.16)
z=bq(1.6,900,5000,1.2); pose(fx,t6,z*(rng.random(len(z))>.4),.06)   # foule / applaudissements
pop_(T_(13,'juste'),.14)
for k in range(16): f=rng.uniform(2500,6500); x=np.arange(int(.35*sr))/sr; pose(fx,tf+.05+rng.uniform(0,.35)**1.3,np.sin(2*np.pi*f*x)*np.exp(-x*rng.uniform(12,30)),.035)   # verre
fx=fx[:n]; mu=m_*niv*duck*.80; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.7
y=v*.98+(mu+fx*.8)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(N): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8))
print('1re seconde musique',rm(mu[:sr]),'temps',[round(z,3) for z in(b1,b3,b4,b5,b7)],'crete',np.abs(y).max())
