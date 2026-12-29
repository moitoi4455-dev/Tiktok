# coupe les silences, accelere (1.09), egalise le volume, ajoute une pause ou la feuille « chante »
set -e; T=1.09; mkdir -p voix
while read i a b p l; do ffmpeg -nostdin -y -v error -i brut/$i.wav -af "atrim=$a:$b,asetpts=PTS-STARTPTS,rubberband=tempo=$T,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,afade=t=in:d=0.01" -ac 1 -c:a pcm_s16le voix/$i.wav
if [ -n "$p" ]; then python3 - $i $a $p $l <<'E'
import sys,wave,numpy as np
i,a,p,l=sys.argv[1],*map(float,sys.argv[2:]); f=f'voix/{i}.wav'; w=wave.open(f); x=np.frombuffer(w.readframes(w.getnframes()),'<i2'); k=int((p-a)/1.09*44100)
w=wave.open(f,'wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes(np.concatenate([x[:k],np.zeros(int(l*44100),'<i2'),x[k:]]).tobytes())
E
fi; done <<X
01 0.10 2.98
02 0.06 2.96
03 0.10 6.18
04 0.09 4.72
05 0.06 4.02
06 0.06 3.70
07 0.07 4.40
08 0.07 5.17
09 0.08 5.07
10 0.04 4.03 1.83 1.4
11 0.10 2.72
12 0.06 6.55
13 0.13 4.35 1.02 1.7
14 0.06 2.86
15 0.06 2.60
X
