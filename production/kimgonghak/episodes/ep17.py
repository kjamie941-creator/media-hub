# EP.17 도플러 효과 | 사용: python3 ep17.py [정지화면 프레임,쉼표] / python3 ep17.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('떠나는 소리는 왜 낮아질까요?','Why does leaving sound lower?'),('기차는 늘 같은 음을 냅니다.','The train keeps the same note.'),('다가올 땐 물결이 좁아져 높게,','Coming near, waves crowd: higher.'),('멀어질 땐 벌어져 낮게 들립니다.','Going away, they stretch: lower.'),('이것이 [[도플러 효과]]입니다.','This is the [[Doppler effect]].'),('네가 먼 도시로 떠난 뒤','After you left for a distant city,'),('전화 속 목소리가 낮아졌습니다.','your voice on the phone fell lower.'),('너는 그대로라고 말했지만.','You said nothing had changed.'),('변한 건 너일까요, 거리일까요?','Was it you, or the distance?')]
TS=[0,2.8,5.4,8.9,12,14.6,17.4,20.8,23.8,30]
CS,TE=240.,.35   # 화면 속 음속(px/s), 파면 간격(s)
class Scene:     # 음원 경로 → 파면(방출 위치 중심의 원)과 도착 시각을 그대로 계산
    def __init__(s,t0,t1,vel,p0,L,vy=None):
        s.T=np.arange(t0-10,t1,1/240);s.X=p0[0]+np.cumsum([vel(q) for q in s.T])/240
        s.Y=p0[1]+(np.cumsum([vy(q) for q in s.T])/240 if vy else 0*s.T);s.L=L
        s.arr=s.T+np.hypot(s.X-L[0],s.Y-L[1])/CS;assert (np.diff(s.arr)>0).all()   # 항상 음속보다 느림
    def pos(s,t):return np.interp(t,s.T,s.X),np.interp(t,s.T,s.Y)
    def tau(s,t):return np.interp(t,s.arr,s.T)
A=Scene(0,3,lambda q:96,(540-96*9.4,560),(540,740))
B=Scene(2.6,14.8,lambda q:100*ease((q-4.9)/.7),(165,560),(540,740))
D=Scene(14,30,lambda q:62*ease((q-17.2)/2.5),(385,700),(235,700),lambda q:-15*ease((q-17.2)/2.5))
def draw_all(st):
    src=orb(40,(206,118,34),(255,190,96),glow=1.0,pad=3);ear=orb(34,(70,120,190),(160,206,255),glow=.7,pad=3)
    lab=text('들리는 소리',SAN,25,(150,172,204))
    fade=C.LinearGradient(0,290,0,980)
    for p,a in((0,0),(.14,1),(.84,1),(1,0)):fade.add_color_stop_rgba(p,1,1,1,a)
    def scene(c,s,t,al,rail):
        if al<=0:return
        c.push_group();x,y=s.pos(t);c.set_operator(C.OPERATOR_ADD)
        for k in range(math.floor((t-5)/TE),math.floor(t/TE)+1):
            e=k*TE;r=CS*(t-e)
            if r<4 or r>1150:continue
            px,py=s.pos(e);a=min(1,r/45)*math.exp(-r/620)
            for lw,q in((13,.10),(6,.18),(2.8,.75)):
                c.set_source_rgba(.42,.66,1,q*a);c.set_line_width(lw);c.new_path();c.arc(px,py,r,0,7);c.stroke()
        c.set_operator(C.OPERATOR_OVER);g=c.pop_group();c.save();c.set_source(g);c.push_group();c.set_source(g);c.paint();g2=c.pop_group();c.set_source(g2);
        c.push_group();c.set_source(g2);c.mask(fade);g3=c.pop_group();c.set_source(g3);c.paint_with_alpha(al);c.restore()
        if rail:
            g=C.LinearGradient(0,0,W,0)
            for p,a in((0,0),(.15,.5),(.85,.5),(1,0)):g.add_color_stop_rgba(p,.66,.76,.92,a*al)
            c.set_source(g)
            for dy in(46,56):c.rectangle(0,y+dy,W,2);c.fill()
            for q in range(20,W,40):c.rectangle(q,y+48,3,13);c.fill()
        pasteorb(c,src,x,y,al*(1 if x<940 else max(0,1-(x-940)/160)))
        ph=2*math.pi*s.tau(t)/TE;pu=.5+.5*math.cos(ph)
        c.set_operator(C.OPERATOR_ADD);pasteorb(c,ear,*s.L,al*.28*pu);c.set_operator(C.OPERATOR_OVER);pasteorb(c,ear,*s.L,al)
        # 귀에 도착한 파형: 오른쪽 끝이 지금
        xs=np.arange(150,931,3.);tt=t-(930-xs)/780*4.2;yy=1070-27*np.cos(2*np.pi*s.tau(tt)/TE)
        for lw,q in((11,.12),(3.4,.95)):
            g=C.LinearGradient(150,0,930,0);g.add_color_stop_rgba(0,.55,.78,1,0);g.add_color_stop_rgba(.25,.6,.8,1,q*al);g.add_color_stop_rgba(1,.75,.88,1,q*al)
            c.set_source(g);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.new_path();c.move_to(xs[0],yy[0])
            for u,v in zip(xs[1:],yy[1:]):c.line_to(u,v)
            c.stroke()
        pasteorb(c,(ear_s:=dotb)[0:2],930,yy[-1],al)
    dotb=orb(8,(170,210,255),(220,238,255),hi=0,glow=1.6,pad=3)
    def draw(c,fr,S,t,n,want):
        if not want:return
        scene(c,A,t,1-ease((t-2.4)/.45),True) if t<2.9 else None
        scene(c,B,t,ease((t-2.75)/.5)*(1-ease((t-13.9)/.5)),True) if 2.7<t<14.5 else None
        scene(c,D,t,ease((t-14.4)/.7),False) if t>14.35 else None
        put(c,lab,1016,.85,x=150)
    render('ep17','17','파동역학','도플러 효과  DOPPLER EFFECT',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  오래 걸려 꺼낸 말',background((3,9,24),(9,24,54),640),draw,st)
def music():   # B 단조 → D
    from music import make
    make('ep17',[(47,54,59,62),(43,55,59,62),(38,57,62,66),(45,57,61,64),(43,54,59,62),(47,54,59,66)],[(.1,78),(1.6,76),(2.9,74),(5.5,73),(7.2,74),(9.0,71),(12.1,69),(14.7,74),(17.5,78),(20.9,76),(23.9,73),(25.8,74),(27.4,66)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
