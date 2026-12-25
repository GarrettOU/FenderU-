import sys; from lib import *
bg=grad((186,22,38),(122,10,24),vig=.38)
Wd=468; I=[cover_img(n,Wd) for n in (5,5)]; PX=[540-Wd*.49,540+Wd*.49]; PY=-620; L=1010; D=6.8; HP=.72; A=math.radians(8)
t1=boxes(["The perfect gift for a MAGA","boat owner doesn't exi-"],130,58); t2=boxes(["Comment MAGA if you want","these on your boat"],130,60)
t3=boxes(["FENDERU.COM"],130,76)
def frame(t):
    e=A*math.exp(-.62*t)*abs(math.cos(math.pi*t/HP)); j=.006*math.sin(1.9*t)
    fr=bg.copy(); tot=np.zeros((H,W,4),np.float32)
    for i,s in((1,-1),(0,1)):
        b,ax=I[i]; g=hang(b,ax,(PX[i],PY),L,s*e+j,22); tot=g+tot*(1-g[...,3:])
    fr=over(shadow(fr,tot,46,64,40,.42),tot)
    for tx,a,b in((t1,-1,2.7),(t2,3.0,5.3),(t3,5.3,D+1)):
        o=fade(t,a,b)
        if o>0: fr=over(fr,tx*o)
    return fr
if sys.argv[1:]:
    for t in map(float,sys.argv[1:]): Image.fromarray((np.clip(frame(t),0,1)*255).astype(np.uint8)).save(f'gift_{t}.jpg')
else:
    o=Out('gift_v.mp4')
    for k in range(int(D*F+.5)): o.add(frame(k/F))
    o.end(); sfx('gift.wav',D,[(HP*(i+.5),'knock',math.exp(-.5*i)) for i in range(7)]); mux('gift_v.mp4','gift.wav','2-gift.mp4')
