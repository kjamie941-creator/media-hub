# EP.20 응력집중 | 사용: python3 ep20.py [정지화면 프레임,쉼표] / python3 ep20.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('금 끝에 왜 구멍을 뚫을까요?','Why drill a hole where a crack ends?'),('당기는 힘은 금을 돌아서','The pull has to go around the crack,'),('뾰족한 끝에 한꺼번에 몰립니다.','and it crowds at the sharp tip.'),('이 [[응력집중]]이 금을 키웁니다.','This [[stress concentration]] feeds it.'),('끝이 둥글면 힘이 덜 몰리죠.','Round the tip, and it crowds less.'),('말이 점점 날카로워지던 밤,','The night our words kept sharpening,'),('너는 하던 말을 멈추고 일어나','you stopped, stood up,'),('물 두 잔을 떠 왔습니다.','and came back with two glasses of water.'),('그 짧은 틈은 무엇을 멈췄을까요?','What did that small pause stop?')]
TS=[0,2.8,5.4,8.4,11.4,14.4,17.2,20.4,23.6,30]
X0,YC,PW,PH=0,705,1080,335      # 넓은 판의 일부(계산은 위아래 900px까지): 금 높이, 보이는 너비, 판 반높이(px)
HE=2.5;NX,NY,NV=int(PW/HE),360,int(PH/HE);RH=56
def solve(a,r):   # 평면응력 유한요소(위 절반, y=0 대칭): 양옆도 대칭(넓은 판 속의 금이라 휘지 않음), 왼쪽에서 a 까지 금, 끝에 반지름 r 구멍
    import scipy.sparse as sp,scipy.sparse.linalg as sl
    nu=.3;D=np.array([[1,nu,0],[nu,1,0],[0,0,(1-nu)/2]])/(1-nu*nu);g=1/math.sqrt(3);K0=np.zeros((8,8))
    def Bm(s,t):
        dx=np.array([-(1-t),1-t,1+t,-(1+t)])/2;dy=np.array([-(1-s),-(1+s),1+s,1-s])/2;B=np.zeros((3,8));B[0,::2]=dx;B[1,1::2]=dy;B[2,::2]=dy;B[2,1::2]=dx;return B
    for s in(-g,g):
        for t in(-g,g):K0+=Bm(s,t).T@D@Bm(s,t)/4
    ix,iy=np.meshgrid(np.arange(NX),np.arange(NY));n0=(iy*(NX+1)+ix).ravel();en=np.stack([n0,n0+1,n0+NX+2,n0+NX+1],1)
    cx,cy=(ix+.5)*HE,(iy+.5)*HE;rho=np.clip((np.hypot(cx-a,cy)-r)/HE+.5,1e-5,1).ravel() if r>0 else np.ones(NX*NY)
    ed=np.stack([2*en,2*en+1],2).reshape(-1,8);I=np.repeat(ed,8,1).ravel();J=np.tile(ed,(1,8)).ravel()
    nd=2*(NX+1)*(NY+1);K=sp.csc_matrix(((rho[:,None]*K0.ravel()).ravel(),(I,J)),(nd,nd));f=np.zeros(nd)
    top=NY*(NX+1)+np.arange(NX+1);f[2*top+1]=1;f[2*top[[0,-1]]+1]=.5
    xs=np.arange(NX+1)*HE;fx=np.concatenate([2*np.nonzero(xs>=a-1e-6)[0]+1,2*np.arange(NY+1)*(NX+1),2*(np.arange(NY+1)*(NX+1)+NX)]);fr=np.setdiff1d(np.arange(nd),fx)
    u=np.zeros(nd);u[fr]=sl.spsolve(K[fr][:,fr],f[fr],permc_spec='MMD_AT_PLUS_A')
    s=(u[ed]@(D@Bm(0,0)).T)*rho[:,None];syy=s[:,1].reshape(NY,NX);sxy=s[:,2].reshape(NY,NX)
    F=np.cumsum(syy,1)-.5*syy;tot=syy.sum(1)/NX;assert abs(tot[5:]-1).max()<.03,(tot.min(),tot.max())   # 어느 높이에서나 전달되는 힘은 같다
    return np.stack([F*HE,np.hypot(syy,sxy)])[:,:NV].astype(np.float32),u[1:2*(NX+1):2].astype(np.float32)
AS=list(range(200,525,10));HO=[(400,RH)]+[(q,r) for q in(430,520) for r in(14,28,42,RH)]
def fields():
    fn='ep20_fem.npz'
    if not os.path.exists(fn):
        from multiprocessing import Pool
        jobs=[(a,0) for a in AS]+HO
        with Pool(2) as p:o=p.starmap(solve,jobs)
        np.savez(fn,f=np.stack([q[0] for q in o]),u=np.stack([q[1] for q in o]))
    z=np.load(fn);return z['f'],z['u']
