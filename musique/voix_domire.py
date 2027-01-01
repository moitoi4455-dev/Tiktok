"""Coupe les silences (et memorise les coupes), accelere (1.09), egalise. Usage : python3 voix_domire.py <dossier avec brut/>"""
import sys,os,json,wave,subprocess,numpy as np
os.chdir(sys.argv[1]); os.makedirs('voix',exist_ok=True); J={}
MAX={1:.15,6:.24,7:.24,11:.34,14:.30}
for i in range(1,16):
    w=wave.open(f'brut/{i:02d}.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)
    e=np.sqrt(np.convolve((x/32768)**2,np.ones(480)/480,'same'))[::240]; z=np.flatnonzero(e>.012); m=MAX.get(i,.24)
    cut=[(0,max(0,z[0]/100-.03))]+[(p/100+m*.6,q/100-m*.4) for p,q in zip(z,z[1:]) if (q-p)/100>m]+[(min(len(x)/sr,z[-1]/100+.08),len(x)/sr)]
    k=np.ones(len(x),bool)
    for a,b in cut: k[int(a*sr):int(b*sr)]=False
    y=x.copy(); r=np.linspace(1,0,120)
    for a,b in cut[1:]:
        p,q=int(a*sr),int(b*sr); y[max(0,p-120):p]*=r[:p-max(0,p-120)]; n=min(120,len(y)-q); y[q:q+n]*=r[::-1][:n]
    w=wave.open('tmp.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes(y[k].astype('<i2').tobytes()); w.close(); J[i]=cut
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i','tmp.wav','-af','rubberband=tempo=1.09,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,afade=t=in:d=0.01','-ac','1','-c:a','pcm_s16le',f'voix/{i:02d}.wav'],check=True)
json.dump(J,open('voix/coupes.json','w'))
