"""Musique : la vraie melodie de « Ut queant laxis » (XIe siecle, domaine public), arrangee en petite fanfare joyeuse + choeur d'enfants de synthese.
Usage : python3 son_domire.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from domire import *
from instruments import *
NS=len(B); tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T=lambda i,mot,k=0: ST[i]+at(i,mot,k)-.1; E8=BT/2
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)
_=None
# degres de la gamme de do (0 = do) ; une phrase de l'hymne par mesure de 8 croches, la 8e est une reponse originale
TH=[0,_,1,3,1,2,1,_, 1,1,0,1,2,_,2,_, 2,3,4,2,1,2,0,1, 3,_,4,5,4,3,1,1, 4,5,4,2,3,4,1,_, 5,4,5,3,4,5,5,_, 4,3,1,0,2,_,1,_, 1,4,2,1,0,_,_,_]
AC=[0,0,0,3,4,3,4,0]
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
def voixch(m,d):   # choeur d'enfants : « aah »
    q=np.arange(int(sr*(d+.12)))/sr; f=f_(m); e=np.minimum(1,q/.05)*np.minimum(1,np.maximum(0,(d+.12-q)/.12)); y=0
    for dt in(-.006,0,.005):
        ph=2*np.pi*f*(1+dt)*(q+.0005*np.sin(2*np.pi*5.5*q)*np.minimum(1,q/.25))
        for h in range(1,12): fq=f*h; y=y+np.sin(h*ph)*(np.exp(-((fq-900)/350)**2)+.7*np.exp(-((fq-1350)/300)**2)+.25*np.exp(-((fq-3000)/500)**2)+.5/h**2)
    return .28*e*y
CH=[(voixch,.9,0),(cl,.3,0)]
C=[0]
def seg(a,b,*q,**k): joue(a,b,*q,**k); C.append(a)
D6=[0,1,2,3,4,5]
tm=T(0,"c'est")
for l,i in (('do',0),('ré',1),('mi',2),('fa',3),('sol',4)): ti=max(0,T(0,l)+.02); [pose(m_,ti,f(67+MAJ[i],.45),g) for f,g in((cl,.9),(piano,.9),(cuivre,.35))]; pose(m_,ti,gros(),.5)
C+=[0]; [pose(m_,tm,cuivre(z,.9),.45) for z in(43,49,55)]; [pose(m_,tm+i*E8,guitare((43,50,49,50)[i%4],1,.4),.6) for i in range(int((ST[1]-tm)/E8))]; C+=[tm]
te=T(1,'et'); seg(ST[1],te,CH,gm=.55,gh=.35,per=.9); nap(te,ST[2],(45,52,57,60)); [pose(m_,te+i*E8,cl((69,72,76,72)[i%4],1),.45) for i in range(int((ST[2]-te)/E8))]; C+=[te]
tl=T(2,'les'); seg(ST[2],tl,[(voixch,1,0)],per=0,gm=.6,gh=.15,v=.8,basse=False); seg(tl,ST[3],[(flute,.8,1),(accord,.5,0)],gm=.4,gh=.25,per=.6,dep=16)
te=T(3,'et'); td=T(3,'dans'); seg(ST[3],te,[(guitare,1,0)],gm=.55,gh=.25,per=.3,dep=40); nap(te,td,(55,59,62)); pose(m_,te,cl(79,1),.8); pose(m_,te+.12,cl(83,1),.8); C+=[te]; seg(td,ST[4],CH,v=.9,per=0,gm=.55,gh=.2,basse=False)
D0=ST[4]+TD; nap(ST[4],D0-.05,(48,55,60),.22); [pose(m_,ST[4]+i*E8*2,guitare(48 if i%2==0 else 55,1,.5),.4) for i in range(int((D0-ST[4])/E8/2))]; C+=[ST[4],D0-.03]
for i in range(6): [pose(m_,D0+i*DEMO,f(60+MAJ[i]+o,DEMO*.92 if i<5 else .7),g) for f,g,o in((voixch,1.1,0),(voixch,.5,12),(cl,.7,0),(piano,.5,0))]; pose(m_,D0+i*DEMO,nappe(48+MAJ[i],DEMO),.35)
tu=T(5,'ut'); seg(ST[5],tu,[(guitare,1,0),(flute,.4,0)],gm=.5,gh=.3,per=.7)
for i,l in enumerate(('ut','ré','mi','fa','sol','la')): ti=T(5,l)+.02; [pose(m_,ti,f(67+MAJ[i],.4),g) for f,g in((cl,.9),(piano,.9),(voixch,.5))]; pose(m_,ti,gros(),.5); pose(m_,ti+.25,clap(),.15)
C+=[tu]
ts=T(6,'six'); tr=T(6,'remplace'); td=T(6,'car'); seg(ST[6],ts,[(cuivre,.9,-12),(piano,.5,0)],gm=.5,gh=.35,per=.7); nap(ts,tr,(50,55,59,62)); [pose(m_,ts+i*.1,clap(),.03+.004*i) for i in range(int((tr-ts)/.1))]; C+=[ts]; seg(tr,ST[7],[(accord,1,0),(cuivre,.5,0)],gm=.55,gh=.4,per=1.2,dep=32)
tc=T(7,'ce'); seg(ST[7],tc,[(piano,.9,0),(flute,.5,0)],gm=.5,gh=.3,per=1,dep=24); seg(tc,ST[8],[(voixch,1,0),(accord,.4,-12)],gm=.55,gh=.25,per=.3,dep=48)
tc=T(8,'chantent'); seg(ST[8],tc,[(cl,1,0)],gm=.5,gh=.3,per=.4); seg(tc,ST[9],CH+[(piano,.6,0)],gm=.6,gh=.42,per=1.2)
tg=T(9,'guido'); seg(ST[9],tg,[(cuivre,1,-12)],g=MIN,gm=.5,gh=.4,per=1.3); seg(tg,ST[10],[(flute,1,0),(piano,.5,0)],g=MIN,v=.55,per=0,gm=.55,gh=.3)
tp=T(10,'pape')-.2; te=T(10,'il'); nap(ST[10],tp,(43,50,55)); [pose(m_,ST[10]+i*.09,clap(),.02+.005*i) for i in range(int((tp-ST[10])/.09))]; C+=[ST[10],tp]; [pose(m_,tp+a,cuivre(z,b),.5) for a,b,m in((0,.16,(60,64,67)),(.2,.7,(60,64,67,72))) for z in m]; seg(te,ST[11],[(voixch,.8,0),(accord,.8,0)],gm=.55,gh=.38,per=1,dep=24)
tm=T(11,'mets'); nap(ST[11],tm,(45,51,57),.25); [pose(m_,ST[11]+i*E8,guitare((43,50,49,50)[i%4],1,.4),.6) for i in range(int((tm-ST[11])/E8))]; C+=[ST[11]]; seg(tm,ST[12],[(cl,1,0),(guitare,.7,0)],gm=.5,gh=.3,per=.5)
tp=T(12,'pour'); tv=T(12,'à'); seg(ST[12],tp,[(voixch,1,0),(voixch,.4,12)],v=.9,per=0,gm=.55,gh=.2,basse=False,dep=48); nap(tp,tv,(55,59,62,65)); [pose(m_,tp+i*.07,clap(),.03+.006*i) for i in range(int((tv-tp)/.07))]; C+=[tp]; seg(tv,ST[13],CH+[(cuivre,.6,0),(accord,.4,0)],gm=.6,gh=.45,per=1.3)
te=T(13,'et'); seg(ST[13],te,[(flute,.7,0),(guitare,.8,0)],gm=.5,gh=.25,per=.2,dep=8); nap(te,ST[14],(44,51,57),.2); [pose(m_,te+.05+i*.16,cuivre(z,.15),.5) for i,z in enumerate((58,57,56,55))]; C+=[te]
fin=tot-1.0; seg(ST[14],fin-.03,CH+[(piano,.5,0)],gm=.55,gh=.4,per=1,dep=32); fin_(fin,(48,55,60,64,67,72)); pose(m_,fin,gros(),.6); C+=[fin,tot]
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
# bruitages
tm=T(0,"c'est"); coup(tm,.6); [pop_(max(.01,T(0,l)),.12) for l in('do','ré','mi','fa','sol')]; souffle(T(1,'et')-.1,.14); [pop_(T(1,'et')+.1+i*.16,.12) for i in range(4)]
pop_(T(2,'les'),.18); [pose(fx,T(2,'semaines')+i*.14,bq(.05,900,5000,50),.14) for i in range(8)]; ting(T(3,'et'),1700,.16); souffle(T(3,'dans'),.16); pop_(T(3,'dans')+.1,.15); souffle(ST[4],.1); glis(T(4,'plus'),300,1300,.4,.07)
[pop_(ST[4]+TD+i*DEMO,.10) for i in range(6)]; souffle(T(5,'chaque'),.16,.5); [pop_(T(5,l),.12) for l in('ut','ré','mi','fa','sol','la')]
pop_(ST[6]+.05,.2); coup(T(6,'do'),.3); glis(T(6,'remplace'),900,180,.6,.12); coup(T(6,'remplace')+.1,.6); ting(T(6,'car'),1500,.12); glis(ST[7]+.05,300,900,.6,.06); coup(T(7,'ce'),.25); [ting(T(7,'initiales')+i*.25,1600+i*300,.14) for i in range(2)]
ting(T(8,'miracle'),2000,.13); [pop_(T(8,'chantent')+i*.12,.10) for i in range(6)]; coup(ST[9]+.03,.7); eau(T(9,'guido'),ST[10]-T(9,'guido'),.07); coup(T(9,'guido')+.1,.5)
coup(T(10,'pape')-.2,.5); ting(T(10,'pape')-.15,1400,.15); [pop_(T(10,'et')+i*.1,.11) for i in range(5)]; pop_(T(11,'mets'),.18); [pose(fx,T(11,'mets')+i*.17,bq(.05,900,5000,50),.12) for i in range(6)]; glis(T(11,'et',1),500,1600,.8,.05)
[pose(fx,T(12,'nettoie')+i*.19,bq(.15,2000,8000,8),.13) for i in range(5)]; artif(T(12,'à')+.3); coup(T(12,'à'),.4); [pop_(T(12,'à')+i*.1,.1) for i in range(5)]
pop_(T(13,'devait'),.14); coup(T(13,'et'),.35)
for i in range(2):   # coassement
    x=np.arange(int(.28*sr))/sr; pose(fx,T(13,'plus')-.05+i*.36+.5*(i>0),np.sign(np.sin(2*np.pi*(150-60*x)*x))*(.5+.5*np.sin(2*np.pi*34*x))*np.sin(np.pi*x/.28),.13)
[pop_(T(14,'portait')+i*.34,.13) for i in range(int((tot-1.2-T(14,'portait'))/.34))]; ting(T(14,'elle'),1800,.1)
fx=fx[:n]; mu=m_*niv*duck*.8; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.6
y=v*.98+(mu+fx*.8)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(NS): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8))
print('1re s',rm(mu[:sr]),'crete',np.abs(y).max(),'nan',np.isnan(y).any())
