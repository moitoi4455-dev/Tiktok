"""Musique originale (petite marche de fete composee pour la video, PAS la melodie de la chanson, protegee) + bruitages.
Le meme theme passe en majeur (la fete) et en mineur, lent (le lendemain). Usage : python3 son_nouvelan.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from nouvelan import *
from instruments import *
NS=len(B); tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T=lambda i,mot,k=0: ST[i]+at(i,mot,k)-.1; E8=BT/2
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
_=None
# degres de la gamme (0 = tonique), croches ; theme original a sauts et syncopes
TH=[0,2,4,_,7,_,5,4, 5,_,3,_,1,_,_,_, 4,_,6,4,8,_,7,6, 4,_,_,_,2,3,4,_, 5,7,9,_,7,_,5,3, 4,_,2,_,0,_,_,_, 1,3,5,_,4,3,1,_, 0,_,0,_,0,_,_,_]
AC=[0,3,4,0,3,0,4,0]
MAJ=(0,2,4,5,7,9,11); MIN=(0,2,3,5,7,8,10)
def deg(d,g,base): return base+12*(d//7)+g[d%7]
def dur(j):
    k=1
    while k<4 and (j+k)%8 and TH[(j+k)%64] is _: k+=1
    return k
def piano(m,d): q=np.arange(int(sr*1.6))/sr; f=f_(m); return np.minimum(1,q/.003)*np.exp(-q*(2.2+m*.01))*sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*h*1.4)/h**1.3 for h in range(1,7))*.8
def gros(): x=np.arange(int(.35*sr))/sr; return np.sin(2*np.pi*np.cumsum(48+75*np.exp(-x*40))/sr)*np.exp(-x*11)
def charl(g=1): return bq(.05,6000,14000,70)*g
def clap(): return bq(.13,900,5000,30)
def cl(m,d): return boite(m,d)
def joue(a,b,vx,g=MAJ,base=67,gm=.5,gh=.3,per=1,dep=0,v=1.0,basse=True):
    """v = vitesse (0.5 = deux fois plus lent)"""
    e=E8/v; k0=math.ceil((a-.01)/E8)*E8 if v==1 else a; k=0
    while k0+k*e<b-.06:
        t0=k0+k*e; j=(k+dep)%64; z=TH[j]
        if z is not _: [pose(m_,t0,f(deg(z,g,base)+o,min(dur(j)*e*.95,b-t0)),gm*w) for f,w,o in vx]
        r=AC[j//8]; ch=[deg(r+q,g,base-12) for q in(0,2,4)]
        if gh:
            if v<1:
                if j%2==0: pose(m_,t0,piano([ch[0]-12,ch[1],ch[2],ch[1]][(j//2)%4],1),gh)
            else:
                if j%4==0 and basse: pose(m_,t0,guitare(ch[0]-12 if j%8==0 else ch[2]-12,1,.6),gh*1.5)
                if j%4==2: [pose(m_,t0,piano(q,1),gh*.6) for q in ch]
        if per:
            if j%4==0: pose(m_,t0,gros(),.38*per)
            if j%4==2: pose(m_,t0,clap(),.16*per)
            pose(m_,t0,charl(),.05*per)
        k+=1
FEST=[(piano,.9,0),(cl,.35,0)]; GR=[(piano,.9,0),(accord,.35,0),(cl,.3,0)]
LOIN=dict(g=MIN,v=.5,per=0,gm=.55,gh=.35)
def nap(a,b,ms,g=.3): [pose(m_,a,nappe(z,max(.3,b-a)),g) for z in ms]
def fin_(a,ms,g=.45): [pose(m_,a,f(z,.9),g*w) for z in ms for f,w in((piano,1),(accord,.5))]
C=[0]
q0=T(0,'quand'); joue(0,q0,GR,gm=.6,gh=.4); C+=[q0]; joue(q0,ST[1],[(piano,1,0)],**LOIN)
tb=T(1,'une'); tj=T(1,'je'); joue(ST[1],tj,[(guitare,1,0)],gm=.55,gh=.25,per=.3,dep=16); joue(tj,ST[2],[(guitare,1,-12)],g=MIN,gm=.6,gh=.2,per=.2,dep=32); C+=[ST[1],tj]
tt=T(2,'tout'); joue(ST[2],tt,GR,gm=.55,gh=.38); joue(tt,ST[3],GR+[(cuivre,.35,-12)],gm=.55,gh=.38,per=1.2,dep=32); C+=[ST[2],tt]
joue(ST[3],ST[4],[(piano,1,0),(flute,.3,-12)],**LOIN); C+=[ST[3]]
tp=T(4,'pour',1); nap(ST[4],tp,(43,55,58,62)); [pose(m_,ST[4]+i*E8*2,cl((67,70,74,70)[i%4],1),.5) for i in range(int((tp-ST[4])/E8/2)+1)]; joue(tp,ST[5],[(guitare,1,0)],gm=.55,gh=.3,per=.4,dep=16); C+=[ST[4],tp]
tl=T(5,'les'); tc=T(5,'une',1); joue(ST[5],tl,[(flute,.9,0)],gm=.45,gh=.3,per=.6); joue(tl,tc,[(piano,.9,0),(guitare,.8,0)],gm=.5,gh=.3,per=.6,dep=32); joue(tc,ST[6],GR+[(cuivre,.5,0)],gm=.6,gh=.4,per=1.2); C+=[ST[5],tl,tc]
tr=T(6,'repensent'); tv=T(6,'et'); joue(ST[6],tr,[(accord,1,0)],gm=.5,gh=.3,per=.6,dep=16); joue(tr,tv,[(cl,1,0)],g=MIN,gm=.5,gh=.3,per=0,v=.5); joue(tv,ST[7],[(cl,.8,12),(flute,.6,0)],gm=.45,gh=.3,per=.5,dep=32); C+=[ST[6],tr,tv]
t8=T(7,'réponse'); tn=T(7,'non')+.04; joue(ST[7],t8,[(guitare,1,0),(flute,.5,0)],gm=.55,gh=.3,per=.8); [pose(m_,t8+i*.07,clap(),.04+.007*i) for i in range(int((tn-t8)/.07))]; [pose(m_,tn,cuivre(z,.55),.6) for z in(43,49,55)]; C+=[ST[7],t8,tn]
te=T(8,'et'); td=ST[8]+at(8,'tombe')+.05; joue(ST[8],td,FEST,gm=.5,gh=.3,per=.6,dep=32); [pose(m_,td+i*.13,piano(z,1),.55) for i,z in enumerate((79,76,73,70,67,64,61))]; joue(te,ST[9],[(piano,1,0),(flute,.4,0)],g=MAJ,v=.5,per=0,gm=.55,gh=.32); C+=[ST[8],td,te]
tq=T(9,'elle'); tf=T(9,'fin'); joue(ST[9],tq,GR,gm=.5,gh=.35,per=1); nap(tq,ST[10],(43,50,55,58,62),.26); [pose(m_,tq+i*E8,cl((67,70,74,77,79,77,74,70)[i%8],1),.42) for i in range(int((ST[10]-tq)/E8))]; pose(m_,tf,gros(),.8); C+=[ST[9],tq]
tm=T(10,'le'); tz=ST[10]+at(10,'tombe')-.12; nap(ST[10],tz,(43,55,62)); [pose(m_,ST[10]+i*E8,guitare((43,43,50,43)[i%4],1,.4),.5) for i in range(int((tm-ST[10])/E8))]; [pose(m_,tm+i*.06,clap(),.03+.008*i) for i in range(int((tz-tm)/.06))]; joue(tz,ST[11],GR+[(cuivre,.6,0)],gm=.6,gh=.42,per=1.3); fin_(tz,(43,55,59,62,67)); C+=[ST[10],tm,tz]
ta=T(11,'papa'); nap(ST[11],ta,(50,54,60),.25); [pose(m_,ST[11]+i*.11,clap(),.03+.003*i) for i in range(int((ta-.15-ST[11])/.11))]; joue(ta,ST[12],[(accord,1.1,0),(cuivre,.4,-12)],gm=.55,gh=.38,per=1.1,dep=0); C+=[ST[11],ta]
to=T(12,'on'); joue(ST[12],to,[(piano,1,0)],**LOIN); nap(to,ST[13],(55,59,62,67),.2); joue(to,ST[13],[(piano,1,0),(flute,.6,0),(cl,.3,0)],gm=.55,gh=.35,per=.5); C+=[ST[12],to]
fin=tot-1.0; joue(ST[13],fin-.05,GR,gm=.55,gh=.38,per=1,dep=32); fin_(fin,(43,55,59,62,67,79)); pose(m_,fin,gros(),.6); C+=[ST[13],fin,tot]
m_=m_[:n]; ir=rng.standard_normal(int(.7*sr))*np.exp(-np.arange(int(.7*sr))/sr*8); ir*=.22/np.sqrt((ir**2).sum()); m_=m_+ss.fftconvolve(m_,ir)[:n]
L=sorted(set(C)); g_=np.ones(n)
for a,b in zip(L,L[1:]):
    i,j=int(a*sr),min(n,int(b*sr))
    if j>i: g_[i:j]=.13/max(np.sqrt((m_[i:j]**2).mean()),.02)
g_=ss.fftconvolve(np.pad(g_,(441,441),'edge'),np.ones(883)/883,'valid')[:n]; m_=np.tanh(m_*g_*1.1)
v=np.zeros(n+sr)
for i in range(NS): w=wave.open(f'{VOIX}/{i+1:02d}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; pose(v,ST[i]+DEB[i],a)
v=v[:n]; env=ss.fftconvolve((np.abs(v)>.02).astype(float),np.ones(int(.28*sr))/(.28*sr),'same'); duck=1-.58*np.clip(env*1.6,0,1); q=np.arange(n)/sr
niv=np.interp(q,[0,1.0,1.8,tot-1.8,tot-1.3,tot],[1.5,1.2,.66,.70,1.0,1.0]); fx=np.zeros(n+sr*2)
def pop_(T,g=.13): x=np.arange(int(.09*sr))/sr; pose(fx,T,np.sin(2*np.pi*np.cumsum(np.linspace(420,980,len(x)))/sr)*np.exp(-x*32),g)
def souffle(T,g=.10,d=.3): z=bq(d,500,5000,0); pose(fx,T,z*np.sin(np.pi*np.linspace(0,1,len(z)))**2,g)
def coup(T,g=.5): pose(fx,T,bq(.35,60,420,13),g); pose(fx,T,bq(.05,800,5000,50),g*.6)
def ting(T,f=1500,g=.1): x=np.arange(int(.9*sr))/sr; pose(fx,T,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*2.7*f*x))*np.exp(-x*6),g)
def eau(T,d,g=.06,f0=2500,f1=9000): z=bq(d,f0,f1,0); k=min(.2,d/4); q=np.arange(len(z))/sr; pose(fx,T,z*np.minimum(1,q/k)*np.minimum(1,(d-q)/k),g)
def glis(T,f0,f1,d,g=.1): x=np.linspace(0,1,int(d*sr)); pose(fx,T,np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*x)/sr)*np.sin(np.pi*x),g)
def artif(T): glis(T-.3,500,1500,.3,.04); coup(T,.3); pose(fx,T+.1,bq(.6,3000,9000,6),.08)
# langue de belle-mere au demarrage, puis la fete s'eteint
x=np.arange(int(.5*sr))/sr; pose(fx,0,np.sign(np.sin(2*np.pi*np.cumsum(420+60*np.minimum(1,x*8))/sr))*np.minimum(1,x/.02)*np.minimum(1,(.5-x)/.05)*.5,.10); artif(.35); glis(q0,700,120,.6,.13); eau(q0+.3,ST[1]-q0-.3)
pop_(ST[1]+.05,.2); ting(tb+.3,1300,.1); coup(tj,.3); artif(ST[2]+.3); artif(tt+.2); [pop_(tt+.3+i*.17,.06) for i in range(6)]
eau(ST[3],ST[4]-ST[3],.055); x=np.arange(0,1); [ting(ST[3]+.1+i*.35,2600,.03) for i in range(4)]; ting(T(3,'les'),2100,.13); ting(T(3,'les')+.3,2350,.1); ting(T(3,'les')+.55,1900,.1); souffle(T(3,'ciel'),.12); coup(T(3,'et')+.05,.35)
pop_(ST[4]+.1,.15); souffle(tp,.12); pop_(tp+.2,.2); eau(ST[5],tl-ST[5],.10,120,900); pop_(tl,.18); ting(T(5,'une'),1800,.16); coup(tc,.45); [pop_(ST[6]+.45+i*.09,.13) for i in range(4)]; souffle(tr-.1,.13); souffle(tv-.1,.13); glis(tv+.1,300,1200,.6,.06)
eau(ST[7],t8-ST[7],.045,400,3000); pop_(T(7,'ils'),.15); pop_(T(7,'tu'),.18); coup(tn,.8); coup(tn+.05,.4)
glis(td,900,150,.4,.12); coup(td+.27,.7); eau(td+.27,.9,.22,700,7000); eau(te,ST[9]-te,.04,400,3000); [pop_(te+.1+i*.12,.10) for i in range(5)]; ting(T(8,"qu'une"),1700,.08)
coup(ST[9]+.02,.3); [ting(tq+.2+i*(tf-tq-.2)/9,1100+i*90,.05) for i in range(9)]; coup(tf,.4); ting(tf,1900,.13)
[pose(fx,tm+i*.09,bq(.06,700,4000,40),.10) for i in range(int((tz-tm)/.09))]; coup(tz,.9); eau(tz,1.0,.16,150,2500); artif(tz+.45); artif(tz+.95)
pose(fx,ta-.42,bq(.4,1500,8000,2),.28); coup(ta,.4); ting(ta+.05,1500,.13); [pop_(ta+.5+i*.5,.08) for i in range(4)]; ting(T(11,'saoule'),2300,.12)
eau(ST[12],to-ST[12],.055); souffle(to-.1,.2,.5); [ting(to+.15+i*.13,1500+i*170,.07) for i in range(6)]
artif(ST[13]+.35); [pop_(T(13,'2027')+i*.08,.17) for i in range(4)]; pop_(T(13,'en'),.22); artif(T(13,'en')+.6); [pose(fx,T(13,'en')+.9+i*.4,bq(.03,1500,6000,80),.10) for i in range(3)]
fx=fx[:n]; mu=m_*niv*duck*.8; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.6
y=v*.98+(mu+fx*.8)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(NS): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8))
print('1re s',rm(mu[:sr]),'crete',np.abs(y).max(),'nan',np.isnan(y).any())
