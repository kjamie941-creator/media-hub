# EP.26 과냉각 | 사용: python3 ep26.py [정지화면 프레임,쉼표] / python3 ep26.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
import ctypes,hashlib,tempfile
LINES=[('영하인데 왜 얼지 않았을까요?','Below zero. Why isn’t it ice?'),('깨끗한 물은 조용히 식히면','Cool clean water quietly enough,'),('영하에서도 물로 남곤 합니다.','and it can stay liquid below zero.'),('이것을 [[과냉각]]이라 부릅니다.','This is called [[supercooling]].'),('얼음 한 알이 닿으면, 곧 업니다.','One grain of ice, and it freezes.'),('종일 괜찮은 척하고 온 저녁,','I had been fine all day, I said.'),('네가 귤을 하나 까 주었습니다.','You peeled me a tangerine.'),('그제야 눈물이 났습니다.','And only then, I cried.'),('나는 언제부터 영하였을까요?','How long had I been below zero?')]
TS=[0,2.8,5.4,8.2,11.2,14.4,17.2,20.4,23.6,30]
XL,XR,YS,YB=280,800,470,1010                 # 물: 왼쪽, 오른쪽, 수면, 바닥
TC,DUR=11.75,2.9                             # 얼음이 닿는 때, 퍼지는 시간
NX,NY=(XR-XL)*3//4,(YB-YS)*3//4              # 계산 격자
SRC=r'''
#include <math.h>
#include <stdlib.h>
// 고바야시(1993) 상장 모형: 과냉각된 액체 속에서 얼음 가지가 자란다. A=각 자리가 어는 시각, 돌려주는 값=걸린 단계
int grow(int nx,int ny,int ns,double K,double th0,float*A){
 int n=nx*ny;double*p=calloc(n,8),*q=calloc(n,8),*T=calloc(n,8),*T2=calloc(n,8),*e=calloc(n,8),*d=calloc(n,8),*gx=calloc(n,8),*gy=calloc(n,8);
 double h=.03,dt=1.5e-4,tau=3e-4,al=.9,ga=10,eb=.01,de=.035;unsigned s=7;
 for(int i=0;i<n;i++)A[i]=1e9;
 for(int y=0;y<5;y++)for(int x=-4;x<=4;x++)if(x*x+y*y<18)p[y*nx+nx/2+x]=1;
 int k,end=0;for(k=0;k<ns;k++){
  #define X(a) ((a)<0?0:(a)>=nx?nx-1:(a))
  #define Y(a) ((a)<0?0:(a)>=ny?ny-1:(a))
  for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){int i=y*nx+x;gx[i]=(p[y*nx+X(x+1)]-p[y*nx+X(x-1)])/(2*h);gy[i]=(p[Y(y+1)*nx+x]-p[Y(y-1)*nx+x])/(2*h);
   if(gx[i]*gx[i]+gy[i]*gy[i]>1e-6){double t=atan2(gy[i],gx[i]);e[i]=eb*(1+de*cos(6*(t-th0)));d[i]=-eb*6*de*sin(6*(t-th0));}else{e[i]=eb;d[i]=0;}}
  int bot=0;
  for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){int i=y*nx+x,l=y*nx+X(x-1),r=y*nx+X(x+1),u=Y(y-1)*nx+x,w=Y(y+1)*nx+x;
   double t1=(e[w]*d[w]*gx[w]-e[u]*d[u]*gx[u])/(2*h),t2=-(e[r]*d[r]*gy[r]-e[l]*d[l]*gy[l])/(2*h);
   double lap=(p[l]+p[r]+p[u]+p[w]-4*p[i])/(h*h),e2x=(e[r]*e[r]-e[l]*e[l])/(2*h),e2y=(e[w]*e[w]-e[u]*e[u])/(2*h);
   double m=al/3.14159265*atan(ga*(1-T[i]));s=s*1103515245u+12345u;double rn=((s>>16)&32767)/32768.-.5;
   double f=p[i]*(1-p[i])*(p[i]-.5+m+.02*rn);
   double dp=(t1+t2+e[i]*e[i]*lap+e2x*gx[i]+e2y*gy[i]+f)/tau*dt;q[i]=p[i]+dp;
   double lt=(T[l]+T[r]+T[u]+T[w]-4*T[i])/(h*h);T2[i]=T[i]+dt*lt+K*dp;
   if(q[i]>.5&&A[i]>1e8)A[i]=k;if(y>ny-8&&q[i]>.5&&!bot)bot=1;}
  double*z=p;p=q;q=z;z=T;T=T2;T2=z;
  if(bot&&!end)end=k+k*3/10;if(end&&k>=end)break;}
 return k;}
'''
def ice():
    k=hashlib.md5((SRC+str((NX,NY))).encode()).hexdigest()[:8];b=os.path.join(tempfile.gettempdir(),'ep26_'+k)
    if not os.path.exists(b+'.npy'):
        subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-xc','-','-o',b+'.so','-lm'],input=SRC.encode(),check=True)
        A=np.zeros((NY,NX),np.float32);D=ctypes.c_double;I=ctypes.c_int;m=ctypes.CDLL(b+'.so').grow(I(NX),I(NY),I(60000),D(1.6),D(math.pi/2),A.ctypes.data_as(ctypes.c_void_p))
        A=np.where(A<1e8,A/m,9);print('단계',m,'언 비율 %.2f'%(A<2).mean());np.save(b+'.npy',A)
    return np.load(b+'.npy')
