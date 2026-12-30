"""音：3・2・1の「ピッ」、答えの「ピーン」、単語の声（アプリの envelope.mp3）。曲は自作のもの
使い方: python3 oto.py <コマのフォルダ> <envelope.mp3> <曲.wav> <出力フォルダ> <例文の声> <ほーちゃんの声> <出力の名前> <えびしの問いの声> <えびしの「あったにゃ！」の声>"""
import sys,subprocess,numpy as np,wave
import glob
FR,SM,BG,OUT=sys.argv[1:5]; NM=sys.argv[7]; R=48000; D=len(glob.glob(FR+'/f*.jpg'))/30; L=int(D*R); a=np.zeros(L)
def put(x,t):
    i=int(t*R); x=x[:L-i]; a[i:i+len(x)]+=x
def tone(fs,d,v): t=np.arange(int(d*R))/R; return v*sum(np.sin(2*np.pi*f*t) for f in fs)*np.minimum(1,t*200)*np.exp(-t*5/d)
H1,H2=24,8   # rec.py と同じ
for f in (46+H1,68+H1,90+H1): put(tone([880],.13,.16),f/30)
put(tone([1318.5,1975.5],.7,.12),(112+H1)/30)
def koe(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-af","silenceremove=1:0:-45dB,loudnorm=I=-16:TP=-2","-ar",str(R),"-ac","1","-f","s16le","-"],capture_output=True).stdout,np.int16)/32768
v=koe(SM); put(v,(116+H1)/30); put(koe(sys.argv[5]),(247+H1+H2)/30); put(koe(sys.argv[6])*.9,(294+H1+H2)/30)
for i,f in enumerate((392,370,349)): put(tone([f],.22,.1),(170+H1+i*6)/30)   # がっかり
put(tone([700,1050],.15,.08),(168+H1)/30)
for i in range(5): put(tone([520+i*60],.07,.05),(146+H1+i*5)/30)   # 開ける前のわくわく
for i,f in enumerate((784,988,1175,1568)): put(tone([f],.3,.11),(209+H1+i*3)/30)   # 裏返って、うれしい
put(koe(sys.argv[8]),1/30); put(koe(sys.argv[9]),(213+H1)/30)   # えびしの声
def save(x,p):
    w=wave.open(p,"wb"); w.setparams((1,2,R,0,"NONE","")); w.writeframes((np.clip(x,-.97,.97)*32767).astype(np.int16).tobytes()); w.close()
save(a,"/tmp/es_a.wav")
subprocess.run(f"ffmpeg -y -v error -framerate 30 -i {FR}/f%04d.jpg -i /tmp/es_a.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 160k -t {D} -movflags +faststart /tmp/es_v.mp4",shell=True,check=True)
subprocess.run(f"ffmpeg -y -v error -i /tmp/es_v.mp4 -stream_loop 2 -i {BG} -filter_complex \"[1:a]atrim=0:{D},volume=0.28,afade=t=in:d=0.05,afade=t=out:st={D-.25}:d=0.2,aresample=48000,pan=mono|c0=0.5*c0+0.5*c1[b];[0:a][b]amix=inputs=2:normalize=0,alimiter=limit=0.95[o]\" -map 0:v -map [o] -c:v copy -c:a aac -b:a 160k -movflags +faststart {OUT}/{NM}",shell=True,check=True)
