# coupe les silences, accelere (1.09), egalise le volume
set -e; T=1.09
while read i a b; do ffmpeg -nostdin -y -v error -i brut/$i.bin -af "atrim=$a:$b,asetpts=PTS-STARTPTS,rubberband=tempo=$T,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,afade=t=in:d=0.01" -ac 1 -c:a pcm_s16le voix/$i.wav; done <<X
01 0.12 3.10
02 0.06 3.50
03 0.11 4.08
04 0.10 1.90
05 0.12 7.33
06 0.10 3.42
07 0.14 3.60
08 0.11 4.54
09 0.11 5.43
10 0.10 7.17
11 0.10 6.20
12 0.06 4.56
13 0.06 4.06
14 0.06 2.80
X
