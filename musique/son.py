"""Musique (vraie melodie traditionnelle d'Auld Lang Syne, domaine public), bruitages, mixage"""
import sys; sys.argv=['x','../voix','../tr','rien']
from chanson import *
import scipy.signal as ss
sr=44100; tot=sum(SD); n=int(tot*sr); rng=np.random.default_rng(3)
C4,D4,F,G_,A_,C5,D5=60,62,65,67,69,72,74
COUP=[(C4,1),(F,1.5),(F,.5),(F,1),(A_,1),(G_,1.5),(F,.5),(G_,1),(A_,1),(F,1.5),(F,.5),(A_,1),(C5,1),(D5,3),(D5,1),(C5,1.5),(A_,.5),(A_,1),(F,1),(G_,1.5),(F,.5),(G_,1),(A_,1),(F,1.5),(D4,.5),(D4,1),(C4,1),(F,3)]
REF=[(D5,1),(C5,1.5),(A_,.5),(A_,1),(F,1),(G_,1.5),(F,.5),(G_,1),(D5,1),(C5,1.5),(A_,.5),(A_,1),(C5,1),(D5,3),(D5,1),(C5,1.5),(A_,.5),(A_,1),(F,1),(G_,1.5),(F,.5),(G_,1),(A_,1),(F,1.5),(D4,.5),(D4,1),(C4,1),(F,3)]
AC=[(53,57,60),(48,55,58),(53,57,60),(46,53,58),(53,57,60),(48,55,58),(50,53,58),(53,57,60)]
f_=lambda m:440*2**((m-69)/12)
def pose(b,T,x,am=1):
    i=int(T*sr)
    if i<0: x=x[-i:]; i=0
    L=min(len(b)-i,len(x)); 
    if L>0: b[i:i+L]+=am*x[:L]
def boite(m,d):   # boite a musique / carillon
    q=np.arange(int(sr*1.6))/sr; f=f_(m+12); return np.minimum(1,q/.003)*np.exp(-q*2.6)*(np.sin(2*np.pi*f*q)+.35*np.exp(-q*5)*np.sin(2*np.pi*2.76*f*q)+.25*np.sin(2*np.pi*f/2*q))
def flute(m,d):
    q=np.arange(int(sr*(d+.12)))/sr; f=f_(m+12); vb=.004*np.sin(2*np.pi*5.2*q)*np.minimum(1,q/.35); ph=2*np.pi*f*(q+np.cumsum(vb)/sr); e=np.minimum(1,q/.05)*np.minimum(1,np.maximum(0,(d+.12-q)/.12))
    return .8*e*(np.sin(ph)+.22*np.sin(2*ph)+.08*np.sin(3*ph)+.012*rng.standard_normal(len(q)))
def accord(m,d):
    q=np.arange(int(sr*(d+.1)))/sr; e=np.minimum(1,q/.03)*np.minimum(1,np.maximum(0,(d+.1-q)/.1)); y=0
    for dt in(-.0025,.0025): 
        for h in range(1,8): y=y+np.sin(2*np.pi*f_(m)*(1+dt)*h*q)/h**1.25
    return .32*e*y
def cuivre(m,d):
    q=np.arange(int(sr*(d+.1)))/sr; e=np.minimum(1,q/.04)*np.minimum(1,np.maximum(0,(d+.1-q)/.1)); y=0; f=f_(m)
    for h in range(1,10): y=y+np.sin(2*np.pi*f*h*(q+.0004*np.sin(2*np.pi*5.5*q)*np.minimum(1,q/.3)))/h**.95*np.exp(-h*.12*(1.2-np.minimum(1,q/.12)*.5))
    return .30*e*y
def guitare(m,d,dc=1.0):
    q=np.arange(int(sr*1.8))/sr; f=f_(m); return np.minimum(1,q/.004)*np.exp(-q*2.4/dc)*(np.sin(2*np.pi*f*q)+.4*np.exp(-q*3)*np.sin(4*np.pi*f*q)+.15*np.exp(-q*6)*np.sin(6*np.pi*f*q))
