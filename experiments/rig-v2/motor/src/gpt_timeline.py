"""Compose a TxAI clip from editor-provided emotion and viseme timecodes.
Audio is optional. This tool does not infer phonemes or generate speech.
"""
import argparse,json,math,subprocess,tempfile
from pathlib import Path
from rig import Rig,LOOPS,VISEMES,OUT_SIZE,FPS
from render import encoder

def read_spec(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

class CueTrack:
    def __init__(self,spec):
        self.duration=float(spec['duration'])
        if not math.isfinite(self.duration) or self.duration<=0:raise ValueError('invalid duration')
        self.emotions=self.validate(spec.get('emotions',[]),'state',LOOPS)
        self.visemes=self.validate(spec.get('visemes',[]),'shape',VISEMES)
    def validate(self,items,key,allowed):
        out=[];last=0
        for c in sorted(items,key=lambda c:c['start']):
            s,e=float(c['start']),float(c['end']);v=c[key]
            if not (0<=s<e<=self.duration) or s<last or v not in allowed:raise ValueError(f'invalid cue: {c}')
            out.append((s,e,v));last=e
        return out
    def emotion(self,t):
        lo=0.;hi=self.duration;name='idle'
        for s,e,n in self.emotions:
            if s<=t<e:lo,hi,name=s,e,n;break
            if t<s:hi=s;break
            lo=e
        span=hi-lo
        if span<=0 or t>=self.duration:return 'idle',0.
        cycles=max(1,round(span/LOOPS[name]));phase=((t-lo)/span*cycles)%1.
        return name,phase
    def mouth(self,t):
        for s,e,v in self.visemes:
            if s<=t<e:
                if v=='REST':return v,0.
                attack=min(.035,(e-s)/3)
                u=min(1.,max(0.,min(t-s,e-t)/attack));return v,u*u*(3-2*u)
        return 'REST',0.

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('spec');p.add_argument('output');p.add_argument('--audio');a=p.parse_args();track=CueTrack(read_spec(a.spec))
    output=Path(a.output).resolve();output.parent.mkdir(parents=True,exist_ok=True)
    if output.exists():raise FileExistsError(output)
    n=round(track.duration*FPS)
    if n<1:raise ValueError('duration too short')
    if a.audio:
        ad=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',a.audio]))
        if ad>n/FPS+.045:raise ValueError('audio exceeds timeline: extend duration explicitly')
    with tempfile.TemporaryDirectory() as tmp:
        silent=Path(tmp)/'silent.mp4';r=Rig();enc=encoder(silent,*OUT_SIZE)
        for i in range(n):
            t=i/FPS;name,phase=track.emotion(t);v,g=track.mouth(t)
            enc.stdin.write(r.frame(name,phase,viseme=v,speech=g).tobytes())
        enc.stdin.close();assert enc.wait()==0
        if a.audio:
            subprocess.run(['ffmpeg','-n','-v','error','-i',str(silent),'-i',a.audio,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k','-af','apad','-shortest','-movflags','+faststart',str(output)],check=True)
        else:
            import shutil;shutil.copyfile(silent,output)
if __name__=='__main__':main()
