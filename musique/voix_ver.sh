# coupe les silences, accelere (1.09), egalise le volume, ajoute une pause (coupure du son, revelation)
set -e; T=1.09; mkdir -p voix
while read i a b p l; do ffmpeg -nostdin -y -v error -i brut/$i.wav -af "atrim=$a:$b,asetpts=PTS-STARTPTS,rubberband=tempo=$T,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,afade=t=in:d=0.01" -ac 1 -c:a pcm_s16le voix/$i.wav
if [ -n "$p" ]; then python3 - $i $a $p $l <<'P'
import sys,wave,numpy as np
i,a,p,l=sys.argv[1],*map(float,sys.argv[2:]); f=f'voix/{i}.wav'; w=wave.open(f); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float); k=int((p-a)/1.09*44100); r=np.linspace(1,0,300); x[k-300:k]*=r; x[k:k+300]*=r[::-1]
w=wave.open(f,'wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes(np.concatenate([x[:k],np.zeros(int(l*44100)),x[k:]]).astype('<i2').tobytes())
P
fi; done <<X
01 0.11 2.64
02 0.04 3.62
03 0.11 6.18
04 0.10 2.54
05 0.08 6.98
06 0.05 4.70 1.25 0.75
07 0.05 3.50
08 0.05 6.54
09 0.05 3.98
10 0.11 2.82 2.23 0.45
11 0.05 4.25
12 0.05 5.55
13 0.05 3.78
14 0.04 3.14
15 0.11 3.24
X
