# EP.31 지렛대
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
TS=[0,2.8,5.6,8.4,11.4,14.6,17.4,20.4,23.6,30]
LINES=[('혼자선 왜 꿈쩍도 안 했을까요?','Why wouldn’t it budge alone?'),('긴 막대와 받침 하나를 놓고','Set a long bar on a support,'),('받침에서 먼 곳을 누르면','press down far from that point,'),('작은 힘이 크게 바뀝니다.','and a small force grows large.'),('[[지렛대]]의 원리입니다.','That is the [[lever]].'),('일어나기 싫던 일요일,','One Sunday I couldn’t get up,'),('너는 긴 말 대신','you didn’t give a long speech.'),('잠깐만 걷자고 했습니다.','You said, just a short walk.'),('무엇이 나를 들어 올렸을까요?','What was it that lifted me?')]
def draw_all(st):
    warm=orb(64,(214,122,36),(255,198,110),glow=1.0,pad=3)
    rs=np.random.default_rng(31);sp=[(rs.uniform(6,166),rs.uniform(-164,-6),rs.uniform(.05,.2),rs.uniform(1,4)) for _ in range(150)]
    def draw(c,fr,S,t,n,want):
        if not want:return
        come=ease((t-3.0)/3.6);push=ease((t-12.0)/6.0)
        th=.41-.51*push;FX,FY=400,840
        tipx,tipy=FX-150*math.cos(th),FY+150*math.sin(th);endx,endy=FX+540*math.cos(th),FY-540*math.sin(th)
        off=(1-come)*560
        c.set_source_rgb(.34,.40,.54);c.rectangle(40,900,1000,8);c.fill()
        phi=math.asin(max(0,min(1,(900-tipy)/172))) if come>=1 else 0
        c.save();c.translate(90,900);c.rotate(-phi)
        g=C.LinearGradient(0,-170,172,0);g.add_color_stop_rgb(0,.66,.73,.88);g.add_color_stop_rgb(1,.18,.22,.34)
        c.move_to(0,0);c.line_to(-30,-96);c.line_to(26,-176);c.line_to(132,-190);c.line_to(196,-108);c.line_to(172,0);c.close_path();c.set_source(g);c.fill_preserve();c.set_source_rgba(.9,.95,1,.6);c.set_line_width(3);c.stroke()
        for x,y,a,r in sp:c.set_source_rgba(1,1,1,a);c.new_path();c.arc(x,y,r,0,7);c.fill()
        c.restore()
        if come>0:
            c.set_source_rgba(.56,.64,.82,come);c.move_to(FX,FY+8+off*0);c.line_to(FX-40,900);c.line_to(FX+40,900);c.close_path();c.fill()
            c.set_line_cap(C.LINE_CAP_ROUND)
            for lw,col in((24,(.45,.52,.70)),(10,(.86,.91,1))):
                c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(tipx+off,tipy);c.line_to(endx+off,endy);c.stroke()
        h=ease((t-9.0)/2.4)
        if h>0:pasteorb(c,warm,endx-20,endy-72-(1-h)*220,h)
    render('ep31','31','공학역학','지렛대  LEVER',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  옛 철길의 작은 틈',background((4,9,19),(15,28,46),720),draw,st)
def music():
    from music import make
    make('ep31',[(31, 55, 59, 62), (40, 55, 59, 64), (36, 60, 64, 67), (38, 57, 62, 66), (43, 59, 62, 67), (35, 59, 62, 66)],[(0.1, 67), (1.5, 71), (2.9, 74), (4.3, 72), (5.7, 71), (7.1, 67), (8.5, 69), (10.0, 74), (11.5, 76), (13.0, 78), (14.6, 79), (16.0, 76), (17.5, 74), (19.0, 78), (20.5, 83), (22.0, 81), (23.7, 79), (25.5, 78), (27.3, 74)],None)

if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
