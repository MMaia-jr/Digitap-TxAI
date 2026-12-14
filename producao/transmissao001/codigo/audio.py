import wave, numpy as np, json
SR=44100
def load(fn):
    w=wave.open(fn); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; return x
v11=load('/tmp/t001/v11_44.wav'); coda=load('/tmp/t001/coda_44.wav')
cuts_v11=[(25.45,28.05),(47.82,50.85),(75.55,76.42),(96.18,98.72),(100.68,103.12),(117.22,120.84),(148.12,150.27)]
cuts_coda=[(9.18,11.72)]
def apply_cuts(x,cuts):
    parts=[]; prev=0.0; mapping=[]
    for a,b in cuts:
        parts.append(x[int(prev*SR):int(a*SR)]); prev=b
    parts.append(x[int(prev*SR):])
    # 6ms fades at joins
    out=np.concatenate(parts)
    return out
def edited_time(t,cuts,offset=0.0):
    return offset+t-sum(min(b,t)-a for a,b in cuts if t>a)
nv=apply_cuts(v11,cuts_v11); nc=apply_cuts(coda,cuts_coda)
head=np.zeros(int(0.5*SR),dtype=np.float32); tail=np.zeros(int(3.0*SR),dtype=np.float32)
gap=np.zeros(int(0.35*SR),dtype=np.float32)
narr=np.concatenate([head,nv,gap,nc,tail])
print('v11 edited',len(nv)/SR,'coda edited',len(nc)/SR,'total',len(narr)/SR)
for t in [0,4.5,8.3,11.7,13.4,15.8,19.8,25.4,28.1,29.6,34.5,36,39.5,40.6,44.8,47.8,50.9,54,60.2,65.3,67.6,71,73.1,75.5,76.5,81.2,84.4,89.6,94.7,96.2,98.8,100.6,103.2,108.5,113.7,115.7,116.5,120.9,123.7,128,134,141,146.6,148.1]:
    print(f'v11 {t:6.1f} -> {edited_time(t,cuts_v11,0.5):6.2f}')
off=0.5+len(nv)/SR+0.35
print('coda offset',off)
for t in [0,2.3,6.9,9.2,11.8,13.7,20.9,24.2,26.3,32.2,34.1,36.3]:
    print(f'coda {t:6.1f} -> {edited_time(t,cuts_coda,off):6.2f}')
np.save('/tmp/t001/narr.npy',narr)
json.dump({'cuts_v11':cuts_v11,'cuts_coda':cuts_coda,'total':len(narr)/SR,'coda_offset':off},open('/tmp/t001/edit.json','w'))
