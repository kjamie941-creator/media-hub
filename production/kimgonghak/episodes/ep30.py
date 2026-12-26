# EP.30 감쇠
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
TS=[0,2.8,5.6,8.4,11.4,14.6,17.4,20.4,23.6,30]
LINES=[('흔들림은 어떻게 잦아들까요?','How does the swaying settle?'),('한번 밀린 추는','A pendulum, once pushed,'),('좀처럼 멈추지 않지만,','is slow to stop on its own.'),('끈끈한 것 속에 잠기면','But sink it in something thick,'),('[[감쇠]]가 흔들림을 거둬 갑니다.','and [[damping]] takes the swing away.'),('속상한 일을 늘어놓던 밤,','The night I couldn’t stop venting,'),('너는 한마디도 자르지 않고','you never once cut in.'),('끝까지 들어 주었습니다.','You listened to the very end.'),('내 떨림은 어디로 갔을까요?','Where did my shaking go?')]
def draw_all(st):
    bob=orb(92,(128,142,170),(222,234,255),glow=.35)
    th=.55;w=0.;A=[];dt=1/300;k=(2*math.pi/2.4)**2
    for n in range(900):
        A.append(th)
        for i in range(10):
            t=n/30+i*dt;cd=.02+1.1*ease((t-8.6)/3.0);w+=(-k*math.sin(th)-cd*w)*dt;th+=w*dt
    PX,PY,L=540,330,560
    def draw(c,fr,S,t,n,want):
        if not want:return
        a=A[n];x=PX+L*math.sin(a);y=PY+L*math.cos(a);u=ease((t-7.6)/3.4);top=1100-(1100-760)*u
        c.set_source_rgb(.34,.40,.56);c.rectangle(PX-150,PY-26,300,20);c.fill()
        c.set_source_rgba(.8,.86,1,.25);c.set_line_width(3);c.set_dash([12,14]);c.move_to(PX,PY);c.line_to(PX,PY+L+110);c.stroke();c.set_dash([])
        c.set_source_rgb(.78,.85,1);c.set_line_width(7);c.move_to(PX,PY-6);c.line_to(x,y);c.stroke()
        pasteorb(c,bob,x,y)
        if u>0:
            def surface():
                c.move_to(150,top)
                for i in range(0,781,20):c.line_to(150+i,top+22*a*math.sin(i/780*math.pi*2)*u)
            surface();c.line_to(930,1100);c.line_to(150,1100);c.close_path()
            g=C.LinearGradient(0,top,0,1100);g.add_color_stop_rgba(0,1,.66,.22,.46);g.add_color_stop_rgba(1,.55,.25,.06,.30);c.set_source(g);c.fill()
            surface();c.set_source_rgba(1,.82,.48,.9);c.set_line_width(4);c.stroke()
    render('ep30','30','공학역학','감쇠  DAMPING',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  혼자선 못 들던 바위',background((5,9,20),(16,26,48),760),draw,st)
def music():
    from music import make
    make('ep30',[(33, 57, 60, 64), (41, 57, 60, 65), (36, 55, 60, 64), (43, 55, 59, 62), (38, 57, 60, 65), (45, 60, 64, 69)],[(0.1, 76), (1.5, 79), (2.9, 81), (4.3, 77), (5.7, 74), (7.1, 72), (8.5, 76), (10.0, 81), (11.5, 79), (13.0, 76), (14.6, 72), (16.0, 71), (17.5, 74), (19.0, 77), (20.5, 79), (22.0, 76), (23.7, 72), (25.5, 74), (27.3, 69)],None)

if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
