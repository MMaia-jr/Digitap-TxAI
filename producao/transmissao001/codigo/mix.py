import numpy as np, wave
SR=44100; narr=np.load('/tmp/t001/narr.npy'); n=len(narr); t=np.arange(n)/SR
rng=np.random.default_rng(3)
# river/ambient: filtered noise (cumulative smoothing via FFT lowpass)
noise=rng.standard_normal(n).astype(np.float32)
f=np.fft.rfft(noise); freqs=np.fft.rfftfreq(n,1/SR)
f*=np.exp(-freqs/420); amb=np.fft.irfft(f,n).astype(np.float32); amb/=np.abs(amb).max()
# swell: stronger in ancestral/rio stretches, weaker in cafe/ferrovia/meta
env=np.full(n,0.35,dtype=np.float32)
for a,b,v in [(0,20.3,1.0),(20.3,32.4,0.25),(37.4,48.9,0.8),(70.4,75.2,0.2),(75.2,83.6,1.0),(104.7,119.4,0.8),(119.4,133.9,0.9),(145,170.7,0.7)]:
    env[int(a*SR):int(b*SR)]=v
# smooth env
k=np.ones(SR)//1; env=np.convolve(env,np.ones(SR)/SR,mode='same').astype(np.float32)
amb=amb*env*0.045
# low drone
drone=(np.sin(2*np.pi*55*t)+0.5*np.sin(2*np.pi*82.5*t)).astype(np.float32)*0.008
# key clicks at caption typing starts
clicks=np.zeros(n,dtype=np.float32)
starts=[0,5,8.8,13.9,16.3,18.2,20.3,24.6,26.4,27.5,32.4,37.4,42.7,48.9,55.1,60.2,65.9,70.4,75.2,79.5,83.6,88.7,92.2,97.5,104.7,109.1,113.4,119.4,126.4,133.9,143.1,145,152.2,157.6,163.5,165.4]
for s in starts:
    for j in range(14):
        pos=int((s+0.25+j*0.045)*SR)
        if pos+900<n:
            seg=rng.standard_normal(900).astype(np.float32)*np.exp(-np.arange(900)/140)
            clicks[pos:pos+900]+=seg*0.05
mix=narr+amb+drone+clicks
peak=np.abs(mix).max(); mix=mix/peak*0.89
stereo=np.stack([mix,mix],axis=1)
w=wave.open('/tmp/t001/final_audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((stereo*32767).astype(np.int16).tobytes()); w.close()
print('dur',n/SR,'peak',peak)
