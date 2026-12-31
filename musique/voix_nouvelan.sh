# coupe les silences, accelere (1.09), egalise le volume
set -e; T=1.09; mkdir -p voix
while read i a b; do ffmpeg -nostdin -y -v error -i brut/$i.wav -af "atrim=$a:$b,asetpts=PTS-STARTPTS,rubberband=tempo=$T,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,afade=t=in:d=0.01" -ac 1 -c:a pcm_s16le voix/$i.wav; done <<X
01 0.00 2.70
02 0.00 3.46
03 0.13 4.30
04 0.09 4.90
05 0.00 3.19
06 0.10 5.64
07 0.00 4.74
08 0.10 5.28
09 0.00 4.36
10 0.11 4.20
11 0.07 3.75
12 0.10 4.60
13 0.10 5.04
14 0.09 3.56
X
# pauses de suspense : avant « non » (8) et avant « Papa » (12)
python3 - <<'P'
import wave,numpy as np
for f,ld,p,l in(('08',.10,4.95,.35),('12',.10,2.02,.55)):
    f=f'voix/{f}.wav'; w=wave.open(f); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float); k0=int((p-ld)/1.09*44100)
    e=np.convolve(np.abs(x),np.ones(1500)/1500,'same'); a=k0-9000; k=a+int(np.argmin(e[a:k0+7000])); print(f,'coupe',round(k/44100*1.09+ld,2)); r=np.linspace(1,0,300); x[k-300:k]*=r; x[k:k+300]*=r[::-1]; x=np.concatenate([x[:k],np.zeros(int(l*44100)),x[k:]])
    w=wave.open(f,'wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes(x.astype('<i2').tobytes())
P
