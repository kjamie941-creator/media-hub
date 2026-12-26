# EP.28 구름마찰 | 사용: python3 ep28.py [정지화면 프레임,쉼표] / music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('왜 갑자기 잘 밀렸을까요?','Why did it suddenly move?'),('바닥에 끌리는 무거운 짐은','A heavy load on the floor'),('마찰 때문에 버팁니다.','holds back because of friction.'),('밑에 둥근 것을 받쳐 주면','Slip something round beneath,'),('[[굴러가면]] 저항이 훨씬 작습니다.','and [[rolling]] resists far less.'),('혼자 발표를 준비하던 밤,','Alone at night with my slides,'),('네가 옆에 의자를 끌어와','you pulled a chair beside me'),('첫 장부터 같이 읽었습니다.','and read them with me from page one.'),('짐은 정말 가벼워졌을까요?','Did the load really get lighter?')]
TS=[0,2.8,5.6,8.4,11.4,14.6,17.4,20.4,23.6,30]
FL,R,BW,BH=900,56,420,330
def draw_all(st):
    ball=orb(R,(128,142,170),(222,234,255),glow=.25);warm=orb(70,(214,122,36),(255,198,110),glow=1.0,pad=3)
    def draw(c,fr,S,t,n,want):
        if not want:return
        lift=ease((t-8.6)/1.4)                 # 짐을 들어 굴림대를 받친다
        d=330*ease((t-12.0)/12.0)              # 밀려 간 거리
        x=130+d;yb=FL-2*R*lift
        c.set_source_rgb(.34,.40,.54);c.rectangle(40,FL,1000,8);c.fill()
        for i in range(26):
            c.set_source_rgba(.34,.40,.54,.45);c.set_line_width(3);X=50+i*40;c.move_to(X,FL+10);c.line_to(X-18,FL+30);c.stroke()
        # 굴림대: 중심은 짐의 절반만큼 이동, 회전각 = 중심 이동 / 반지름
        if lift>0:
            for k,x0 in enumerate((230,370,510)):
                cx=x0+d/2+(1-lift)*(-260);cy=FL-R;a=d/2/R
                pasteorb(c,ball,cx,cy,lift)
                c.set_source_rgba(1,.80,.46,lift);c.set_line_width(7);c.move_to(cx,cy);c.line_to(cx+(R-10)*math.sin(a),cy-(R-10)*math.cos(a));c.stroke()
        g=C.LinearGradient(0,yb-BH,0,yb)
        g.add_color_stop_rgb(0,.60,.68,.84);g.add_color_stop_rgb(.1,.44,.51,.68);g.add_color_stop_rgb(1,.19,.23,.35)
        shake=3*math.sin(t*38) if (1.0<t<8.0) else 0
        c.set_source(g);c.rectangle(x+shake,yb-BH,BW,BH);c.fill()
        c.set_source_rgba(.92,.96,1,.6);c.set_line_width(3);c.rectangle(x+shake+1,yb-BH+1,BW-2,BH-2);c.stroke()
        for i in range(1,4):
            c.set_source_rgba(.92,.96,1,.18);c.move_to(x+shake+30,yb-BH+i*82);c.line_to(x+shake+BW-30,yb-BH+i*82);c.stroke()
        # 바닥 마찰: 닿아 있는 동안 붉게
        if lift<1:
            c.set_operator(C.OPERATOR_ADD);g=C.LinearGradient(0,FL-28,0,FL+10);g.add_color_stop_rgba(0,1,.35,.1,0);g.add_color_stop_rgba(.8,1,.35,.1,.8*(1-lift)*ease((t-.4)/1));g.add_color_stop_rgba(1,1,.35,.1,0)
            c.set_source(g);c.rectangle(x,FL-28,BW,38);c.fill();c.set_operator(C.OPERATOR_OVER)
        def arrow(x0,y,l,col,al):
            if al<=0:return
            s=math.copysign(1,l);c.set_source_rgba(*col,al);c.set_line_width(15);c.move_to(x0,y);c.line_to(x0+l-s*34,y);c.stroke()
            c.move_to(x0+l,y);c.line_to(x0+l-s*40,y-25);c.line_to(x0+l-s*40,y+25);c.close_path();c.fill()
        # 미는 손(따뜻한 공)은 항상 왼쪽에서 짐에 닿아 있다
        hx=x+shake-58;hy=yb-BH*.45
        pasteorb(c,warm,hx,hy,.95)
        arrow(x+shake+22,hy,110,(1,.72,.32),ease((t-.3)/.6)*(1-ease((t-24)/1.5)))
        # 마찰력: 정지 중엔 미는 힘과 같은 길이(평형)
        arrow(x+shake+BW-40,FL-22 if lift<.5 else yb-22,-110,(.62,.76,1),ease((t-3.0)/.6)*(1-ease((t-8.4)/.5)))
        arrow(x+BW-40,yb-22,-66,(.62,.76,1),ease((t-12.2)/.6)*(1-ease((t-17)/1)))
    render('ep28','28','공학역학','구름마찰  ROLLING FRICTION',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  휘어진 안경다리',background((4,9,20),(15,27,49),700),draw,st)
def music():
    from music import make
    make('ep28',[(36,55,60,64),(45,57,60,64),(41,57,60,65),(43,55,59,62),(40,55,59,64),(36,60,64,67)],[(.2,67),(1.4,67),(2.9,64),(4.4,67),(5.7,69),(7.1,71),(8.5,72),(10.0,76),(11.5,79),(12.8,81),(14.7,84),(16.1,81),(17.5,76),(19.0,79),(20.5,81),(22.0,83),(23.7,79),(25.4,76),(27.2,72)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
