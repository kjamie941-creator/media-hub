# EP.34 마그누스 힘
import os,sys,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
TS=[0,3,6,9,12.2,15.2,18,20.8,23.8,30]
LINES=[('공은 왜 길을 바꿨을까요?','Why did the ball change course?'),('출발은 [[페이스]]가 정하고','The [[face]] sets the start,'),('[[패스]]와의 차이가 공을 돌립니다.','its gap from the [[path]] adds spin.'),('도는 공은 바람을 꺾고','The spin throws the air aside,'),('[[마그누스 힘]]에 휘어집니다.','and the [[Magnus force]] bends it.'),('홧김에 멀리 걷던 밤,','One angry night, I walked away.'),('너는 붙잡지 않고','You didn’t pull me back.'),('곁에서 조금씩 길을 틀었습니다.','Beside me, you slowly bent the way.'),('나는 언제 돌아선 걸까요?','When did I start turning home?')]
P0,P1,P2=np.array([400,970.]),np.array([820,720.]),np.array([583,549.])
def bez(u):return (1-u)**2*P0+2*u*(1-u)*P1+u*u*P2
R=122
def draw_all(st):
    ball=orb(R,(150,176,214),(225,236,255));home=orb(70,(226,128,52),(255,200,130),glow=1.0)
    warm=orb(R,(214,150,100),(255,214,170))
    rs=np.random.default_rng(34)
    air=[(x,rs.uniform(0,1)) for x in np.linspace(-270,270,15)]
    lab_t=text('목표선',SAN,34,(220,230,245));lab_f=text('페이스 방향',SAN,34,(190,180,255));lab_p=text('스윙 패스',SAN,34,(255,200,120))
    def draw(c,fr,S,t,n,want):
        if not want:return
        u=.14*ease(t/8)+.86*ease((t-7.5)/15)
        x,y=bez(u)
        hit=ease((t-22.2)/1.5)
        def dv(deg):return np.array([math.sin(math.radians(deg)),-math.cos(math.radians(deg))])
        tg=(P2-P0)/np.linalg.norm(P2-P0);fv=dv(55);pv=dv(74)
        g=1-.7*ease((t-12)/2)
        PUR=(.70,.66,1.0);GOLD=(1.0,.76,.40)
        def seg(a,b,col,al,w,dash=()):
            c.set_line_width(w);c.set_source_rgba(*col,al);c.set_dash(list(dash));c.move_to(*a);c.line_to(*b);c.stroke();c.set_dash([])
        def head(tip,d,col,al):
            m=np.array([-d[1],d[0]]);c.set_source_rgba(*col,al)
            c.move_to(*(tip+d*22));c.line_to(*(tip+m*14));c.line_to(*(tip-m*14));c.close_path();c.fill()
        seg(P0,P0+tg*640,(.85,.9,1),.5*g,3,(6,14))                       # 목표선
        seg(P0,P0+fv*350,PUR,.9*g,5,(18,10));head(P0+fv*350,fv,PUR,.9*g)  # 페이스 방향
        seg(P0-pv*270,P0+pv*380,GOLD,.9*g,5);head(P0+pv*380,pv,GOLD,.9*g)  # 패스
        q_=P0-fv*(R+24);m_=np.array([-fv[1],fv[0]])
        seg(q_-m_*85,q_+m_*85,PUR,g,18)                                  # 클럽 페이스
        put(c,lab_t,372,g,x=668);put(c,lab_f,740,g,x=665);put(c,lab_p,915,g,x=770)
        # 지나온 길
        c.set_line_width(6);c.set_source_rgba(1,.76,.45,.55)
        c.move_to(*P0)
        for k in range(1,41):c.line_to(*bez(u*k/40))
        c.stroke()
        # 공에 대한 공기 흐름(뒤쪽이 오른쪽으로 꺾임)
        va=(1-hit)*ease((t-7)/2)
        hv=2*(1-u)*(P1-P0)+2*u*(P2-P1);hv=hv/np.linalg.norm(hv)   # 진행 방향
        rt=np.array([-hv[1],hv[0]])                                 # 진행 방향의 오른쪽
        c.set_line_width(4);c.set_line_cap(C.LINE_CAP_ROUND)
        c.save();c.rectangle(0,300,1080,840);c.clip()
        for ox,ph in air:
            for k_ in range(2):
                s=(ph+k_*.5+t*.32)%1
                pts=[]
                for q in range(10):
                    dy=-300+560*s+q*14          # 앞(-) → 뒤(+): 맞바람 방향
                    px=ox
                    if abs(px)<330:
                        push=max(0,(R+34)-abs(px))*math.exp(-(dy/(R*1.1))**2)
                        px+=math.copysign(push,px if px else 1)
                    px+=150*ease((dy+20)/260)*math.exp(-(ox/190)**2)
                    p=np.array([x,y])-hv*dy+rt*px
                    pts.append(p)
                al=.7*va*math.sin(math.pi*s)
                c.set_source_rgba(.55,.72,1,al)
                c.move_to(*pts[0])
                for p in pts[1:]:c.line_to(*p)
                c.stroke()
                if abs(ox)<200:
                    d_=pts[-1]-pts[-2];d_=d_/np.linalg.norm(d_);m_=np.array([-d_[1],d_[0]])
                    c.move_to(*(pts[-1]+d_*14));c.line_to(*(pts[-1]+m_*9));c.line_to(*(pts[-1]-m_*9));c.close_path();c.fill()
        end=np.array([x,y])+np.array([-215,0])*(1-ease((t-19)/3.5))+np.array([-143,-128])*ease((t-19)/3.5)
        k=ease((t-14.6)/3)
        pasteorb(c,home,250*(1-k)+end[0]*k,420*(1-k)+end[1]*k)
        pasteorb(c,ball,x,y)
        if hit>0:pasteorb(c,warm,x,y,hit)
        # 회전: 위에서 볼 때 반시계 방향
        a=-(t*2.6 if t<22.2 else 22.2*2.6+(1-math.exp(-(t-22.2)*1.2))*2.0)
        c.set_line_width(9);c.set_source_rgba(.13,.2,.34,.75)
        for k in range(3):
            b=a+k*2.094
            c.new_sub_path();c.arc(x,y,R*.62,b,b+1.0);c.stroke()
            e=b;ex,ey=x+R*.62*math.cos(e),y+R*.62*math.sin(e)
            tx,ty=math.sin(e),-math.cos(e);nx_,ny_=math.cos(e),math.sin(e)
            c.move_to(ex+tx*24,ey+ty*24);c.line_to(ex+nx_*14,ey+ny_*14);c.line_to(ex-nx_*14,ey-ny_*14);c.close_path();c.fill()
        c.restore()
        # 공에 끌려 도는 공기 (공과 같은 반시계 방향)
        sw=va
        if sw>0:
            c.set_line_width(5);c.set_source_rgba(.62,.8,1,.9*sw)
            for k in range(4):
                e=a*.8+k*math.pi/2;rr=R+26
                c.new_sub_path();c.arc(x,y,rr,e,e+.8);c.stroke()
                ex,ey=x+rr*math.cos(e),y+rr*math.sin(e)
                tx,ty=math.sin(e),-math.cos(e);mx,my=math.cos(e),math.sin(e)
                c.move_to(ex+tx*22,ey+ty*22);c.line_to(ex+mx*12,ey+my*12);c.line_to(ex-mx*12,ey-my*12);c.close_path();c.fill()
        # 마그누스 힘: 진행 방향의 왼쪽
        fa=ease((t-12.2)/.6)*(1-ease((t-14.6)/.5))
        if fa>0:
            v=2*(1-u)*(P1-P0)+2*u*(P2-P1);v/=np.linalg.norm(v)
            f=np.array([v[1],-v[0]])
            a0=np.array([x,y])+f*(R+8);a1=a0+f*120;s_=np.array([-f[1],f[0]])
            c.set_source_rgba(1,.72,.35,fa);c.set_line_width(12);c.move_to(*a0);c.line_to(*a1);c.stroke()
            c.move_to(*(a1+f*30));c.line_to(*(a1+s_*24));c.line_to(*(a1-s_*24));c.close_path();c.fill()
    render('ep34','34','유체역학','마그누스 힘  MAGNUS FORCE',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((4,10,19),(12,30,48),690),draw,st)
def music():
    from music import make
    make('ep34',[(41,57,60,64),(43,59,62,67),(40,55,59,64),(45,57,60,64),(38,57,62,65),(36,55,60,64)],[(0.1,76),(1.6,72),(3.0,69),(4.5,71),(6.0,74),(7.6,79),(9.0,81),(10.6,79),(12.2,83),(13.7,79),(15.2,72),(16.6,76),(18.0,84),(19.4,83),(20.8,79),(22.3,76),(23.8,74),(25.6,76),(27.4,72)],None)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='music':music()
    else:draw_all([int(v) for v in a.split(',')] if a!='full' else None)
