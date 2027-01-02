"""Musique de « champs.py » : melodies du domaine public uniquement (London Bridge, Yankee Doodle, Ach du lieber Augustin, Sakura, La Marseillaise) + valse musette originale.
Jamais la melodie de la chanson racontee. Usage : python3 son_champs.py <voix> <travail>"""
import sys; A_=sys.argv[1:3]; sys.argv=['x',*A_,'rien']
from champs import *
from instruments import *
NS=len(B); tot=sum(SD); n=int(tot*sr); m_=np.zeros(n+sr*4); T=lambda i,mot,k=0: ST[i]+at(i,mot,k); E8=BT/2
def bq(d,f0,f1,dc):
    z=rng.standard_normal(int(d*sr)); b_,a_=ss.butter(2,[f0/(sr/2),f1/(sr/2)],'band'); z=ss.lfilter(b_,a_,z); z/=np.abs(z).max(); return z*np.exp(-np.arange(len(z))/sr*dc)

def piano(m,d): q=np.arange(int(sr*1.6))/sr; f=f_(m); return np.minimum(1,q/.003)*np.exp(-q*(2.2+m*.01))*sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*h*1.4)/h**1.3 for h in range(1,7))*.8
def gros(): x=np.arange(int(.35*sr))/sr; return np.sin(2*np.pi*np.cumsum(48+75*np.exp(-x*40))/sr)*np.exp(-x*11)
def charl(g=1): return bq(.05,6000,14000,70)*g
def clap(): return bq(.13,900,5000,30)
def koto(m,d): b_=boite(m,d); return guitare(m+12,d,1.3)[:len(b_)]+.3*b_
# (degre midi relatif a do=60, duree en croches) ; AC : accords (un par temps fort : duree, notes)
def P_(s): r=[]; [r.append((None if a=='.' else int(a),float(b))) for a,b in (z.split(':') for z in s.split())]; return r
AIR=dict(
 valse=(P_('7:2 9:2 7:2 4:4 0:2 2:2 5:2 9:2 7:6 11:2 12:2 14:2 16:4 12:2 9:2 11:2 9:2 7:6 9:2 12:2 16:2 14:4 9:2 5:2 9:2 14:2 12:4 7:2 4:2 7:2 12:2 11:2 9:2 7:2 2:2 5:2 11:2 12:6'),6,['C','F','G','C','G','C','F','C','Am','Dm','F','C','C','G','G','C']),
 pont=(P_('7:3 9:1 7:2 5:2 4:2 5:2 7:4 2:2 4:2 5:4 4:2 5:2 7:4 7:3 9:1 7:2 5:2 4:2 5:2 7:4 2:4 7:4 4:2 0:6'),8,['C','C','G','C','C','C','G','C']),
 yankee=(P_('12:2 12:2 14:2 16:2 12:2 16:2 14:4 12:2 12:2 14:2 16:2 12:4 11:4 12:2 12:2 14:2 16:2 17:2 16:2 14:2 12:2 11:2 7:2 9:2 11:2 12:4 12:4'),8,['C','G','C','G','C','F','G','C']),
 augustin=(P_('7:3 9:1 7:1 5:1 4:2 0:2 0:2 2:2 -5:2 -5:2 4:2 0:2 0:2 7:3 9:1 7:1 5:1 4:2 0:2 0:2 2:2 -5:4 0:6'),6,['C','C','G','C','C','C','G','C']),
 sakura=(P_('9:2 9:2 11:4 9:2 9:2 11:4 9:2 11:2 12:2 11:2 9:2 11:1 9:1 5:4'),8,['Am','Am','Am','F']),
 mars=(P_('-5:1 -5:1 0:2 0:2 2:2 2:2 7:3 4:1 0:1 4:1 0:1 -3:1 5:4 2:2 -1:2 0:4'),8,['C','C','C','F','G','C']))