def nappe(m,d):
    q=np.arange(int(sr*(d+.3)))/sr; e=np.minimum(1,q/.25)*np.minimum(1,np.maximum(0,(d+.3-q)/.3)); return e*sum(np.sin(2*np.pi*f_(m)*h*q*(1+dt))/h**1.8 for h in(1,2,3) for dt in(-.002,.002))*.4
def joue(b,T,bt,mel,vx,gm,harm,gh,saut=0,fin=1e9,ac=AC):
    """saut : temps de levee non joues"""
    p=-1.0
    for m,l in mel:
        t0=T+p*bt
        if p>=-saut and t0<fin: [pose(b,t0,v(m,l*bt),gm*g) for v,g in vx]
        p+=l
    for k,a in enumerate(ac):
        for h in range(4):
            t0=T+(k*4+h)*bt
            if t0>=fin: break
            if h==0: pose(b,t0,guitare(a[0]-12 if a[0]>48 else a[0],1,1.4),gh*1.1)
            if harm=='arp': pose(b,t0,guitare([a[0],a[1],a[2],a[1]][h],1),gh*.7); pose(b,t0+bt/2,guitare([a[1],a[2],a[1]+12,a[2]][h]+0,1),gh*.45)
            else:
                if h in(1,3) or harm=='plein': [pose(b,t0,guitare(z,1,.6),gh*.6) for z in a]
        if harm in('nappe','plein') and T+k*4*bt<fin: [pose(b,T+k*4*bt,nappe(z,4*bt),gh*.55) for z in a]
m_=np.zeros(n+sr*3)
# 1) magasin -> grande histoire : couplet puis refrain, jusqu'aux retrouvailles
bt=ST[8]/64
joue(m_,0,bt,COUP,[(boite,1.0)],.62,'arp',.26)
joue(m_,32*bt,bt,REF,[(flute,.62),(boite,.25)],.62,'nappe',.24,saut=1,fin=ST[8]+at(8,'retrouvailles')-.5)
# 2) retrouvailles : refrain a l'accordeon
T2=ST[8]+at(8,'retrouvailles')-.12; b2=(ST[11]+at(11,'un')-.12-T2)/32
joue(m_,T2,b2,REF,[(accord,1.0),(flute,.35)],.72,'plein',.26,saut=1)
# 3) New York : l'orchestre, puis fin douce
T3=ST[11]+at(11,'un')-.05; b3=(ST[13]-.25-T3)/16; PH=REF[14:]; assert PH[0]==(D5,1),PH
fo=ST[12]-.05
x=np.zeros(len(m_)); joue(x,T3,b3,PH,[(cuivre,1.0),(accord,.3)],.80,'plein',.28,saut=1,ac=AC[4:]); y=np.zeros(len(m_)); joue(y,T3,b3,PH,[(boite,1.0),(flute,.35)],.62,'arp',.27,saut=1,ac=AC[4:]); joue(y,ST[13]+.05,.5,[(0,1),(F,1.5),(D4,.5),(D4,1),(C4,1),(F,3)],[(boite,1.0),(flute,.35)],.70,'arp',.30,saut=0,ac=AC[6:])
q=np.arange(len(m_))/sr; g3=np.clip((fo+.35-q)/.7,0,1); m_+=x*g3+y*(1-g3)
m_=m_[:n]
# petite reverberation
ir=np.zeros(int(.9*sr)); k=rng.standard_normal(len(ir))*np.exp(-np.arange(len(ir))/sr*6.5); ir+=k/np.sqrt((k**2).sum())*.22; m_=m_+ss.fftconvolve(m_,ir)[:n]
m_/=np.abs(m_).max()
# voix
v=np.zeros(n+sr)
for i in range(N):
    w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; pose(v,ST[i]+DEB[i],a)
