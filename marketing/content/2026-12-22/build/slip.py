import sys; from lib import *; ropef=rope
im=grade(load(1)); h,w=im.shape[:2]; a=im[...,3]; l=im[...,:3].mean(2)
dark=((l<112)&(a>0)).astype(np.uint8)
cov=np.zeros((h,w),np.uint8); cov[560:1990]=1
cov[440:560]=cv2.morphologyEx(dark,cv2.MORPH_CLOSE,np.ones((9,9)))[440:560]; cov[1990:2110]=cv2.morphologyEx(dark,cv2.MORPH_CLOSE,np.ones((9,9)))[1990:2110]
# keep the largest component only (drops stray shadows on the end caps)
n,lab,st,_=cv2.connectedComponentsWithStats(cov); cov=(lab==1+st[1:,4].argmax()).astype(np.uint8)
op=cv2.morphologyEx(cov,cv2.MORPH_OPEN,np.ones((11,11),np.uint8)); cov[:560]=op[:560]; cov[1990:]=op[1990:]
cm=cv2.GaussianBlur(cov.astype(np.float32),(0,0),1.1)
cover=im.copy(); cover[...,3]=(a*cm)
# bare fender: real end caps from the photo, plain white body between them
body=np.zeros((h,w),np.float32); L=[];R=[]
for y in range(470,2075):
    k=min(1,(y-470)/190); q=min(1,(2075-y)/190); e=lambda z:math.sin(z*math.pi/2)**.8 if z>0 else 0
    lt=132+(52-132)*e(k); rt=528+(642-528)*e(k); lb=100+(52-100)*e(q); rb=536+(642-536)*e(q)
    x0,x1=max(lt,lb),min(rt,rb); body[y,int(x0):int(x1)]=1; L.append((y,x0,x1))
bare=np.zeros((h,w,4),np.float32)
sh=np.zeros((h,w,3),np.float32)
for y,x0,x1 in L:
    u=(np.arange(w)-x0)/(x1-x0); u=np.clip(u,0,1); n_=(u-.42)*2
    v=.93-.30*np.clip(np.abs(n_),0,1)**2.6-.10*np.clip(n_,0,1); v+=.05*np.exp(-((u-.3)/.05)**2)
    rib=1-.05*np.exp(-(((y-650)%1250)/5.)**2) if y in range(640,1900) else 1
    sh[y]=(v*1.05)[:,None]*np.float32([1,.985,.945])
bm=cv2.GaussianBlur(body,(0,0),1.5)
caps=im.astype(np.float32)/255; ca=caps[...,3]*(1-cm); ca[620:1950]=0
bare[...,:3]=caps[...,:3]*ca[...,None]; bare[...,3]=ca
m=bm*(1-0); bare[...,:3]=bare[...,:3]*(1-m[...,None])+sh*m[...,None]; bare[...,3]=bare[...,3]*(1-m)+m
# smooth seam: body starts just above the ragged edge of the photo's end cap
for (ya,yb,lo) in((484,520,False),(2030,2062,True)):
    pass
S=.62; fac=S; B=shrink(bare,fac); CV=shrink(pm(cover),fac); sh_,sw_=B.shape[:2]
ax,ay=361*fac,0
bg=grad((86,170,226),(196,228,244),vig=.18)
X=[292,788]; Y=330
ROPE=360
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
OFF=1500*fac
def slide(t,t0,start=1.0):  # two pulls
    p=.62*ease((t-t0)/.36)+.38*ease((t-t0-.46)/.24); return start*(1-p)*OFF
def swing(t,t0,A): 
    u=t-t0; return A*math.exp(-1.5*u)*math.sin(6.2*u) if u>0 else 0
T0=[.55,2.25]; ST=[.52,.80]
D=5.4
t1=boxes(["How fast do MAGA","fender covers go on?"],150,64); t2=boxes(["That fast."],150,84); t3=boxes(["Two covers in every order","FENDERU.COM"],150,60)
def frame(t):
    fr=bg.copy()
    for i in (0,1):
        s=slide(t,T0[i],ST[i]); land=T0[i]+.70
        jig=.010*math.sin(t*1.7+i)+ (.006*math.sin((t-T0[i])*22) if T0[i]<t<land else 0)+swing(t,land,.055*(1 if i==0 else -1))
        px,py=X[i],-60
        A=ay+0
        M=mat(1,jig,px,py,ax,-(Y-0)*1.0)
        # rope to top of frame
        q=M@np.float32([ax,8,1]); g=warp(B,M); rp=ropef((int(px),-60),(int(q[0]),int(q[1])),30)
        sq=1+ (.05*math.exp(-9*(t-land))*math.cos(28*(t-land)) if t>land else 0)
        Mc=mat(1,jig,px,py,ax,-(Y)-s,1.0); Mc=mat(1,jig,px,py,ax,-(Y)-s)
        c=warp(CV,Mc)
        tot=rp+g*(1-rp[...,3:]); tot=c+tot*(1-c[...,3:])
        fr=shadow(fr,tot,34,46,34,.33); fr=over(fr,tot)
    for tx,a,b in((t1,-1,1.32),(t2,1.32,3.0),(t3,3.6,D+1)):
        o=fade(t,a,b,.08) if a>0 else fade(t,a,b,.08)
        if o>0: fr=over(fr,tx*o)
    return fr
if sys.argv[1:]:
    for t in map(float,sys.argv[1:]): Image.fromarray((np.clip(frame(t),0,1)*255).astype(np.uint8)).save(f'slip_{t}.jpg')
else:
    o=Out('slip_v.mp4')
    for k in range(int(D*F)): o.add(frame(k/F))
    o.end()
    ev=[]
    for i in(0,1): ev+=[(T0[i],.36,1.0),(T0[i]+.46,.24,1.0),(T0[i]+.70,'thud',.8)]
    sfx('slip.wav',D,ev); mux('slip_v.mp4','slip.wav','1-how-fast.mp4')
