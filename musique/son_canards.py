"""Musique originale (petite polka composee pour la video, PAS la melodie de la chanson, protegee) + bruitages.
Usage : python3 son_canards.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from canards import *
from instruments import *
tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T=lambda i,mot,k=0: ST[i]+at(i,mot,k); BAR=2*BT; E8=BT/2
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
R=None
# deux phrases originales en croches (fa majeur), _ = tenue
P1=[65,69,72,69, 74,R,72,R, 70,67,64,67, 72,R,R,R, 74,77,76,74, 72,R,69,R, 67,70,69,67, 65,R,R,R]
P2=[74,72,70,74, 72,69,65,69, 71,74,79,77, 76,R,R,R, 74,77,76,74, 72,R,69,R, 67,70,69,67, 65,R,72,R]
F_,C7,BB,G7=(41,57,60,65),(36,55,58,64),(46,58,62,65),(43,55,59,65)
H1=[F_,F_,C7,C7,BB,F_,C7,F_]; H2=[BB,F_,G7,C7,BB,F_,C7,F_]
SEQ=P1+P2; HAR=H1+H2
def duree(k):
    d=1
    while (k+d)%64 and SEQ[(k+d)%64] is R and d<4: d+=1
    return d*E8
def synth(m,d):
    q=np.arange(int(sr*(d+.05)))/sr; f=f_(m); return .20*(np.sign(np.sin(2*np.pi*f*q))+.6*np.sign(np.sin(2*np.pi*f*1.006*q)))*np.minimum(1,q/.005)*np.minimum(1,np.maximum(0,(d+.05-q)/.05))
def faux(m,d): return synth(m+[0,.7,-.6,.4][int(m)%4],d)
def tuba(m,d): a=guitare(m,1,.4)*.6; b=cuivre(m,d*.7)*1.2; a[:len(b)]+=b[:len(a)]; return a
def banjo(m,d): return guitare(m+12,1,.28)+.3*guitare(m+24,1,.15)
def pizz(m,d): return guitare(m,1,.35)
def caisse(g=1): return bq(.10,1500,8000,38)*g
def gros(): x=np.arange(int(.35*sr))/sr; return np.sin(2*np.pi*np.cumsum(50+70*np.exp(-x*40))/sr)*np.exp(-x*11)
def joue(a,b,vx,gm=.5,gh=.3,per=1,depart=0,contre='pizz',tr=0):
    """grille globale : croche k au temps k*E8 ; depart = decalage dans la phrase (croches)"""
    k0=math.ceil((a-.01)/E8); b0=k0-k0%4
    for k in range(k0,int(b/E8)+1):
        t0=k*E8; j=(k-b0+depart)%64; 
        if t0>b-.05: break
        z=SEQ[j]
        if z is not R:
            d=min(duree(j),b-t0); [pose(m_,t0,v(z+tr,d*.92),gm*g) for v,g in vx]
        ac=HAR[j//4]
        if gh and k%4==0: pose(m_,t0,(tuba if contre!='pizz' else pizz)(ac[0]+tr+(12 if contre=='pizz' else 0),BT),gh*1.3)
        if gh and k%4==2: 
            pose(m_,t0,(tuba if contre!='pizz' else pizz)(ac[2]+tr-(24 if contre!='pizz' else 12),BT),gh)
        if gh and k%2==1: [pose(m_,t0,(accord if contre=='plein' else pizz)(q+tr,.10),gh*.55) for q in ac[1:]]
        if per:
            if k%4==0: pose(m_,t0,gros(),.35*per)
            if k%2==1: pose(m_,t0,caisse(),.13*per)
# 1) accroche
ti=T(0,'un')-.1; joue(0,ST[1]-.05,[(accord,1),(cel:=lambda m,d:boite(m,d),.35)],.55,.4,1,0,'plein')
# 2) gestes : trois touches puis suspense
g2=[ST[1],T(1,'les')-.08,T(1,'la')-.08]; tc=T(1,'cherche')-.12
for i,a in enumerate(g2): [pose(m_,a+.02,v(z,.4),g) for z in((53,65,69,72),(55,67,71,74),(57,69,73,76))[i] for v,g in((accord,.4),(pizz,.5))]; pose(m_,a,gros(),.4)
x_=0
while tc+x_*E8<ST[2]-.1: pose(m_,tc+x_*E8,pizz((50,57,53,56)[x_%4],1),.5); x_+=1
[pose(m_,tc,nappe(z,ST[2]-tc),.25) for z in(50,56,62)]
# 3) Suisse
tw=T(2,'werner')-.12; joue(ST[2],tw,[(flute,.8),(cel,.4)],.45,.25,0); joue(tw,ST[3],[(accord,1.2)],.55,.35,.5,0,'plein')
# 4) accordeon seul, puis arret
tt=T(3,'et')-.05; joue(ST[3],tt,[(accord,1.2)],.55,.18,0,16); [pose(m_,tt+i*.12,pizz(z,1),.5) for i,z in enumerate((64,61,58))]; pose(m_,T(3,'titre')-.03,cuivre(46,.35),.5)
# 5) canards qui marchent
te=T(4,'et')-.1; joue(ST[4],te,[(lambda m,d:cuivre(m-12,d*.5),1),(pizz,.6)],.5,.32,.2,4); joue(te,ST[5]-.03,[(accord,1),(flute,.4)],.55,.38,1,32,'plein')
# 6) question
[pose(m_,ST[5],nappe(z,T(5,'dans')-.1-ST[5]),.35) for z in(38,50,57,60,65)]; [pose(m_,ST[5]+.05+i*E8,boite((62,65,69,72,74,77)[i%6]-12,1),.5) for i in range(int((T(5,'dans')-.15-ST[5])/E8))]; joue(T(5,'dans')-.1,ST[6],[(accord,1),(cel,.5)],.55,.36,1,16,'plein')
# 7) producteur puis studio
tl=T(6,"l'entend")-.12; t7=T(6,'et')-.08; ts=T(6,'au')-.1
joue(ST[6],tl,[(flute,.8)],.45,.28,0,0); joue(tl,t7,[(accord,1.2)],.6,.25,0,0); joue(t7,ST[7],[(synth,1.1)],.5,.3,1,8)
# 8) le disque ; catastrophe
t8=T(7,'cata')-.12; joue(ST[7],t8,[(synth,.9)],.4,.15,.4,0); joue(t8,T(7,'il')-.05,[(faux,1.1)],.5,.1,0,4); [pose(m_,T(7,'nul')-.02+i*.0,cuivre(z,.6),.5) for i,z in enumerate((41,47,53))]
# 9) trop tard, folie
[pose(m_,ST[8]+.02,v(z,.7),.45) for z in(41,53,57,60,65) for v in(accord,cuivre)]; pose(m_,ST[8],gros(),.6); to=T(8,'on')-.1; t9=T(8,'et')-.1; tm=T(8,'trois')-.1
joue(to,t9,[(banjo,.6),(flute,.6)],.45,.3,.6,0); joue(t9,ST[9]-.05,[(accord,1),(cuivre,.4),(cel,.4)],.6,.42,1.2,32,'plein')
# 10) podium
tp=T(9,'petit')-.1; [pose(m_,ST[9]+i*.09,caisse(),.10+.004*i) for i in range(int((tp-ST[9])/.09))]; [pose(m_,ST[9],nappe(z,tp-ST[9]),.3) for z in(48,55,58,64)]
[pose(m_,tp+i*E8/2,boite(z,1),.5) for i,z in enumerate((65,69,72,77,81,77,72,69,65,72,77,84)) if tp+i*E8/2<ST[10]-.1]; [pose(m_,tp,cuivre(z,.9),.35) for z in(53,57,60,65)]
# 11) Amerique
t11=T(10,'introu')-.1; t12=T(10,'on')-.1; t13=T(10,'un',2)-.1
joue(ST[10],t11,[(banjo,1)],.55,.32,.7,0); [pose(m_,t11+i*.2,cuivre(z,.18 if i<2 else .5),.5) for i,z in enumerate((58,57,55))]; [pose(m_,t12+i*.06,caisse(),.07+.012*i) for i in range(int((t13-t12)/.06))]
joue(t13,ST[11],[(banjo,1),(accord,.7)],.55,.35,1,0,'plein'); joue(ST[11],ST[12]-.03,[(banjo,1),(accord,.6),(cel,.3)],.55,.38,1,32,'plein')
# 13) revelation
tq=T(12,'quand')-.12; tu=T(12,'tu',1)-.12
[pose(m_,ST[12],nappe(z,tq-ST[12]),.3) for z in(38,50,56,62)]; [pose(m_,ST[12]+i*E8,pizz((50,56)[i%2],1),.4) for i in range(int((tq-ST[12])/E8))]
for i in range(int((tu-tq)/.31)): pose(m_,tq+i*.31,cel(65+[0,4,7,10,12,16][i%6],1),.5)
joue(tu,ST[13],[(accord,1),(cuivre,.45),(cel,.4)],.6,.42,1.2,32,'plein')
# 14) fin
to=T(13,'ou')-.1; fin=tot-1.0; joue(ST[13],to,[(accord,1),(flute,.4)],.55,.38,1,0,'plein'); joue(to,fin-.05,[(pizz,1)],.5,.3,.3,16)
[pose(m_,fin,v(z,.8),g_) for z in(41,53,57,60,65,77) for v,g_ in((accord,.4),(cuivre,.2),(cel,.25))]; pose(m_,fin,gros(),.6)
m_=m_[:n]; ir=rng.standard_normal(int(.5*sr))*np.exp(-np.arange(int(.5*sr))/sr*10); ir*=.18/np.sqrt((ir**2).sum()); m_=m_+ss.fftconvolve(m_,ir)[:n]
L=sorted({0,*ST,tc,tw,tt,te,T(5,'dans')-.1,tl,t7,t8,T(7,'il')-.05,T(8,'on')-.1,t9,tp,t11,t12,t13,tq,tu,to,fin,tot}); g_=np.ones(n)
for a,b in zip(L,L[1:]):
    i,j=int(a*sr),min(n,int(b*sr))
    if j>i: g_[i:j]=.13/max(np.sqrt((m_[i:j]**2).mean()),.02)
g_=ss.fftconvolve(np.pad(g_,(441,441),'edge'),np.ones(883)/883,'valid')[:n]; m_=np.tanh(m_*g_*1.1)
v=np.zeros(n+sr)
for i in range(N): w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; pose(v,ST[i]+DEB[i],a)
v=v[:n]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.28*sr))/(.28*sr),'same'); duck=1-.58*np.clip(env*1.6,0,1); q=np.arange(n)/sr
niv=np.interp(q,[0,1.0,1.8,tot-1.8,tot-1.3,tot],[1.5,1.2,.66,.70,1.0,1.0])
fx=np.zeros(n+sr*2)
def coin(T0,g=.22,f=330):   # « coin » de canard synthetique
    x=np.arange(int(.17*sr))/sr; ph=np.cumsum(f*(1.15-1.8*x))/sr; z=2*(ph%1)-1; b_,a_=ss.butter(2,[900/(sr/2),2600/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); pose(fx,T0,z*np.minimum(1,x/.008)*np.exp(-x*9)*np.minimum(1,(.17-x)/.03),g)
def pop_(T,g=.13): x=np.arange(int(.09*sr))/sr; pose(fx,T,np.sin(2*np.pi*np.cumsum(np.linspace(420,980,len(x)))/sr)*np.exp(-x*32),g)
def souffle(T,g=.10,d=.3): z=bq(d,500,5000,0); pose(fx,T,z*np.sin(np.pi*np.linspace(0,1,len(z)))**2,g)
def coup(T,g=.5): pose(fx,T,bq(.35,60,420,13),g); pose(fx,T,bq(.05,800,5000,50),g*.6)
def ting(T,f=1500,g=.1): x=np.arange(int(.9*sr))/sr; pose(fx,T,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.7*f*x))*np.exp(-x*6),g)
def glisse(T0,d,g=.2): z=bq(d,1500,7000,0); pose(fx,T0,z*np.sin(np.pi*np.linspace(0,1,len(z)))**.5,g)
coin(.0,.3); coin(.17,.25,370); [pop_(ti+k*.17,.12) for k in range(6)]; coup(T(0,"n'imite")-.1,.35); coin(T(0,'canard',1)+.45,.3)
[coin(ST[1]+k*.2,.2,340+20*k) for k in range(3)]; [souffle(g2[1]+k*.18,.16,.18) for k in range(3)]; [pop_(g2[2]+k*.2,.12) for k in range(4)]; ting(T(1,'la',1)-.08,1300,.12)
glisse(ST[2],2.6,.13); ting(tw,1600,.08); pop_(tt+.0,.15); coup(T(3,'titre')-.03,.3); pop_(T(3,'sans')-.1,.2)
[coin(ST[4]+.3+k*.46,.13,300+40*(k%3)) for k in range(4)]; pop_(T(4,'pense')-.05,.2); souffle(te-.2,.15); souffle(T(5,'dans')-.3,.15); coup(T(5,'dans')-.1,.25)
glisse(ST[6]+.1,.8,.12); ting(tl,1900,.12); coup(t7,.35); x=np.arange(int(.6*sr))/sr; pose(fx,ts,np.sin(2*np.pi*np.cumsum(300+900*x/.6)/sr)*np.sin(np.pi*x/.6),.10)
z=bq(.9,2000,8000,2); pose(fx,ST[7],z*(rng.random(len(z))>.8),.10); coup(t8,.5); coup(T(7,'nul')-.05,.55); x=np.arange(int(.7*sr))/sr; pose(fx,t8,np.sin(2*np.pi*np.cumsum(700*np.exp(-x*2))/sr)*np.exp(-x*3),.12)
coup(ST[8],.45); coin(ST[8]+.62,.3); pop_(T(8,'on')-.1,.2); [pose(fx,T(8,'on')+.1+k*.13,bq(.08,2500,6000,30),.08) for k in range(7)]; souffle(t9-.15,.2); [pop_(tm+k*.075,.07) for k in range(20)]; ting(tm+1.5,1800,.14); [coin(tm+1.75+k*.2,.16,340+k*30) for k in range(3)]
coup(tp,.35); [ting(tp+.1+k*.14,2200+(k%2)*250,.05) for k in range(7)]; pop_(T(10,'une')-.1,.15); pop_(T(10,'cherche')-.1,.15); coup(t11,.4); coup(t11+.12,.4)
coup(t13,.5); 
def cot(T0,g=.2): coin(T0,g,520); coin(T0+.13,g,540); coin(T0+.27,g*1.3,760)
cot(t13+.65,.17); cot(ST[11]+.05,.12); cot(ST[12]-.45,.14)
ting(ST[12]+.05,1300,.1); [pop_(tq+k*.62,.18) for k in range(3)]; souffle(tu-.25,.25,.4); glisse(tu,ST[13]-tu,.17); coup(tu,.5); ting(tu+.05,1700,.12)
for a in(.4,1.0,1.7): pose(fx,ST[13]+a,bq(.5,80,900,8),.22); pose(fx,ST[13]+a+.12,bq(.6,3000,9000,6),.08)
souffle(to-.1,.2,.4); pop_(tot-1.5,.25); coin(fin+.35,.3); coin(fin+.55,.25,370)
fx=fx[:n]; mu=m_*niv*duck*.8; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.6
y=v*.98+(mu+fx*.8)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(N): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8))
print('1re s',rm(mu[:sr]),'crete',np.abs(y).max(),'nan',np.isnan(y).any())
