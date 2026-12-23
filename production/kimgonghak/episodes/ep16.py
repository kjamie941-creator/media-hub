# EP.16 아치 | 사용: python3 ep16.py [정지화면 프레임,쉼표] / python3 ep16.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('기대는 건 약한 걸까요?','Is it weak to lean?'),('돌 하나는 허공에 못 머물지만','One stone can’t stay in the air.'),('양쪽에서 서로 기대어 밀면','But lean stones in from both sides,'),('무게가 곡선을 타고 내려갑니다.','and the weight runs down the curve.'),('그렇게 [[아치]]는 서 있습니다.','And so the [[arch]] stands.'),('늦은 밤, 버스 맨 뒷자리에서','Late one night, back of the bus,'),('우리는 어깨를 맞대고 졸았습니다.','we dozed off, shoulder to shoulder,'),('내릴 곳을 지난 줄도 모르고.','and rode right past our stop.'),('누가 누구에게 기댔던 걸까요?','Which of us was leaning?')]
TS=[0,2.8,5.4,8.2,11.2,14.4,17.2,20.6,23.8,30]
CX,CY,RI,RO,NS=540,1020,292,424,11
def thrust(P):   # 자중(각도에 비례)+꼭대기 하중 P 의 압력선: 반경 r(phi)
    ph=np.linspace(0,math.pi/2,90);Rm=(RI+RO)/2;w=1.;r0,rs=404.,372.
    m=w*Rm*(1-np.cos(ph));V=P/2+w*ph;Hh=(rs*V[-1]-m[-1])/r0
    r=(r0+m/Hh)/(np.cos(ph)+V*np.sin(ph)/Hh)
    assert r.min()>RI+4 and r.max()<RO-4,(P,r.min(),r.max());return ph,r
