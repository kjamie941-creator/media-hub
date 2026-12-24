# EP.19 돌림힘 | 사용: python3 ep19.py [정지화면 프레임,쉼표] / python3 ep19.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('나는 왜 공중에 떠 있었을까요?','Why was I stuck up in the air?'),('같은 거리면 무거운 쪽이 이깁니다.','At equal distance, the heavier side wins.'),('그런데 가운데로 당겨 앉을수록','But the closer it sits to the middle,'),('시소를 돌리는 [[돌림힘]]은 줄죠.','the smaller its [[torque]] becomes.'),('무게는 그대로인데도요.','And its weight never changes.'),('어릴 적 함께 시소를 타면','When we rode the seesaw as kids,'),('너는 늘 앞으로 당겨 앉았습니다.','you always slid in toward the middle,'),('높이 뜬 내가 내려올 만큼만.','just enough to bring me down.'),('왜 무게가 같은 줄 알았을까요?','Why did I think we weighed the same?')]
TS=[0,2.8,5.4,8.4,11.4,14.4,17.2,20.6,23.8,30]
PX,PY,GY,HL,TH=540,770,915,455,26           # 받침점, 땅, 널 반길이, 널 두께
R1,R2=104,83;M1,M2=2.,1.;D2=400.;DB=200.    # 부피비 2:1(반지름비 1.26:1), 균형 거리비 1:2
def dist(t):      # 큰 쪽이 앉은 자리
    return 400-110*ease((t-5.6)/4.2)-(290-DB)*ease((t-17.3)/2.4)   # 한 방향으로만 다가온다
def simulate():   # 실제 회전 운동: 돌림힘 합 → 각가속도, 끝이 땅에 닿으면 멈춤
    out=[];w=0.;dt=1/600;I0=.9*400**2;g=2100.;lim=math.asin((GY-PY-TH)/HL);th=-lim
    for i in range(900*20):
        t=i*dt;d=dist(t);T=M2*g*D2*math.cos(th)-M1*g*d*math.cos(th)   # +: 오른쪽이 내려감
        J=I0+M1*d*d+M2*D2*D2
        kick=.055*math.exp(-((t-24.6)/.25)**2)
        w+=((T*.55)/J-1.5*th-2.35*w+kick*2)*dt;th+=w*dt
        if abs(th)>lim:th=math.copysign(lim,th);w*=-.12
        if i%20==0:out.append((th,d))
    return out
def arrow(c,x,y,dx,dy,col,a,w=9):
    l=math.hypot(dx,dy)
    if l<14 or a<=0:return
    ux,uy=dx/l,dy/l;h=min(28,l*.45);c.set_line_cap(C.LINE_CAP_BUTT)
    c.set_source_rgba(*col,a);c.set_line_width(w);c.move_to(x,y);c.line_to(x+ux*(l-h),y+uy*(l-h));c.stroke()
    c.move_to(x+dx,y+dy);c.line_to(x+ux*(l-h)-uy*h*.6,y+uy*(l-h)+ux*h*.6);c.line_to(x+ux*(l-h)+uy*h*.6,y+uy*(l-h)-ux*h*.6);c.close_path();c.fill()