v=v[:n]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.28*sr))/(.28*sr),'same'); duck=1-.52*np.clip(env*1.6,0,1)
niv=np.interp(q[:n],[0,1.2,ST[1],ST[3],ST[8]-.4,T2,ST[9],ST[9]+1,T3-.3,T3+.2,ST[12]-.2,ST[12]+.6,tot-1.7,tot],[.62,.50,.42,.36,.36,.62,.50,.38,.40,.62,.60,.42,.62,.62])
fx=np.zeros(n+sr*2)
def bq(d,f0,f1,dc): 
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
for k in range(12): pose(fx,.05+k*.21,bq(.09,120,700,40),.20)                      # pas
pose(fx,ST[1]+.15,bq(1.15,300,2600,.5)*(1+.7*np.sign(np.sin(2*np.pi*19*np.arange(int(1.15*sr))/sr))),.09); pose(fx,ST[1]+1.28,bq(.3,60,500,14),.5)   # rideau
pose(fx,ST[2]+at(2,"d'au")-.05,bq(.25,200,3000,16),.32)
t0=ST[4]+at(4,'vite')
for k in range(22): pose(fx,t0+.15+k*.115,bq(.08,2500,7000,18),.05+.03*(k%3))       # plume
t0=ST[5]+at(5,'Deux')
for k in range(9): pose(fx,t0+k*.33,bq(.32,500,4500,11),.12)                         # eau
pose(fx,ST[6]+at(6,'grandissent')-.05,np.sin(2*np.pi*np.cumsum(np.linspace(300,1200,int(.35*sr)))/sr)*np.linspace(.6,0,int(.35*sr)),.18)
z=bq(2.6,150,1400,0); pose(fx,ST[6]+at(6,'Et',1),z*(.5+.5*np.sin(2*np.pi*.7*np.arange(len(z))/sr)),.10)   # mer
qq=np.arange(int(1.1*sr))/sr; pose(fx,ST[7]+.1,sum(np.sin(2*np.pi*f*qq) for f in(110,138.6,165))*np.minimum(1,qq/.1)*np.clip((1.1-qq)/.4,0,1),.045)  # corne
pose(fx,ST[8]+at(8,'adieu')+.1,bq(.25,200,3000,16),.32)
for k in range(26): pose(fx,ST[9]+at(9,"D'un")+rng.uniform(0,3),bq(.03,900,6000,90),rng.uniform(.05,.16))   # feu
q1=np.arange(int(2*sr))/sr; tm=ST[11]+at(11,'minuit')+.12
for k in range(2): pose(fx,tm+k*.62,sum(a*np.sin(2*np.pi*f*q1)*np.exp(-q1*d) for a,f,d in((1,523,2.2),(.6,1046,3),(.4,1318,4),(.5,262,1.8))),.10)  # minuit
for k,T in enumerate((tm+.45,tm+.95,ST[11]+at(11,'Et')+.1,ST[11]+at(11,'Et')+.75,ST[11]+at(11,'Et')+1.3)): pose(fx,T,bq(.7,60,1200,7),.26); pose(fx,T+.12,bq(.5,3000,9000,7),.04)   # feux d'artifice
q2=np.arange(int(.5*sr))/sr; tel=np.sin(2*np.pi*880*q2)*(np.sin(2*np.pi*22*q2)>0)*np.clip((.5-q2)/.05,0,1); T=ST[12]+at(12,'Appelle'); pose(fx,T-.12,tel,.05); pose(fx,ST[13]+2.0,tel,.03)
fx=fx[:n]
y=v*.95+m_*niv*duck*.88+fx*.8
fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.8; y=v*.95+(m_*niv*duck*.88+fx*.8)*fd
y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open('../tr/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
for i in range(N):
    a,b=int(ST[i]*sr),int(ST[i+1]*sr); rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9); print(i+1,'voix',round(rm(v[a:b]*.95),1),'musique',round(rm((m_*niv*duck*.88)[a:b]),1),'bruits',round(rm(fx[a:b]*.8),1))
print('battement',round(bt,3),round(b2,3),round(b3,3),'crete',np.abs(y).max())