def draw_all(st):
    rs=np.random.default_rng(16);dth=math.pi/NS
    tone=rs.uniform(-.06,.06,NS);sp=[(rs.uniform(.04,.96,70),rs.uniform(.04,.96,70),rs.uniform(-1,1,70)) for _ in range(NS)]
    ball=orb(46,(196,112,30),(255,182,84),glow=.8);dot=orb(7,(255,170,80),(255,214,140),hi=0,glow=2.2,pad=3.4)
    bk=[(rs.uniform(0,1500),rs.uniform(330,800),rs.uniform(16,44),rs.uniform(150,330),rs.integers(0,3)) for _ in range(15)]
    bl=[orb(30,cl,cl,hi=0,glow=.5,pad=2.2) for cl in((214,140,60),(90,130,190),(180,90,60))]
    def stone(c,i,dx,dy,rot,al,warm):
        if al<=0:return
        a0=math.pi+i*dth+.0045;a1=a0+dth-.009;am=(a0+a1)/2;mx,my=CX+358*math.cos(am),CY+358*math.sin(am)
        c.push_group();c.translate(mx+dx,my+dy);c.rotate(rot);c.translate(-mx,-my)
        def path():
            c.new_path();c.arc(CX,CY,RO,a0,a1);c.arc_negative(CX,CY,RI,a1,a0);c.close_path()
        g=C.LinearGradient(CX-300,CY-460,CX+300,CY);k=1+tone[i]*1.6
        for p,v in((0,.74),(.45,.50),(1,.33)):g.add_color_stop_rgb(p,min(1,v*k*(.86+.22*warm)),v*k*(.94-.02*warm),v*k*(1.10-.34*warm))
        path();c.set_source(g);c.fill();c.save();path();c.clip()
        for u,v,s in zip(*sp[i]):
            a=a0+u*(a1-a0);r=RI+v*(RO-RI);c.set_source_rgba(*((1,1,1) if s>0 else (0,0,0)),.05+.13*abs(s));c.arc(CX+r*math.cos(a),CY+r*math.sin(a),1.2+2.2*abs(s),0,7);c.fill()
        c.restore();path();c.set_source_rgba(.90,.95,1,.62);c.set_line_width(2.2);c.stroke()
        c.pop_group_to_source();c.paint_with_alpha(al)
    def slab(c,fx,ang,side,xc,col,al):   # 발(fx)에서 ang 만큼 기운 기둥, 접촉면 x=xc
        Ln,w=600,60;c.save();c.new_path()
        if side<0:c.rectangle(0,250,xc,CY-250)
        else:c.rectangle(xc,250,W-xc,CY-250)
        c.clip();c.translate(fx,CY);c.rotate(-side*ang)
        g=C.LinearGradient(-w,0,w,0)
        for p,v in((0,.52),(.28,.98),(.65,.74),(1,.44)):g.add_color_stop_rgba(p,*(q*v for q in col),al)
        def path():
            r=46;c.new_path();c.move_to(-w,60);c.line_to(-w,-Ln+r);c.arc(-w+r,-Ln+r,r,math.pi,1.5*math.pi);c.line_to(w-r,-Ln);c.arc(w-r,-Ln+r,r,-math.pi/2,0);c.line_to(w,60);c.close_path()
        path();c.set_source(g);c.fill();path();c.set_source_rgba(1,.88,.66,.75*al);c.set_line_width(2.4);c.stroke();c.restore()
    def draw(c,fr,S,t,n,want):
        if not want:return
        A=1-ease((t-13.9)/.9);B=ease((t-14.3)/.9)
        # 밤 버스 창밖 불빛
        if B>0:
            c.set_operator(C.OPERATOR_ADD);sl=1-.75*ease((t-20)/6)
            for x0,y,r,v,k in bk:
                q=(x0-v*(min(t,20)-14+(max(t,20)-20)*.55))%1500-200;c.save();c.translate(q,y);c.scale(r/30,r/30);c.set_source_surface(bl[k][0],-bl[k][1],-bl[k][1]);c.paint_with_alpha(.20*B);c.restore()
            c.set_operator(C.OPERATOR_OVER)
        # 받침(수평으로 미는 힘까지 받는 단단한 땅)
        g=C.LinearGradient(0,CY,0,1120);g.add_color_stop_rgba(0,.40,.47,.58,1);g.add_color_stop_rgba(.12,.17,.21,.29,1);g.add_color_stop_rgba(1,.03,.05,.09,0)
        c.set_source(g);c.rectangle(0,CY,W,100);c.fill()
        # 아치
        if A>0:
            P=.9*ease((t-11.8)/.4) if t>5 else .9
            for i in range(NS):
                side=-1 if i<5 else 1;j=min(i,NS-1-i);dx=dy=rot=0;al=A
                if 2.6<t<5.4:
                    if i==5:
                        s=max(0,t-3.5);d=.5*1500*s*s;land=CY-(CY-RI)-2;dy=min(d,land);al=A*(1-ease((t-4.75)/.5))
                    else:al=A*(1-ease((t-2.6)/.6))
                elif 5.4<=t<8.6:
                    t0=5.45+.36*j+(.1 if i==5 else 0);e=ease((t-t0)/.6);al=A*ease((t-t0)/.35)
                    if i==5:dy=-(1-e)*150
                    else:dx=side*(1-e)*150;dy=-(1-e)*40
                stone(c,i,dx,dy,rot,al,.0+.25*ease((t-8.6)/1.4))
            # 쌓는 동안만 받치는 틀
            f=A*ease((t-5.0)/.4)*(1-ease((t-8.35)/.7)) if t>5 else 0
            if f>0:
                yy=CY+60*ease((t-8.35)/.7);c.set_source_rgba(.78,.58,.34,.8*f);c.set_line_width(7);c.new_path();c.arc(CX,yy,RI-10,math.pi,2*math.pi);c.stroke();c.set_line_width(3)
                for q in(-160,0,160):c.move_to(CX+q,CY);c.line_to(CX+q,yy-math.sqrt((RI-10)**2-q*q));c.stroke()
            # 압력선과 흘러내리는 무게
            z=A*max(1-ease((t-2.4)/.4),ease((t-8.6)/1.2) if t>8 else 0)
            if z>0:
                ph,r=thrust(P);ln=ease((t-8.6)/2.0) if t>5 else 1;m=max(2,int(90*ln));c.set_operator(C.OPERATOR_ADD);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
                for sd in(-1,1):
                    X=CX+sd*r*np.sin(ph);Y=CY-r*np.cos(ph)
                    for lw,a in((34,.07),(18,.12),(5,.6)):
                        c.set_source_rgba(1,.62,.24,a*z);c.set_line_width(lw);c.new_path();c.move_to(X[0],Y[0])
                        for a1,b1 in zip(X[1:m],Y[1:m]):c.line_to(a1,b1)
                        c.stroke()
                    for k in range(9):
                        q=((t*.21+k/9)%1)
                        if q<ln:pasteorb(c,dot,np.interp(q*89,np.arange(90),X),np.interp(q*89,np.arange(90),Y),z*min(1,q*9)*min(1,(1-q)*9))
                c.set_operator(C.OPERATOR_OVER)
            b=(1 if t<2.4 else 1-ease((t-2.4)/.4) if t<5 else ease((t-11.2)/.4))*A
            if b>0:pasteorb(c,ball,CX,CY-RO-47-(1-(ease((t-11.2)/.7) if t>5 else 1))*90,b)
        # 서로 기댄 두 사람
        if B>0:
            le=ease((t-16.9)/1.7);xc=CX+5*math.sin(t*1.25)*le
            fL,fR=322,758;tgt=.415;aL=.04+.012*math.sin(t*1.1)*(1-le)+(tgt+(xc-CX)/480-.04)*le;aR=.04+.012*math.sin(t*1.3+1)*(1-le)+(tgt-(xc-CX)/480-.04)*le
            slab(c,fL,aL,-1,xc,(.94,.68,.40),B);slab(c,fR,aR,1,xc,(.86,.56,.40),B)
            gl=le*(.65+.2*math.sin(t*1.25)+.3*ease((t-23.8)/1.4))
            if gl>0:
                c.set_operator(C.OPERATOR_ADD);c.save();c.translate(xc,560);c.scale(.62,1);q=C.RadialGradient(0,0,4,0,0,190);q.add_color_stop_rgba(0,1,.72,.34,min(1,.75*gl));q.add_color_stop_rgba(.4,.8,.36,.12,.26*gl);q.add_color_stop_rgba(1,.6,.2,.05,0);c.set_source(q);c.arc(0,0,190,0,7);c.fill();c.restore();c.set_operator(C.OPERATOR_OVER)
    render('ep16','16','구조역학','아치  ARCH',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  멀어질수록 낮아지는 소리',background((5,9,19),(19,27,46),700),draw,st)
def music():   # Eb 장조
    from music import make
    make('ep16',[(39,58,63,67),(36,55,60,63),(44,56,60,63),(46,58,62,65),(36,58,63,67),(39,55,58,63)],[(.1,70),(1.5,75),(2.9,72),(5.5,67),(6.9,70),(8.3,74),(11.3,75),(14.5,79),(17.3,77),(20.7,72),(23.9,74),(25.6,70),(27.3,75)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
