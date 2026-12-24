import numpy as np,cv2,cairocffi as C,subprocess,math,os,sys
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;FPS=30
SER=('/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc',1);SAN=('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',1)
LI=('/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',0);LS=('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',0)
def ease(t):
    t=min(1,max(0,t));return t*t*(3-2*t)
def surf(a):
    a=np.ascontiguousarray(a);s=C.ImageSurface.create_for_data(a,C.FORMAT_ARGB32,a.shape[1],a.shape[0],a.shape[1]*4);s._keep=a;return s
def text(t,font,size,col,track=0):
    F=ImageFont.truetype(font[0],size,index=font[1])
    w=sum(F.getlength(c)+track for c in t)-track if track else F.getlength(t)
    im=Image.new('L',(int(w)+24,size*2));d=ImageDraw.Draw(im);b=size*1.45
    if track:
        x=12
        for c in t:d.text((x,b),c,font=F,fill=255,anchor='ls');x+=F.getlength(c)+track
    else:d.text((12,b),t,font=F,fill=255,anchor='ls')
    m=np.asarray(im).astype(np.float32)/255;sh=np.zeros(m.shape+(4,),np.uint8)
    for i,c in enumerate(col[::-1]):sh[...,i]=m*c
    sh[...,3]=m*255;s=surf(sh);s.w=im.width;s.base=b;assert w<1000,(t,w);return s
def rich(t,font,size,col,hi=(255,206,122)):
    import re
    F=ImageFont.truetype(font[0],size,index=font[1]);ps=[(p,i%2) for i,p in enumerate(re.split(r'\[\[|\]\]',t)) if p]
    w=sum(F.getlength(p) for p,_ in ps);assert w<1000,(t,w);b=size*1.45;out=None;x=12
    sh=np.zeros((size*2,int(w)+24,4),np.float32)
    for p,k in ps:
        im=Image.new('L',(sh.shape[1],size*2));ImageDraw.Draw(im).text((x,b),p,font=F,fill=255,anchor='ls');x+=F.getlength(p)
        m=np.asarray(im).astype(np.float32)/255
        for i,c in enumerate((hi if k else col)[::-1]):sh[...,i]+=m*c
        sh[...,3]+=m*255
    q=surf(np.clip(sh,0,255).astype(np.uint8));q.w=sh.shape[1];q.base=b;return q
def put(c,s,y,a=1,x=None):  # baseline y, centred
    c.set_source_surface(s,round((W-s.w)/2 if x is None else x),round(y-s.base));c.paint_with_alpha(a)
def orb(R,core,rim,hi=.9,glow=.55,pad=2.4):
    n=int(R*pad);y,x=np.mgrid[-n:n,-n:n].astype(np.float32);r=np.hypot(x,y)/R
    al=np.clip((1-r)*R+.5,0,1);v=.66+.30*np.clip(-(x*.45+y*.8)/R,-1,1)
    h=np.exp(-((x/R+.33)**2+(y/R+.42)**2)/.045)*hi;rr=np.exp(-((r-.965)/.035)**2)
    g=np.exp(-np.clip(r-1,0,9)*3.2)*glow*.45*np.clip((pad-r)/(pad-1),0,1)
    o=np.zeros(r.shape+(4,),np.float32)
    for i in range(3):
        k,m=core[2-i],rim[2-i];o[...,i]=np.clip(k*v+m*rr*.85+m*h,0,255)*al+m*g*(1-al)
    o[...,3]=al*255;return surf(np.clip(o,0,255).astype(np.uint8)),n
def pasteorb(c,o,x,y,a=1):
    s,n=o;c.set_source_surface(s,x-n,y-n);c.paint_with_alpha(a)
def background(base,glow,gy=620,top=None):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);g=np.exp(-(((x-540)/520)**2+((y-gy)/620)**2))
    o=np.zeros((H,W,4),np.float32);rng=np.random.default_rng(1)
    for i in range(3):
        o[...,i]=base[2-i]+glow[2-i]*g
        if top:o[...,i]+=top[2-i]*np.exp(-((x-540)/600)**2)*np.exp(-y/520)
    o[...,:3]+=rng.normal(0,1.3,(H,W,3));o[...,3]=255;return np.clip(o,0,255).astype(np.uint8)
def render(name,ep,ko,en,lines,nxt,bg,draw,stills=None):
    BE=(222,212,190);hd=text(f'인생역학  /  {ep}',SER,31,BE,8);me=text('MECHANICS OF LIFE',LS,22,(196,206,220),4.2)
    lb=rich(f'{ko}   ·   [[{en}]]',SAN,30,(200,172,120),(255,214,140));nx=text(nxt,SAN,28,(208,178,122))
    ks=next((z for z in range(72,60,-2) if all(ImageFont.truetype(SER[0],z,index=SER[1]).getlength(k.replace('[[','').replace(']]',''))<=860 for _,_,k,_ in lines)),60)  # 한글 자막: 가장 긴 줄이 폭 860 안에 드는 크기, 60~72(오른쪽 쇼츠 버튼을 피함)
    L=[(a,b,rich(k,SER,ks,(246,242,232)),rich(e,LI,56,(206,222,240))) for a,b,k,e in lines]
    fr=np.zeros((H,W,4),np.uint8);S=C.ImageSurface.create_for_data(fr,C.FORMAT_RGB24,W,H,W*4);S._keep=fr
    if not stills:
        ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 {name}_t.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(900):
        t=n/FPS;want=not stills or n in stills
        if want:fr[:]=bg
        c=C.Context(S);draw(c,fr,S,t,n,want)
        if not want:continue
        put(c,hd,198);put(c,me,251);put(c,lb,1219)
        c.set_source_rgb(.8,.7,.48);c.rectangle(509,1262,62,2);c.fill()
        for a,b,k,e in L:
            if a<=t<b:
                o=1 if a==0 else ease((t-a)/.4)
                if b<30:o*=ease((b-t)/.22)
                put(c,k,1376,o);put(c,e,1459,o)
        if t>27:put(c,nx,1560,ease((t-27)/.8)*.95)
        S.flush()
        if stills:cv2.imwrite(f'{name}_{n:03d}.jpg',fr[...,:3])
        else:ff.stdin.write(fr.tobytes())
    if not stills:
        ff.stdin.close();assert ff.wait()==0;os.rename(name+'_t.mp4',name+'.mp4')
