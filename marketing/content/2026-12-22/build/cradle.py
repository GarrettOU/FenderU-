import sys; from lib import *
bg=grad((250,249,246),(214,218,224),vig=.22)
Wd=304; I=[cover_img(n,Wd) for n in (5,5,5)]
hmin=min(b.shape[0] for b,_ in I); PX=[540-Wd*.97,540,540+Wd*.97]; PY=-260; T=1.2; D=7.2; A=math.radians(11.5)
L=880
t1=boxes(["Bet you can't look away"],200,66); t2=boxes(["MAGA fender covers","FENDERU.COM"],1620,62)
def frame(t):
    c=math.cos(2*math.pi*t/T); an=[A*max(0,c),0,-A*max(0,-c)]
    k=.004*math.sin(2*math.pi*t/T); an[1]=k; an[0]+=k*(c<=0); an[2]+=k*(c>0)
    fr=bg.copy(); tot=np.zeros((H,W,4),np.float32)
    for i in (1,0,2):
        b,ax=I[i]; g=hang(b,ax,(PX[i],PY),L,an[i],14); tot=g+tot*(1-g[...,3:])
    fr=over(shadow(fr,tot,42,60,42,.34),tot)
    for tx,a,b in((t1,-1,3.0),(t2,4.2,D+1)):
        o=fade(t,a,b)
        if o>0: fr=over(fr,tx*o)
    return fr
if sys.argv[1:]:
    for t in map(float,sys.argv[1:]): Image.fromarray((np.clip(frame(t),0,1)*255).astype(np.uint8)).save(f'cradle_{t}.jpg')
else:
    o=Out('cradle_v.mp4')
    for k in range(int(D*F+.5)): o.add(frame(k/F))
    o.end(); sfx('cradle.wav',D,[(T/4+i*T/2,'knock',1.) for i in range(12)]); mux('cradle_v.mp4','cradle.wav','3-cradle.mp4')