AMB=(1,.74,.36);BLU=(.62,.80,1)
def draw_all(st):
    big=orb(R1,(206,118,34),(255,190,96),glow=.75);sml=orb(R2,(70,120,192),(160,206,255),glow=.7)
    lw=text('무게',SAN,26,(186,196,214));ld=text('거리',SAN,26,(186,196,214));Q=simulate();rs=np.random.default_rng(19)
    grain=[(rs.uniform(-HL,HL),rs.uniform(3,TH-3),rs.uniform(40,190),rs.uniform(.04,.16)) for _ in range(70)]
    stars=[(rs.uniform(40,1040),rs.uniform(290,640),rs.uniform(.8,2.1),rs.uniform(0,6.3)) for _ in range(60)]
    def draw(c,fr,S,t,n,want):
        if not want:return
        th,d=Q[n]
        for x,y,r,p in stars:
            c.set_source_rgba(.75,.85,1,(.24+.16*math.sin(t*1.1+p))*min(1,(y-280)/60));c.arc(x,y,r,0,7);c.fill()
        # 땅과 노을빛
        c.save();c.translate(540,GY);c.scale(1,.2);g=C.RadialGradient(0,0,20,0,0,620);g.add_color_stop_rgba(0,.60,.38,.24,.50);g.add_color_stop_rgba(1,.3,.2,.2,0);c.set_source(g);c.arc(0,0,620,0,7);c.fill();c.restore()
        g=C.LinearGradient(40,0,1040,0)
        for p,a in((0,0),(.15,.75),(.85,.75),(1,0)):g.add_color_stop_rgba(p,.70,.78,.92,a)
        c.set_source(g);c.rectangle(40,GY,1000,2.5);c.fill()
        # 받침대
        g=C.LinearGradient(PX-70,0,PX+70,0)
        for p,v in((0,.30),(.3,.86),(.6,.46),(1,.20)):g.add_color_stop_rgb(p,v*.88,v*.95,min(1,v*1.08))
        c.set_source(g);c.move_to(PX-20,PY+8);c.line_to(PX+20,PY+8);c.line_to(PX+72,GY);c.line_to(PX-72,GY);c.close_path();c.fill()
        # 널과 두 사람(기울기와 함께 회전)
        c.save();c.translate(PX,PY);c.rotate(th)
        g=C.LinearGradient(0,0,0,TH);g.add_color_stop_rgb(0,.93,.90,.84);g.add_color_stop_rgb(.2,.56,.52,.48);g.add_color_stop_rgb(1,.22,.21,.24)
        def plank():
            c.new_path();r=10;c.arc(HL-r,r,r,-math.pi/2,0);c.arc(HL-r,TH-r,r,0,math.pi/2);c.arc(-HL+r,TH-r,r,math.pi/2,math.pi);c.arc(-HL+r,r,r,math.pi,1.5*math.pi);c.close_path()
        plank();c.set_source(g);c.fill();c.save();plank();c.clip()
        for x,y,l,a in grain:c.set_source_rgba(0,0,0,a);c.rectangle(x,y,l,1.3);c.fill()
        c.restore()
        for k in(-4,-3,-2,-1,1,2,3,4):   # 100px 눈금
            c.set_source_rgba(1,.86,.6,.75);c.rectangle(k*100-1.5,4,3,TH-8);c.fill()
        gl=ease((t-23.8)/1.2)
        pasteorb(c,big,-d,-R1);pasteorb(c,sml,D2,-R2)
        c.restore()
        g=C.RadialGradient(PX-5,PY+8,1,PX,PY+13,19);g.add_color_stop_rgb(0,1,.93,.78);g.add_color_stop_rgb(1,.62,.42,.18);c.set_source(g);c.arc(PX,PY+13,17,0,7);c.fill()
        co,si=math.cos(th),math.sin(th)
        def at(s,h):return PX+s*co-h*si,PY+s*si+h*co   # 널 좌표 → 화면
        out=1-ease((t-13.9)/.5)
        a=0;b=ease((t-2.9)/.6)*out;e=ease((t-5.5)/.6)*out
        for s,l,col in((-d,112,AMB),(D2,56,BLU)):   # 무게 2:1
            x,y=at(s,TH+6);arrow(c,x,y,0,l*ease((t-3.0)/.9),col,a,11)
        if a>0:
            x,y=at(-d,TH);put(c,lw,y+75,a,x=x-94);x,y=at(D2,TH);put(c,lw,y+48,a,x=x-94)
        if b>0:                                      # 거리 1:2
            y=GY+66;q=ease((t-2.9)/1.0)
            for s,col in((-d*co,AMB),(D2*co,BLU)):
                X=PX+s*q;c.set_source_rgba(*col,b);c.set_line_width(5);c.move_to(PX,y);c.line_to(X,y);c.stroke()
                for k in range(0,int(abs(s*q)/200+.02)+1):
                    c.rectangle(PX+math.copysign(200*k*co,s)-2,y-15,4,30);c.fill()
                c.set_source_rgba(*col,.25*b);c.set_line_width(2);c.set_dash([4,9]);c.move_to(PX+s,y-20);c.line_to(PX+s,GY+4);c.stroke();c.set_dash([])
            put(c,ld,y+54,b,x=PX-d*co/2-38);put(c,ld,y+54,b,x=PX+D2*co/2-38)
        if e>0:                                      # 반대 방향의 두 돌림힘
            r=290;q=ease((t-5.5)/.9)
            for sg,col in((-1,AMB),(1,BLU)):
                a0,a1=math.radians(5),math.radians(5+27*q*(M1*d/(M2*D2) if sg<0 else 1))   # 호의 길이 = 돌림힘
                f=lambda u:(PX+sg*r*math.sin(u),PY+10-r*math.cos(u))
                for lw_,al in((30,.10),(20,.16),(10,1)):
                    c.set_source_rgba(*col,al*e);c.set_line_width(lw_);c.set_line_cap(C.LINE_CAP_BUTT);c.new_path()
                    for i,u in enumerate(np.linspace(a0,a1,30)):(c.move_to if i==0 else c.line_to)(*f(u))
                    c.stroke()
                x,y=f(a1);tx,ty=sg*math.cos(a1),math.sin(a1);h=30
                c.move_to(x+tx*h,y+ty*h);c.line_to(x-ty*17,y+tx*17);c.line_to(x+ty*17,y-tx*17);c.close_path();c.fill()
        if gl>0:                                     # 마지막: 당겨 앉은 자리에 남는 온기
            x,y=at(-d,2);c.save();c.translate(x,y);c.scale(1,.2);g=C.RadialGradient(0,0,5,0,0,230);k=gl*(.75+.2*math.sin(t*1.7));g.add_color_stop_rgba(0,1,.70,.30,.9*k);g.add_color_stop_rgba(1,.8,.3,.05,0)
            c.set_operator(C.OPERATOR_ADD);c.set_source(g);c.arc(0,0,230,0,7);c.fill();c.set_operator(C.OPERATOR_OVER);c.restore()
    render('ep19','19','정역학','돌림힘  TORQUE',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  금 끝에 뚫은 구멍',background((7,9,22),(30,24,44),760),draw,st)
def music():   # C 장조, 오르내리는 시소
    from music import make
    make('ep19',[(36,55,60,64),(45,57,60,64),(41,57,60,65),(43,55,59,65),(38,57,60,65),(36,55,60,67)],[(.1,67),(1.0,72),(1.9,67),(2.9,71),(5.5,69),(7.0,65),(8.5,72),(11.5,74),(14.5,79),(15.9,84),(17.3,81),(19.2,77),(20.7,74),(22.2,72),(23.9,76),(26.0,71),(27.4,72)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