def state(t):     # 금 길이, 구멍 반지름: 금은 자라기만 하고 구멍은 한 번만 생긴다
    a=240+60*ease((t-.2)/2.4)+20*ease((t-3)/5)+40*ease((t-8.6)/2.4)+70*sum(ease((t-14.5-b)/.5)*w for b,w in((.1,.22),(.8,.2),(1.45,.3),(2.1,.28)))
    return a,RH*ease((t-20.5)/1.1)
def draw_all(st):
    FF,UU=fields();NA=len(AS);oA=orb(44,(206,118,34),(255,190,96),glow=.9);oB=orb(44,(70,120,192),(160,206,255),glow=.8)
    UM=UU[AS.index(400)].max()
    def mix(a,r):
        if r<.5:
            k=min(NA-1.001,max(0,(a-200)/10));i=int(k);w=k-i;return FF[i]*(1-w)+FF[i+1]*w,UU[i]*(1-w)+UU[i+1]*w
        if a==400:return FF[NA],UU[NA]
        b=NA+1+(4 if a>500 else 0);i0=AS.index(430) if a<500 else AS.index(520);sq=[i0]+[b+j for j in range(4)];k=min(3.999,r/14);i=int(k);w=k-i
        return FF[sq[i]]*(1-w)+FF[sq[i+1]]*w,UU[sq[i]]*(1-w)+UU[sq[i+1]]*w
    yy,xx=np.mgrid[0:2*PH,0:PW].astype(np.float32);ya=np.abs(yy+.5-PH);DL=PW/30.
    ed=np.clip(np.minimum(yy,2*PH-1-yy)/70,0,1)*(.30+.70*np.clip(np.minimum(xx,PW-1-xx)/150,0,1))
    CK=np.array([0,.6,1,1.7,3.2,8,16]);CB=[np.array(q,np.float32) for q in((90,150,205,235,130,60,200),(36,80,130,195,205,150,235),(16,36,70,130,245,255,255))]
    lut=lambda T:np.stack([np.interp(T,CK,q) for q in CB],2).astype(np.float32)
    def layer(a,r,t):
        (F,T),u=mix(a,r)
        F=cv2.resize(F,(PW,PH),interpolation=cv2.INTER_CUBIC);T=cv2.resize(T,(PW,PH),interpolation=cv2.INTER_LINEAR)
        F=np.vstack([F[::-1],F]);T=np.vstack([T[::-1],T]);T=np.maximum(T,1e-3)
        d=np.abs((F/DL)%1-.5)*DL/T;wd=np.minimum(1.8,.2*DL/T);ln=np.exp(-(d/wd)**2)+.22*np.exp(-(d/(3.5*wd))**2)
        v=np.clip((T-.12)/.35,0,1);sh=.82+.18*np.sin(ya/26-t*2.6)
        q=(np.interp(T,CK,[0,.015,.03,.06,.12,.22,.8])).astype(np.float32)
        im=lut(T)*((ln*v*sh)*.95+q+.028)[...,None]
        if r>0:im*=np.clip(np.hypot(xx-a,yy+.5-PH)-r,0,1)[...,None]
        return im,u
    def crack(c,a,r,u,al):
        n=max(3,int(a/HE)+1);X=X0+np.arange(n)*HE;U=u[:n]*17/UM;U[-1]=0 if r<1 else U[-1]
        c.push_group();c.new_path();c.move_to(X0-3,YC-U[0])
        for x,q in zip(X,U):c.line_to(x,YC-q)
        for x,q in zip(X[::-1],U[::-1]):c.line_to(x,YC+q)
        c.line_to(X0-3,YC+U[0]);c.close_path();c.set_source_rgb(.012,.02,.04);c.fill_preserve();c.set_source_rgba(.72,.84,1,.75);c.set_line_width(2);c.stroke()
        if r>1:
            c.new_path();c.arc(X0+a,YC,r,0,7);c.set_source_rgb(.012,.02,.04);c.fill_preserve();c.set_source_rgba(1,.86,.62,.95);c.set_line_width(3.5);c.stroke()
            m=np.nonzero(np.arange(n)*HE<a-r+3)[0];h=max(1.2,float(U[m[-1]])) if len(m) else 1.5;c.set_source_rgb(.012,.02,.04);c.rectangle(X0+a-r-4,YC-h+1,8,2*h-2);c.fill()
        c.pop_group_to_source();c.paint_with_alpha(al)
    def draw(c,fr,S,t,n,want):
        if not want:return
        a,r=state(t);im,u=layer(a,r,t);w=0;old=None
        for tc,lo in():       # 장면 바꿈은 겹쳐 넘긴다
            if lo<=t<tc+.35:
                w=ease((t-lo)/(tc+.35-lo));pa,pr=state(lo);na,nr=state(tc+.35);i1,u1=layer(pa,pr,t);i2,u2=layer(na,nr,t);im=i1*(1-w)+i2*w;old=((pa,pr,u1),(na,nr,u2))
        im*=ed[...,None];S.flush();y0=YC-PH;R=fr[y0:y0+2*PH,X0:X0+PW,:3]
        gl=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(PW//4,2*PH//4),interpolation=cv2.INTER_AREA),(0,0),4),(PW,2*PH))
        R[:]=np.clip(R+im+.45*gl,0,255).astype(np.uint8);S.mark_dirty()
        for i in range(6):                          # 위아래로 고르게 당기는 힘
            x=X0+PW*(i+.5)/6;k=3*math.sin(t*2.2)
            for sg in(-1,1):
                b=YC+sg*(PH+10);e=YC+sg*(PH+54+k);c.set_source_rgba(.62,.80,1,.9);c.set_line_width(5);c.move_to(x,b);c.line_to(x,e-sg*18);c.stroke();c.move_to(x,e);c.line_to(x-11,e-sg*20);c.line_to(x+11,e-sg*20);c.close_path();c.fill()
        if old:crack(c,*old[0],1-w);crack(c,*old[1],w)
        else:crack(c,a,r,u,1)
        fl=1-min(1,r/20)   # 뾰족한 끝에서만 치솟는 응력
        if fl>0:
            x=X0+a;k=fl*(.8+.2*math.sin(t*7))*(.7+.15*ease((t-5.4)/.6)+.15*ease((t-14.6)/2.6));c.set_operator(C.OPERATOR_ADD)
            for R0,co,al in((120,(1,.30,.08),.55),(38,(1,.72,.40),.95)):
                g=C.RadialGradient(x+4,YC,0,x+4,YC,R0);g.add_color_stop_rgba(0,*co,al*k);g.add_color_stop_rgba(.4,*co,al*k*.35);g.add_color_stop_rgba(1,*co,0);c.set_source(g);c.new_path();c.arc(x+4,YC,R0,0,7);c.fill()
            c.set_operator(C.OPERATOR_OVER)
        q=ease((t-11.5)/.7)*(1-ease((t-13.8)/.6))
        if q>0:                                     # 끝을 둥글게 한다면: 점선으로만 미리 보인다
            c.new_path();c.arc(X0+a,YC,RH,0,7);c.set_source_rgba(1,.86,.62,.95*q);c.set_line_width(4);c.set_dash([14,10],t*14);c.stroke();c.set_dash([])
        z=ease((t-14.5)/.7)
        if z>0:
            if r>2:                                 # 물 한 잔을 위에서 본 듯한 구멍
                cx,q=X0+a,ease((t-21.2)/1.2);g=C.RadialGradient(cx-8,YC-10,2,cx,YC,r);g.add_color_stop_rgba(0,.62,.88,1,.95*q);g.add_color_stop_rgba(.7,.20,.50,.78,.85*q);g.add_color_stop_rgba(1,.10,.28,.52,.8*q);c.set_source(g);c.new_path();c.arc(cx,YC,r-2,0,7);c.fill()
                for j in range(2):
                    f=((t*.42+j*.5)%1);c.set_source_rgba(.9,.98,1,.6*q*(1-f)*min(1,f*5));c.set_line_width(2);c.new_path();c.arc(cx,YC,2+f*(r-5),0,7);c.stroke()
                g=C.RadialGradient(cx,YC,r,cx,YC,r+95);k=q*(.30+.08*math.sin(t*1.6));g.add_color_stop_rgba(0,1,.66,.28,k);g.add_color_stop_rgba(1,.8,.3,.1,0);c.set_operator(C.OPERATOR_ADD);c.set_source(g);c.new_path();c.arc(cx,YC,r+95,0,7);c.arc_negative(cx,YC,r,7,0);c.fill();c.set_operator(C.OPERATOR_OVER)
            gap=100+48*ease((t-14.6)/2.6)-22*ease((t-24)/2.5);go=ease((t-17.5)/2.6)*(1-ease((t-22)/1.9))
            pasteorb(c,oB,X0+190,YC+gap,z);pasteorb(c,oA,X0+190+(430-190)*go,YC-gap-10*math.sin(go*math.pi),z)
    render('ep20','20','재료역학','응력집중  STRESS CONCENTRATION',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  점점 빨라진 한 해',background((3,10,18),(8,24,38),700),draw,st)
def music():   # C 단조 → Eb
    from music import make
    make('ep20',[(36,55,60,63),(44,56,60,63),(41,56,60,65),(43,55,59,62),(39,55,58,63),(36,55,60,67)],[(.1,75),(1.4,74),(2.9,72),(5.5,68),(7.0,67),(8.5,77),(9.6,75),(11.5,72),(14.5,74),(15.3,75),(16.1,77),(17.3,79),(20.5,70),(21.8,75),(23.7,74),(25.5,72),(27.3,79)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