CH=dict(C=(0,4,7),F=(5,9,12),G=(7,11,14),Am=(9,12,16),Dm=(2,5,9))
MINR={4:3,9:8,11:10,16:15,-3:-4}
def air(nom,a,b,vx,v=1.0,tr=0,gm=.5,gh=.3,per=.8,mineur=False,dep=0,boucle=True):
    """joue l'air de a a b (secondes) ; v = vitesse, tr = transposition ; un changement d'accord par mesure"""
    mel,bar,ac=AIR[nom]; e=E8/v; f2=(lambda z:MINR.get(z,z)) if mineur else (lambda z:z); L=sum(x for _q,x in mel); t0=a-dep*e
    while t0<b-.06:
        k=0
        for z,l in mel:
            T0=t0+k*e; k+=l
            if z is None or T0<a-.01 or T0>=b-.06: continue
            [pose(m_,T0,f(60+f2(z)+tr+o,min(l*e*.95,b-T0)),gm*w) for f,w,o in vx]
        for j in range(int(L)):
            T0=t0+j*e
            if T0<a-.01 or T0>=b-.06: continue
            r=[60+f2(q)+tr-12 for q in CH[ac[int(j//bar)%len(ac)]]]; q=j%bar
            if gh:
                if q==0 or(bar==8 and q==4): pose(m_,T0,guitare(r[0]-12 if q==0 else r[2]-12,1,.6),gh*1.5)
                if (bar==6 and q in(2,4)) or(bar==8 and q in(2,6)): [pose(m_,T0,piano(y,1),gh*.55) for y in r]
            if per:
                if q==0 or(bar==8 and q==4): pose(m_,T0,gros(),.38*per)
                if (bar==6 and q in(2,4)) or(bar==8 and q in(2,6)): pose(m_,T0,clap(),.13*per)
                pose(m_,T0,charl(),.04*per)
        if not boucle: break
        t0+=L*e
def nap(a,b,ms,g=.3): [pose(m_,a,nappe(z,max(.3,b-a)),g) for z in ms]
def sus(a,b,r=43): [pose(m_,a+i*E8,guitare((r,r+7,r+6,r+7)[i%4],1,.4),.6) for i in range(max(0,int((b-a)/E8)))]
def roul(a,b): [pose(m_,a+i*.07,clap(),.03+.005*i) for i in range(max(0,int((b-a)/.07)))]
C=[0]
def seg(nom,a,b,*q,**k): air(nom,a,b,*q,**k); C.append(a)
ACC=[(accord,1,0),(accord,.4,12)]; FEST=ACC+[(piano,.5,0),(boite,.25,0)]
t=T(0,"n'est"); seg('valse',0,t,FEST,v=1.25,gm=.6,gh=.4,per=1); [pose(m_,t,cuivre(z,1.0),.5) for z in(44,50,56)]; sus(t+.1,ST[1]); C.append(t)
t=T(1,'et'); seg('valse',ST[1],t,[(guitare,1,0)],v=1.1,mineur=True,per=.3); sus(t,ST[2]); nap(t,ST[2],(43,50,55),.2); C.append(t)
seg('pont',ST[2],ST[3],[(piano,.9,12),(flute,.5,12)],v=1.15,gm=.5,gh=.35,per=1)
t=T(3,'le'); seg('pont',ST[3],ST[4],[(flute,1,0),(piano,.4,0)],v=.7,mineur=True,per=0,gh=.3)
t=T(4,'tombe'); seg('valse',ST[4],t,[(guitare,1,0)],v=1,per=.2); [pose(m_,t+i*.09,boite(z,1),.7) for i,z in enumerate((72,76,79,84))]; C.append(t); seg('pont',T(4,'et'),ST[5],[(piano,.7,0),(accord,.4,0)],v=1.15,per=.9)
t=T(5,'et'); u=T(5,'il'); seg('valse',ST[5],t,FEST,v=1.25,dep=24,per=.9); seg('valse',t,u,[(flute,.9,12)],v=1.15,per=.3,gh=.3); seg('yankee',u,ST[6],[(cuivre,.8,0),(flute,.8,12)],v=1.3,gm=.5,gh=.4,per=1.3)
t=T(6,"c'est"); seg('valse',ST[6],t,[(accord,.7,0),(guitare,.5,0)],v=1,gm=.45,gh=.3,per=.2,dep=48); sus(t,ST[7],45); C.append(t)
t=T(7,'un'); nap(ST[7],t,(48,55,60),.25); [pose(m_,ST[7]+i*E8,boite((72,76,79,76)[i%4],1),.35) for i in range(int((t-ST[7])/E8))]; C.append(ST[7]); seg('pont',t,ST[8],FEST,v=1.15,per=.9)
t=T(8,'traverse'); u=T(8,'à'); seg('pont',ST[8],t,[(piano,.9,12)],v=1.25,per=1); seg('pont',t,u,[(flute,1,0),(accord,.5,0)],v=1.15,tr=2,per=.5,dep=32); seg('valse',u,ST[9],FEST,v=1.3,per=1.2)
seg('valse',ST[9],ST[10],FEST+[(cuivre,.5,0)],v=1.35,gm=.6,gh=.45,per=1.3,dep=24)
t=T(10,'en'); u=T(10,'et'); roul(ST[10],t); nap(ST[10],t,(55,59,62),.3); C.append(ST[10]); seg('augustin',t,u,[(cuivre,.8,0),(accord,.8,12)],v=1.5,gm=.55,gh=.45,per=1.2); seg('sakura',u,ST[11],[(koto,1,0),(flute,.4,0)],v=1.5,gm=.7,gh=0,per=.1)
t=T(11,'leur'); seg('pont',ST[11],t,[(piano,.9,0)],v=1,per=.4); seg('pont',t,ST[12],[(flute,1,0),(piano,.5,0)],v=.62,mineur=True,per=0)
t=T(12,'elle'); u=T(12,'waterloo'); sus(ST[12],t,45); C.append(ST[12]); roul(t,u); nap(t,u,(44,51,57),.25); C.append(t); [pose(m_,u+a,cuivre(z,b),.5) for a,b in((0,.16),(.2,.16),(.4,.9)) for z in(48,60,64,67)]; pose(m_,u,gros(),.8); C.append(u)
t=T(13,'comme'); seg('mars',ST[13],t,[(cuivre,1,0),(cuivre,.5,-12)],v=1.3,mineur=True,per=1.3); seg('mars',t,ST[14],[(flute,1,0),(cuivre,.3,-12)],v=.75,mineur=True,per=0,gh=.35)
t=T(14,'devine'); u=T(14,'napoléon'); seg('valse',ST[14],t,ACC,v=1.15,per=.6); roul(t,u); nap(t,u,(43,50,55),.25); C.append(t); seg('mars',u,ST[15],[(cuivre,1,0),(cuivre,.5,12),(piano,.6,0)],v=1.5,gm=.6,gh=.4,per=1.4,dep=2)
fin=tot-1.0; seg('valse',ST[15],fin-.03,FEST,v=1.3,per=1,dep=0); [pose(m_,fin,f(z,.9),.45*w) for z in(48,55,60,64,67,72) for f,w in((piano,1),(accord,.5))]; pose(m_,fin,gros(),.6); C+=[fin,tot]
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
t=T(0,"n'est"); coup(t,.6); glis(t,900,200,.6,.1); coup(T(1,'autre'),.4); [souffle(T(1,'autre')+q,.16,.15) for q in(0,.15)]; ting(T(1,'son'),1300,.12); glis(T(1,'bondir'),300,1100,.3,.1)
[pose(fx,ST[2]+.6+q,np.sin(2*np.pi*f*np.arange(int(.16*sr))/sr)*np.hanning(int(.16*sr)),.1) for q,f in((0,420),(0,530),(.22,420),(.22,530))]; ting(ST[2]+.1,520,.16); [pop_(T(2,'cinq')+i*.09,.13) for i in range(5)]; pop_(T(2,'une'),.15)
coup(ST[3]+.05,.35); eau(T(3,'le'),ST[4]-T(3,'le'),.06); ting(T(4,'tombe'),1900,.15); pop_(T(4,'et'),.15); [pose(fx,T(4,'le')+i*.11,bq(.03,2000,8000,90),.06) for i in range(12)]
ting(ST[5]+.05,1500,.15); souffle(T(5,'et')-.1,.14); artif(T(5,'il')+.3); artif(T(5,'né',1)+.2); coup(T(5,'il'),.3)
pop_(ST[6]+.1,.15); pop_(T(6,"c'est"),.18); [pop_(T(6,"c'est")+.25+i*.14,.11) for i in range(3)]; pop_(T(7,'réponse'),.14); souffle(T(7,'un')-.05,.18); ting(T(7,'champs'),1700,.16)
pop_(ST[8]+.1,.18); coup(T(8,'fait'),.25); eau(T(8,'traverse'),T(8,'et',1)-T(8,'traverse'),.07,400,3000); coup(T(8,'à'),.3); ting(T(8,'à'),1800,.14)
[pop_(T(9,'plus')+i*.09,.09) for i in range(12)]; ting(T(9,'disques'),1600,.17); ting(T(9,'disques')+.12,2100,.14); pop_(T(10,'en'),.18); x=np.arange(int(2*sr))/sr; pose(fx,T(10,'et'),sum(np.sin(2*np.pi*110*k*x)*np.exp(-x*(1.5+k)) for k in(1,1.5,2.7,4.1)),.13)
eau(T(11,'leur'),ST[12]-T(11,'leur'),.06); coup(T(11,'leur')+.3,.3); glis(T(11,'leur')+.3,600,250,.5,.06); souffle(T(12,'waterloo')-.05,.2,.5); artif(T(12,'waterloo')+.35); coup(T(12,'waterloo'),.5)
coup(ST[13]+.05,.6); [coup(ST[13]+.35*i+.1,.25) for i in range(1,4)]; eau(T(13,'comme'),ST[14]-T(13,'comme'),.07); coup(T(13,'comme')+.1,.5); glis(T(13,'défaite'),700,220,.7,.08)
pop_(T(14,'tout'),.14); souffle(T(14,'devine'),.15); coup(T(14,'napoléon'),.5); ting(T(14,'napoléon')+.05,1400,.15); [pop_(T(15,'quelle')+i*.36,.12) for i in range(int((tot-1.2-T(15,'quelle'))/.36))]
fx=fx[:n]; mu=m_*niv*duck*.8; fd=np.ones(n); fd[-2*sr:]=np.linspace(1,0,2*sr)**.6
y=v*.98+(mu+fx*.8)*fd; y=np.tanh(y*1.02)/np.tanh(1.02)*.96; y=np.clip(y,-.97,.97)
w=wave.open(f'{TR}/son.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes())
rm=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1)
for i in range(NS): a,b=int(ST[i]*sr),int(ST[i+1]*sr); print(i+1,'voix',rm(v[a:b]),'musique',rm(mu[a:b]),'bruits',rm(fx[a:b]*.8))
print('1re s',rm(mu[:sr]),'crete',np.abs(y).max(),'nan',np.isnan(y).any())
