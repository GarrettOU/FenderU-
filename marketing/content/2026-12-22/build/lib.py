import cv2,numpy as np,subprocess,math
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,F=1080,1920,30
C='/home/user/fenderu-/marketing/src/cutout/cover-%d.png'
def pm(a):  # premultiplied float
    a=a.astype(np.float32)/255; a[...,:3]*=a[...,3:]; return a
def load(n): return np.array(Image.open(C%n).convert('RGBA'))
def grade(im,g=1.12,s=1.12):
    x=im[...,:3].astype(np.float32); m=x.mean(2,keepdims=True); x=(m+(x-m)*s)*g
    o=im.copy(); o[...,:3]=np.clip(x,0,255); return o
def warp(im,M): return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderValue=(0,0,0,0))
def mat(scale,ang,px,py,ax,ay,sx=1.0):
    # anchor (ax,ay) in image goes to (px,py); rotate by ang (rad)
    c,s=math.cos(ang),math.sin(ang); a=scale*sx; b=scale
    return np.float32([[a*c,-b*s,px-(a*c*ax-b*s*ay)],[a*s,b*c,py-(a*s*ax+b*c*ay)]])
def shrink(im,f):
    return cv2.resize(im,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)
def over(bg,fg): return bg*(1-fg[...,3:])+fg[...,:3]
def shadow(bg,fg,dx,dy,blur,op):
    a=cv2.resize(fg[...,3],(W//8,H//8),interpolation=cv2.INTER_AREA)
    a=cv2.GaussianBlur(a,(0,0),blur/8); a=cv2.warpAffine(a,np.float32([[1,0,dx/8],[0,1,dy/8]]),(W//8,H//8),borderMode=cv2.BORDER_REPLICATE)
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)[...,None]; return bg*(1-np.clip(a,0,1)*op)
def font(sz,w=700):
    f=ImageFont.truetype('tt.ttf',sz); ax=f.get_variation_axes(); v=[a['default'] for a in ax]
    for i,a in enumerate(ax):
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        if 'eight' in n: v[i]=w
    f.set_variation_by_axes(v); return f
def text(lines,y,sz=64,fill=(255,255,255),stroke=(0,0,0),sw=7,w=700):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=font(sz,w)
    for i,l in enumerate(lines):
        assert d.textlength(l,font=f)<W-150,(l,d.textlength(l,font=f))
        d.text((W/2,y+i*sz*1.22),l,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke,anchor='ma')
    return pm(np.array(im))
def fade(t,a,b,d=.12): return max(0,min(1,(t-a)/d,(b-t)/d))
def grad(top,bot,cx=.5,cy=.42,vig=.35):
    y=np.linspace(0,1,H,dtype=np.float32)[:,None,None]; g=(np.float32(top)*(1-y)+np.float32(bot)*y)/255
    g=np.broadcast_to(g,(H,W,3)).copy(); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    r=((xx/W-cx)**2*1.2+(yy/H-cy)**2*1.6); g*=(1.12-vig*np.clip(r*2.2,0,1))[...,None]
    g+=np.random.default_rng(1).normal(0,.006,(H,W,1)).astype(np.float32); return np.clip(g,0,1)
class Out:
    def __init__(s,p): s.p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    def add(s,f): s.p.stdin.write((np.clip(f,0,1)*255+.5).astype(np.uint8).tobytes())
    def end(s): s.p.stdin.close(); assert s.p.wait()==0
SR=48000
def sfx(path,dur,ev):
    x=np.zeros(int(SR*dur)+SR); r=np.random.default_rng(3)
    for t,k,v in ev:
        i=int(t*SR)
        if k=='thud': n=int(.35*SR); u=np.arange(n)/SR; s=np.sin(2*np.pi*(95*u-60*u*u))*np.exp(-u*16)+.25*np.convolve(r.normal(0,1,n),np.ones(30)/30,'same')*np.exp(-u*60)
        elif k=='knock': n=int(.25*SR); u=np.arange(n)/SR; s=(np.sin(2*np.pi*190*u)*np.exp(-u*32)+.5*np.sin(2*np.pi*310*u)*np.exp(-u*45))+.3*np.convolve(r.normal(0,1,n),np.ones(20)/20,'same')*np.exp(-u*90)
        else:
            n=int(k*SR); u=np.arange(n)/n; z=r.normal(0,1,n); s=(np.convolve(z,np.ones(6)/6,'same')-np.convolve(z,np.ones(60)/60,'same'))*np.sin(np.pi*u)**1.5*.6
        x[i:i+n]+=s*v
    x=x[:int(SR*dur)]; x=x/max(1e-6,abs(x).max())*.6
    import wave; w=wave.open(path,'wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
def mux(v,a,o): subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',v,'-i',a,'-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',o])
def boxes(lines,y,sz=62,w=700,box=(255,255,255),ink=(12,14,20)):
    im=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); d=ImageDraw.Draw(im); f=font(sz*2,w); lh=int(sz*2*1.42)
    for i,l in enumerate(lines):
        L=d.textlength(l,font=f); assert L<2*W-240,(l,L)
        cy=y*2+i*lh+lh/2; d.rounded_rectangle((W-L/2-44,cy-lh/2-4,W+L/2+44,cy+lh/2+4),radius=34,fill=box+(255,))
    for i,l in enumerate(lines): d.text((W,y*2+i*lh+lh/2),l,font=f,fill=ink,anchor='mm')
    return pm(np.array(im.resize((W,H),Image.LANCZOS)))
def rope(p0,p1,wid=20):
    r=np.zeros((H,W,4),np.float32); a=np.zeros((H,W),np.float32); cv2.line(a,p0,p1,1.,wid,cv2.LINE_AA)
    r[...,3]=a; r[...,:3]=a[...,None]*np.float32([.12,.13,.12]); b=np.zeros((H,W),np.float32); cv2.line(b,p0,p1,1.,2,cv2.LINE_AA); r[...,:3]*=(1-.7*b[...,None]); return r
def cover_img(n,width):
    im=grade(load(n)); k=im.shape[1]/690
    n_=(im[...,3]>128).sum(1); cap=int(np.where(n_>150*k)[0][0])   # top of the white end cap
    im=im[max(0,cap-int(70*k)):]; bot=np.where((im[...,3]>128).sum(1)>150*k)[0][-1]
    s=width/im.shape[1]; H0=int(1935*width/690)                    # same body length for every cover
    b=cv2.resize(pm(im[:bot+8]),(width,H0),interpolation=cv2.INTER_AREA)
    row=np.where(b[3,:,3]>.5)[0]
    return b,(row.min()+row.max())/2
def hang(b,ax,piv,length,ang,wid):  # length: pivot -> top of picture
    M=mat(1,ang,piv[0],piv[1],ax,-length); g=warp(b,M); q=M@np.float32([ax,6,1])
    r=rope((int(piv[0]),int(piv[1])),(int(q[0]),int(q[1])),int((b[3,:,3]>.5).sum())); return g+r*(1-g[...,3:])
