"""Instruments de synthese (numpy)"""
import numpy as np, scipy.signal as ss
sr=44100; rng=np.random.default_rng(3)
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
