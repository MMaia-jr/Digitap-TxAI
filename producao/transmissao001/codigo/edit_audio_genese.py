import subprocess,re,wave,json
src='/tmp/genese/voz-bruta.wav'
out=subprocess.run(['ffmpeg','-i',src,'-af','silencedetect=noise=-35dB:d=0.35','-f','null','-'],capture_output=True,text=True).stderr
starts=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]
ends=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
w=wave.open(src); sr=w.getframerate(); n=w.getnframes(); ch=w.getnchannels(); sw=w.getsampwidth()
data=w.readframes(n); w.close()
bpf=ch*sw
def sl(a,b): return data[int(a*sr)*bpf:int(b*sr)*bpf]
DROP={2,9}  # "Estranho, nao acha?" e "Depois vieram outras formas de transformar o territorio."
KEEP_PAUSE=0.24
pieces=[]; timeline=[]; t=0.0; prev=0.0
for i,(s,e) in enumerate(zip(starts,ends)):
    if i not in DROP:
        pieces.append(sl(prev,s)); timeline.append({'seg':i,'start':round(t,2),'end':round(t+(s-prev),2)}); t+=s-prev
        pieces.append(sl(s,s+KEEP_PAUSE)); t+=KEEP_PAUSE
    prev=e
# tail
pieces.append(sl(prev,n/sr)); timeline.append({'seg':99,'start':round(t,2),'end':round(t+(n/sr-prev),2)}); t+=n/sr-prev
o=wave.open('/tmp/genese/voz-final.wav','w'); o.setnchannels(ch); o.setsampwidth(sw); o.setframerate(sr)
o.writeframes(b''.join(pieces)); o.close()
json.dump(timeline,open('/tmp/genese/timeline.json','w'),indent=1)
print('dur',round(t,2)); print(timeline)
