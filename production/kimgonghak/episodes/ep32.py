# EP.32 열팽창
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
TS=[0,2.8,5.6,8.4,11.4,14.6,17.4,20.4,23.6,30]
LINES=[('옛 철길엔 왜 틈이 있을까요?','Why did old rails leave a gap?'),('쇠는 따뜻해지면','When steel warms up,'),('아주 조금 길어집니다.','it grows just a little longer.'),('이것이 [[열팽창]]입니다.','This is [[thermal expansion]].'),('틈은 늘어날 자리를 줍니다.','The gap gives it room to grow.'),('혼자 있고 싶던 저녁,','An evening I wanted to be alone,'),('너는 이유를 묻지 않고','you asked me nothing.'),('문 앞에 죽만 두고 갔습니다.','You left porridge at my door.'),('그 틈은 거리였을까요?','Was that gap a distance?')]
def draw_all(st):
    def draw(c,fr,S,t,n,want):
        if not want:return
        h=ease((t-4.0)/11.0);gap=150-124*h
        for i in range(13):
            x=60+i*80;c.set_source_rgb(.20,.21,.30);c.rectangle(x,752,46,54);c.fill()
        c.set_source_rgb(.30,.34,.46);c.rectangle(40,806,1000,8);c.fill()
        if h>0:
            c.set_operator(C.OPERATOR_ADD);g=C.RadialGradient(540,900,20,540,900,520);g.add_color_stop_rgba(0,1,.45,.12,.50*h);g.add_color_stop_rgba(1,.6,.2,.05,0);c.set_source(g);c.paint();c.set_operator(C.OPERATOR_OVER)
        for s in(-1,1):
            e=540+s*gap/2;far=540+s*520;x0,x1=sorted((e,far))
            for y,hh,m in((620,40,1.0),(660,62,.6),(722,30,.82)):
                g=C.LinearGradient(0,y,0,y+hh);g.add_color_stop_rgb(0,(.80+.20*h)*m,(.87-.17*h)*m,(1-.52*h)*m);g.add_color_stop_rgb(1,(.38+.24*h)*m,(.44-.12*h)*m,(.60-.34*h)*m)
                c.set_source(g);c.rectangle(x0,y,x1-x0,hh);c.fill()
            c.set_source_rgba(.95,.97,1,.8);c.rectangle(e-(3 if s>0 else 0),620,3,132);c.fill()
        # 처음 틈의 자리
        c.set_source_rgba(.8,.86,1,.45);c.set_line_width(3);c.set_dash([10,12])
        for s in(-1,1):c.move_to(540+s*75,560);c.line_to(540+s*75,800);c.stroke()
        c.set_dash([])
    render('ep32','32','재료역학','열팽창  THERMAL EXPANSION',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((16,6,10),(34,18,24),700),draw,st)
def music():
    from music import make
    make('ep32',[(34, 58, 62, 65), (43, 55, 58, 62), (39, 55, 58, 63), (41, 57, 60, 65), (38, 57, 62, 65), (34, 58, 65, 70)],[(0.1, 70), (1.5, 74), (2.9, 77), (4.3, 75), (5.7, 70), (7.1, 67), (8.5, 70), (10.0, 74), (11.5, 75), (13.0, 79), (14.6, 82), (16.0, 80), (17.5, 77), (19.0, 75), (20.5, 74), (22.0, 77), (23.7, 79), (25.5, 74), (27.3, 70)],None)

if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
