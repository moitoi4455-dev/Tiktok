# coupe les silences, accelere (1.09), egalise le volume
set -e; T=1.09; mkdir -p voix
while read i a b; do ffmpeg -nostdin -y -v error -i brut/$i.wav -af "atrim=$a:$b,asetpts=PTS-STARTPTS,rubberband=tempo=$T,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100,afade=t=in:d=0.01" -ac 1 -c:a pcm_s16le voix/$i.wav; done <<X
01 0.05 2.98
02 0.10 4.22
03 0.05 6.00
04 0.05 4.54
05 0.05 6.27
06 0.05 3.50
07 0.05 6.13
08 0.05 5.62
09 0.10 6.45
10 0.05 5.04
11 0.10 5.22
12 0.17 7.25
13 0.05 4.78
X
