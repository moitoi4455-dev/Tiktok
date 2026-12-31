# coupe les silences, accelere (1.09), egalise le volume
set -e; T=1.09; mkdir -p voix
while read i a b; do ffmpeg -nostdin -y -v error -i brut/$i.wav -af "atrim=$a:$b,asetpts=PTS-STARTPTS,rubberband=tempo=$T,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,afade=t=in:d=0.01" -ac 1 -c:a pcm_s16le voix/$i.wav; done <<X
01 0.03 3.24
02 0.03 5.04
03 0.12 5.20
04 0.03 3.36
05 0.03 4.40
06 0.03 3.00
07 0.03 6.08
08 0.10 3.68
09 0.09 6.18
10 0.03 2.96
11 0.10 5.42
12 0.12 3.26
13 0.05 4.32
14 0.03 3.92
X
# deux pauses de suspense dans la phrase 13 (revelation)
python3 - <<'P'
import wave,numpy as np
f='voix/13.wav'; w=wave.open(f); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float); r=np.linspace(1,0,300)
for p,l in((2.71,.3),(1.39,.6)):
    k=int((p-.05)/1.09*44100); x[k-300:k]*=r; x[k:k+300]*=r[::-1]; x=np.concatenate([x[:k],np.zeros(int(l*44100)),x[k:]])
w=wave.open(f,'wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes(x.astype('<i2').tobytes())
P
