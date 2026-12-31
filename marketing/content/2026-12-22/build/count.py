import sys,datetime as dt; from lib import *
day=dt.date.fromisoformat(sys.argv[1]); n=(dt.date(2027,5,29)-day).days
raw=subprocess.run(['ffmpeg','-loglevel','error','-i','ai.mp4','-vf','minterpolate=fps=30:mi_mode=mci,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:0.5,eq=brightness=0.05:contrast=1.06:saturation=1.12:gamma=1.12','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); fr=fr[2:-2]; N=len(fr); print(day,n,N)
seq=list(range(N))+list(range(N-2,0,-1)); D=len(seq)/F
a=boxes([f"{n} days till","Memorial Day weekend"],120,66); b=boxes(["FENDERU.COM"],160,72)
o=Out('count_v.mp4')
for k,i in enumerate(seq):
    f=fr[i].astype(np.float32)/255; t=k/F
    for tx,x,y in((a,-1,D-1.9),(b,D-1.9,D+1)):
        p=fade(t,x,y)
        if p>0: f=over(f,tx*p)
    o.add(f)
o.end()
# soft water sound: slow swells of filtered noise
r=np.random.default_rng(5); m=int(D*SR); z=r.normal(0,1,m); z=np.convolve(z,np.ones(24)/24,'same')-np.convolve(z,np.ones(200)/200,'same'); u=np.arange(m)/m
e=.35+.65*(np.sin(2*np.pi*4*u)*.5+.5)**2; x=z*e; x=x/abs(x).max()*.3
import wave; w=wave.open('count.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
mux('count_v.mp4','count.wav','4-countdown.mp4')