def temp(t):    # 식다가, 얼음이 닿으면 얼면서 나온 열로 0도로 되돌아간다
    a=-2-4*ease(t/8.2);return a*(1-ease((t-TC)/DUR))
def draw_all(st):
    A=ice();w,h=XR-XL,YB-YS
    M=cv2.resize((A<2).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);M=np.clip((cv2.GaussianBlur(M,(0,0),.8)-.35)/.3,0,1)
    A1=np.where(A<2,A,0);k=cv2.dilate(A1,np.ones((5,5)));A1=np.where(A<2,A,k);AT=cv2.resize(A1.astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR)
    hg=cv2.GaussianBlur(np.minimum(cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5),7),(0,0),1.2)
    gx,gy=cv2.Sobel(hg,cv2.CV_32F,1,0),cv2.Sobel(hg,cv2.CV_32F,0,1);lit=np.clip(.80-.050*gx-.075*gy,.46,1.15)
    ICE=np.stack([np.clip(lit*q,0,1)*255 for q in(1.0,.95,.86)],2)      # BGR
    amb=orb(74,(222,120,28),(255,190,92),glow=.9,pad=3);grain=orb(9,(200,225,250),(255,255,255),glow=1.4,pad=4)
    num=[text(('−' if v else '')+f'{v/10:.1f}℃',SAN,48,(206,226,250)) for v in range(0,61)];zero=text('0℃',SAN,26,(255,206,122));NW=max(q.w for q in num)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    inset=lambda y:46*(y-YS)/(YB-YS)                                     # 아래로 조금 좁아지는 컵
    side=np.minimum(xx-inset(yy+YS),w-inset(yy+YS)-xx);cor=70.;dy=yy-(h-cor);ds=side-cor
    CUP=np.where((dy>0)&(ds<0),cor-np.hypot(np.minimum(ds,0),np.maximum(dy,0)),np.minimum(side,h-yy));CUP=np.clip(CUP,0,1)
    def cup(c,y0,o=0):
        i0=inset(y0);ib=46;r=70+o;c.new_path();c.move_to(XL+i0-o,y0);c.line_to(XL+ib-6-o,YB-70);c.curve_to(XL+ib-o,YB-20+o,XL+ib+30,YB+o,XL+ib+72,YB+o);c.line_to(XR-ib-72,YB+o);c.curve_to(XR-ib-30,YB+o,XR-ib+o,YB-20+o,XR-ib+6+o,YB-70);c.line_to(XR-i0+o,y0)
    def draw(c,fr,S,t,n,want):
        if not want:return
        T=temp(t);u=(t-TC)/DUR;fz=ease(u);near=ease((t-14.8)/1.8);cry=ease((t-20.2)/2.2)
        # 식탁
        c.save();c.translate(540,YB+30);c.scale(1,.10);g=C.RadialGradient(0,0,20,0,0,560);g.add_color_stop_rgba(0,.50,.36,.30,.55);g.add_color_stop_rgba(1,.3,.2,.2,0);c.set_source(g);c.new_path();c.arc(0,0,560,0,7);c.fill();c.restore()
        # 물
        c.save();cup(c,YS);c.close_path();g=C.LinearGradient(0,YS,0,YB);g.add_color_stop_rgba(0,.16,.42,.66,.62);g.add_color_stop_rgba(1,.05,.17,.36,.80);c.set_source(g);c.fill()
        cup(c,YS);c.close_path();c.clip();c.set_operator(C.OPERATOR_ADD)
        for i in range(6):
            x=XL+60+i*88+26*math.sin(t*.4+i*2);g=C.LinearGradient(0,YS,0,YB);g.add_color_stop_rgba(0,.3,.6,.85,.06);g.add_color_stop_rgba(1,.1,.3,.6,0);c.set_source(g);c.move_to(x,YS);c.line_to(x+34,YS);c.line_to(x+6,YB);c.line_to(x-50,YB);c.close_path();c.fill()
        if near>0:   # 곁에 온 온기가 비친다
            g=C.RadialGradient(XR+20,YB-60,20,XR+20,YB-60,420);g.add_color_stop_rgba(0,1,.50,.16,.55*near);g.add_color_stop_rgba(1,.7,.25,.05,0);c.set_source(g);c.paint()
        c.restore()
        # 얼음 가지
        if u>0:
            S.flush();f=min(1.15,u*1.02)*(1 if u<1.13 else 9);al=np.clip((f-AT)/.018,0,1)*M*CUP;fr_=np.exp(-((f-AT-.02)/.025)**2)*M*CUP if u<1.2 else 0
            tint=np.array([1-.40*near,1-.22*near,1.0],np.float32);wt=np.clip((xx+yy*.25)/w,0,1)[...,None]
            col=ICE*(1-wt*(1-tint));sh=.92+.08*np.sin(xx/60+yy/90-t*1.2)
            R_=fr[YS:YB,XL:XR,:3].astype(np.float32);a3=(al*.93)[...,None];R_=R_*(1-a3)+col*sh[...,None]*a3
            if u<1.2:R_+=(fr_*150)[...,None]
            fr[YS:YB,XL:XR,:3]=np.clip(R_,0,255).astype(np.uint8);S.mark_dirty()
        # 수면과 잔
        rp=max(0,t-TC);amp=5*math.exp(-rp*4)*(t>TC)*(1-fz)
        xs=np.linspace(XL+1,XR-1,90);ys=YS+(1.6*(1-fz))*np.sin(xs/70+t*1.1)+amp*np.cos((xs-540)/26-rp*14)
        for lw,al in((14,.14),(4,.95)):
            c.new_path();c.move_to(xs[0],ys[0]);[c.line_to(a,b) for a,b in zip(xs[1:],ys[1:])];c.set_source_rgba(.70,.90,1,al);c.set_line_width(lw);c.stroke()
        YR=360;c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
        for lw,al,o in((16,.13,9),(3.2,.85,14),(1.8,.45,2)):cup(c,YR,o);c.set_source_rgba(.80,.90,1,al);c.set_line_width(lw);c.stroke()
        c.save();c.translate(540,YR);c.scale(1,.055);c.new_path();c.arc(0,0,(XR-XL)/2-inset(YR)+14,0,7);c.restore();c.set_source_rgba(.85,.93,1,.75);c.set_line_width(3);c.stroke()
        g=C.LinearGradient(XL,0,XL+70,0);g.add_color_stop_rgba(0,1,1,1,0);g.add_color_stop_rgba(.5,1,1,1,.15);g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.move_to(XL+18,400);c.line_to(XL+52,400);c.line_to(XL+84,930);c.line_to(XL+56,930);c.close_path();c.fill()
        # 온도계(잔 왼쪽)
        tx=128;y0=560;px=52;yb=930;tn=ease((T+6)/6)**3
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(.70,.80,.95,.95);c.set_line_width(30);c.move_to(tx,440);c.line_to(tx,yb);c.stroke();c.set_source_rgb(.05,.07,.13);c.set_line_width(24);c.move_to(tx,440);c.line_to(tx,yb);c.stroke()
        cl=(.45+.55*tn,.76-.06*tn,1-.68*tn);c.set_source_rgb(*cl);c.set_line_width(12);c.move_to(tx,y0-T*px);c.line_to(tx,yb+10);c.stroke();c.new_path();c.arc(tx,yb+18,30,0,7);c.fill();c.set_source_rgba(1,1,1,.5);c.new_path();c.arc(tx-9,yb+8,7,0,7);c.fill()
        for i in range(-2,7):
            c.set_source_rgba(*((1,.78,.42,1) if i==0 else (.75,.85,1,.6)));c.rectangle(tx+20,y0+i*px-1.5,34 if i==0 else 14,3 if i else 5);c.fill()
        put(c,zero,y0+9,1,x=tx+54);v=num[int(round(-T*10))];put(c,v,390,1,x=tx-v.w/2)
        # 얼음 한 알
        if 10.9<t<TC+.5:
            s=t-11.05;gy=max(290,min(YS,300+.5*690*max(0,s)**2));pasteorb(c,grain,540,gy if t<TC else YS,ease((t-10.9)/.2)*(1-ease((t-TC-.1)/.4)))
        # 귤 같은 주황 공, 떼어 준 한 조각
        if near>0:
            x=930+150*(1-near);y=YB+14-74;pasteorb(c,amb,x,y,near);sl=ease((t-17.4)/1.5)
            if sl>0:
                X=x-20+(818-x+20)*sl;Y=y-30+(YB-6-y+30)*sl-60*math.sin(math.pi*sl);c.save();c.translate(X,Y);c.rotate(-.35+.35*sl);c.new_path();c.move_to(-40,-10);c.curve_to(-30,26,30,26,40,-10);c.curve_to(18,-2,-18,-2,-40,-10);c.close_path()
                g=C.LinearGradient(0,-12,0,20);g.add_color_stop_rgb(0,1,.80,.42);g.add_color_stop_rgb(1,.93,.48,.12);c.set_source(g);c.fill_preserve();c.set_source_rgba(1,.93,.76,.9*sl);c.set_line_width(2.5);c.stroke();c.restore()
        # 차가운 잔 겉에 맺혀 흐르는 물방울
        if cry>0:
            for x0,ys0,ln,dl,r in((622,590,330,0,19),(452,550,250,1.5,14)):
                q=ease((t-20.3-dl)/.5);m=ease((t-20.9-dl)/3.4)
                if q<=0:continue
                yy0=ys0+ln*m;g=C.LinearGradient(0,ys0,0,yy0);g.add_color_stop_rgba(0,.02,.10,.22,0);g.add_color_stop_rgba(1,.02,.10,.22,.60);c.set_source(g);c.set_line_width(r*1.1);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x0,ys0);c.line_to(x0,yy0);c.stroke()
                c.new_path();c.move_to(x0,yy0-r*2.1);c.curve_to(x0+r*.5,yy0-r,x0+r,yy0-r*.4,x0+r,yy0+r*.2);c.arc(x0,yy0+r*.2,r,0,math.pi);c.curve_to(x0-r,yy0-r*.4,x0-r*.5,yy0-r,x0,yy0-r*2.1);c.close_path()
                g=C.RadialGradient(x0-r*.3,yy0-r*.2,1,x0,yy0,r*1.4);g.add_color_stop_rgba(0,1,1,1,q);g.add_color_stop_rgba(.45,.35,.62,.86,q);g.add_color_stop_rgba(1,.08,.24,.46,q);c.set_source(g);c.fill_preserve();c.set_source_rgba(1,1,1,.8*q);c.set_line_width(1.6);c.stroke()
    render('ep26','26','열역학','과냉각  SUPERCOOLING',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((9,7,11),(30,17,17),690),draw,st)
def music():   # 올림바단조 → 라장조. 얼음이 퍼지는 동안 잘고 높은 소리
    from music import make,N,sr
    rs=np.random.default_rng(26);L=np.zeros(N+sr);Q=L.copy();tt=np.arange(sr)/sr
    for _ in range(46):
        t=TC+DUR*rs.random()**.8;f=440*2**((rs.choice([90,93,95,97,100,102])-69)/12);w=np.sin(6.2832*f*tt)*np.exp(-tt*rs.uniform(9,20))*np.minimum(1,tt/.002)*.013;k=int(t*sr);p=rs.random();L[k:k+sr]+=w*(1-p);Q[k:k+sr]+=w*p
    make('ep26',[(42,57,61,66),(47,54,59,62),(38,57,61,66),(37,56,59,64),(38,57,62,66),(38,54,57,64)],[(.1,73),(2.9,69),(5.5,66),(6.9,68),(8.3,69),(11.3,80),(TC,85),(14.5,73),(15.9,71),(17.3,74),(18.9,76),(20.5,78),(22.1,73),(23.7,69),(25.5,71),(27.4,66)],(L[:N],Q[:N]))
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
