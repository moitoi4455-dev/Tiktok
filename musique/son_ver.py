"""Musique originale (124 a la minute, comme les chansons « collantes » de l'etude), bruitages, mixage. Usage : python3 son_ver.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from ver import *
from instruments import *
tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T_=lambda i,mot,k=0: ST[i]+at(i,mot,k)
bt=60/124; e8=bt/2
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
def kick(): x=np.arange(int(.22*sr))/sr; return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-x*38))/sr)*np.exp(-x*15)
def clap(): return bq(.16,900,5000,24)
def cha(): return bq(.05,6000,14000,70)
def synth(m,d):
    q=np.arange(int(sr*(d+.06)))/sr; f=f_(m); y=sum(np.sin(2*np.pi*f*h*q)/h for h in(1,3,5,7)); return .8*np.minimum(1,q/.005)*np.exp(-q*4)*np.minimum(1,np.maximum(0,(d+.06-q)/.06))*y
def basse(m,d): q=np.arange(int(sr*d))/sr; f=f_(m); return np.minimum(1,q/.006)*np.minimum(1,(d-q)/.03)*(np.sin(2*np.pi*f*q)+.35*np.sin(4*np.pi*f*q)+.12*np.sin(6*np.pi*f*q))
# refrain compose pour la video : monte, redescend, avec un grand saut surprise
MOT=[67,0,69,72,0,74,72,0, 69,0,81,0,79,76,74,0, 65,0,69,72,0,74,72,0, 71,0,79,0,76,74,71,0]
AC=[(48,60,64,67),(45,57,60,64),(41,57,60,65),(43,59,62,67)]
K_,C_,H_=kick(),clap(),cha()
def groove(a,b,g=1,mel=1,bat=1,dec=0,inst=synth,oc=0,bas=1,harm=1):
    k=0
    while a+k*e8<b-.02:
        T=a+k*e8; j=(k+dec)%32; ac=AC[j//8]
        if bat:
            if j%4==0: pose(m_,T,K_,.9*g*bat)
            if j%4==2: pose(m_,T,C_,.40*g*bat)
            pose(m_,T,H_,(.10 if j%2==0 else .20)*g*bat)
        if bas and j%2==(0 if not bat else 1) or bas and j%8==0: pose(m_,T,basse(ac[0]-(12 if ac[0]>45 else 0),e8*.9),.42*g*bas)
        if harm and j%4==2: [pose(m_,T,guitare(z,1,.35),.16*g*harm) for z in ac[1:]]
        if mel and MOT[j]: pose(m_,T,inst(MOT[j]+oc,min(e8*1.6,b-T)),.34*g*mel)
        k+=1
muet=ST[5]+at(5,'son')+.10; des=T_(5,'Des')-.05
groove(0,ST[1]); groove(ST[1],ST[3],mel=.8); groove(ST[3],ST[4],mel=0,bat=.5); groove(ST[4],muet,mel=.9,dec=0)
trou=T_(5,'en')+.35; groove(des,trou,g=.9,mel=1,bat=.7)           # la chanson du test : elle se coupe
groove(T_(6,'continué'),ST[7],bat=0,bas=0,harm=0,mel=1.5,inst=boite,oc=0)  # le cerveau continue seul
def pizz(m,d): return guitare(m,1,.35)
def enquete(a,b,g=.4,chs=((45,57,60,64),(43,55,59,62),(41,53,57,60),(40,52,56,59))):
    for j in range(int((b-a)/e8)):
        ch=chs[j//8%4]; pose(m_,a+j*e8,pizz(ch[[0,1,2,3,2,1,2,3][j%8]]+12,1),g)
        if j%4==0: pose(m_,a+j*e8,K_,g*.7)
        if j%8==0: [pose(m_,a+j*e8,nappe(z,8*e8),.10) for z in ch[:3]]
tr8=T_(7,'Raté')-.05; tv=T_(7,'et')-.02; enquete(ST[7],tr8)
[pose(m_,tr8+q*.16,cuivre(z,.16 if q<3 else .7),.6) for q,z in enumerate((58,57,56,55))]
groove(tv,ST[8],mel=1.3); groove(ST[8],T_(8,'mais')-.05,bat=.35,mel=.7,inst=flute)
[pose(m_,T_(8,'mais')+q*.2,cuivre(z,.2),.45) for q,z in enumerate((57,56,55))]
p0,p1=pause(9); rv=ST[9]+p1-.05; enquete(ST[9],ST[9]+p0,.42)
for q in range(8): pose(m_,ST[9]+p0+q*.055,bq(.05,300,3000,40),.12+.05*q)
groove(rv,ST[10],mel=1.1); enquete(ST[10],T_(11,'sur')-.05,.36); groove(T_(11,'sur')-.05,ST[12],mel=0,bat=.8)
groove(ST[12],ST[13],g=1.05,mel=1); occ=T_(13,'perdu')-.1; groove(ST[13],occ,g=.9,mel=.9)
fin=T_(14,'la')-.05; [pose(m_,ST[14],nappe(z,fin-ST[14]),.16) for z in(48,60,64,67)]; groove(fin,tot,mel=1.2)
m_=m_[:n]
# bouche pleine : musique etouffee
b_,a_=ss.butter(2,500/(sr/2)); i,j=int(ST[13]*sr),int(occ*sr); m_[i:j]=ss.lfilter(b_,a_,m_[i:j])*1.7
ir=rng.standard_normal(int(.5*sr))*np.exp(-np.arange(int(.5*sr))/sr*9); ir*=.16/np.sqrt((ir**2).sum()); m_=m_+ss.fftconvolve(m_,ir)[:n]
Z=[(muet,des),(trou,T_(6,'continué')),(occ,ST[14])]            # vrais silences
for a,b in Z:
    i,j=int(a*sr),int(b*sr); m_[i:j]*=np.exp(-np.arange(j-i)/sr*60)
L=sorted({0,ST[3],ST[4],muet,des,trou,T_(6,'continué'),ST[7],tr8,tv,ST[8],ST[9],rv,ST[10],T_(11,'sur')-.05,ST[12],ST[13],occ,ST[14],fin,tot}); g_=np.ones(n)
for a,b in zip(L,L[1:]):
    i,j=int(a*sr),int(b*sr); mu=any(abs(a-z[0])<1e-6 for z in Z); q=np.sqrt((m_[i:j]**2).mean()) if not mu else 1; g_[i:j]=.13/max(q,1e-3) if not mu else (g_[i-1] if i else 1)
g_=ss.fftconvolve(np.pad(g_,(441,441),'edge'),np.ones(883)/883,'valid')[:n]; m_=np.tanh(m_*g_*1.1)
v=np.zeros(n+sr)
for i in range(N): w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; pose(v,ST[i]+DEB[i],a)
v=v[:n]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.28*sr))/(.28*sr),'same'); duck=1-.55*np.clip(env*1.6,0,1); q=np.arange(n)/sr
niv=np.interp(q,[0,1.0,1.8,ST[14],tot-1.5,tot-1.1,tot],[1.5,1.2,.66,.66,.7,1.0,1.0])
fx=np.zeros(n+sr*2)
def pop_(T,g=.13): x=np.arange(int(.09*sr))/sr; pose(fx,T,np.sin(2*np.pi*np.cumsum(np.linspace(420,980,len(x)))/sr)*np.exp(-x*32),g)
def souffle(T,g=.10): z=bq(.3,500,5000,0); pose(fx,T,z*np.sin(np.pi*np.linspace(0,1,len(z)))**2,g)
def coup(T,g=.5): pose(fx,T,bq(.35,60,420,13),g); pose(fx,T,bq(.05,800,5000,50),g*.6)
def ting(T,f=1500,g=.1): x=np.arange(int(.9*sr))/sr; pose(fx,T,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.7*f*x))*np.exp(-x*6),g)
def la(m,d):    # petite voix du ver, « la la »
    q=np.arange(int(sr*(d+.05)))/sr; f=f_(m); ph=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*6*q)))/sr; y=0
    for h in range(1,12):
        if f*h>6500: break
        a=sum(w*np.exp(-((f*h-c0)/b0)**2) for c0,b0,w in((950,260,1),(1600,300,.6),(3300,500,.25)))+.04/h; y=y+a*np.sin(h*ph)
    return y*np.minimum(1,q/.02)*np.minimum(1,np.maximum(0,(d+.05-q)/.05))
def chanson(a,b,g=.10,o=0):
    k=0
    while a+k*e8<b-.1:
        if MOT[k%32]: pose(fx,a+k*e8,la(MOT[k%32]+o,min(e8*1.3,b-a-k*e8)),g)
        k+=1
chanson(T_(0,'il')-.02,ST[1]+.3,.13); chanson(T_(2,'en',1),ST[3],.07); chanson(T_(6,'toute'),ST[7],.08); chanson(tv,ST[8],.08); chanson(rv,ST[10],.07); chanson(fin+.02,tot-.1,.10)
pop_(.02,.2); souffle(T_(0,'il')-.2,.13); ting(T_(1,'des',1)-.05,1700); [pop_(ST[2]+.15+i*.09,.10) for i in range(10)]
[pose(fx,T_(2,'15')+k*.17,bq(.03,2500,8000,90),.14) for k in range(9)]; souffle(T_(3,'chanson')-.35,.09); coup(T_(3,'chanson'),.25)
[pose(fx,ST[4]+.3+k*.09,bq(.03,2000,8000,90),.10) for k in range(18)]; coup(T_(4,'Les')-.05,.35)
for w_,f in(('rapides',1400),('faciles',1600),('avec',1300)): ting(T_(4,w_)-.05,f,.08); souffle(T_(4,w_)-.2,.08)
ting(T_(4,'surprise'),2200,.14); pop_(T_(4,'surprise'),.2)
coup(muet-.05,.55); x=np.arange(int(.35*sr))/sr; pose(fx,muet,np.sin(2*np.pi*np.cumsum(700*np.exp(-x*6))/sr)*np.exp(-x*5),.16)
x=np.arange(int(.12*sr))/sr; [pose(fx,T_(5,'Des')+.2+k*.6,np.sin(2*np.pi*1100*x)*np.exp(-x*20),.05) for k in range(3)]; coup(trou-.02,.25); ting(T_(6,'la'),1500,.08)
coup(tr8,.35); pop_(tv,.2); coup(T_(8,'mais')+.0,.6); souffle(T_(9,'bien')-.2); coup(rv,.45); ting(rv+.05,1400,.12); souffle(T_(10,'ton')-.2)
x=np.arange(int(1.6*sr))/sr; pose(fx,T_(10,'ton'),np.sin(2*np.pi*np.cumsum(380+240*x)/sr)*(np.sin(2*np.pi*12*x)>0)*.5,.05)
coup(ST[11]+.1,.3); souffle(T_(11,'arme')-.3,.13); [pose(fx,T_(11,'arme')+k*.07,bq(.04,900,6000,60),.09) for k in range(12)]; [pop_(T_(11,'sur')+k*.055,.07) for k in range(18)]
coup(ST[12]+.08,.35); ting(ST[12]+.1,1900,.16)
def macher(a,b):
    k=0
    while a+k*.17<b: pose(fx,a+k*.17,bq(.09,300,1800,30)*np.sin(np.linspace(0,np.pi,int(.09*sr))),.22); k+=1
macher(T_(12,'Ils'),T_(12,'et')); macher(ST[13],T_(13,'le')); x=np.arange(int(.5*sr))/sr; pose(fx,T_(12,'un',1),np.sin(2*np.pi*np.cumsum(900-900*x)/sr)*np.exp(-x*3),.08)
pop_(occ,.3); x=np.arange(int(.9*sr))/sr; pose(fx,occ+.1,np.sin(2*np.pi*np.cumsum(620*np.exp(-x*1.4)+14*np.sin(2*np.pi*7*x))/sr)*np.linspace(1,0,len(x)),.09)
pop_(T_(14,'la'),.2); pose(fx,tot-1.2,bq(.12,300,5000,30),.45); pop_(tot-1.19,.25)
fx=fx[:n]; mu=m_*niv*duck*.78; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.7
y=v*.98+(mu+fx*.8)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(N): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8))
print('silences',[rm(mu[int((a+.1)*sr):int(b*sr)]) for a,b in Z],'1re s',rm(mu[:sr]),'crete',np.abs(y).max(),'nan',np.isnan(y).any())
