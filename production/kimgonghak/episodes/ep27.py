# EP.27 용접 | 사용: python3 ep27.py [정지화면 프레임,쉼표] / music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('끊어진 쇠는 어떻게 이을까요?','How does parted steel rejoin?'),('맞댄 끝을 뜨겁게 녹이고','Melt the two edges,'),('쇳물을 채워 함께 식히면','fill the gap and let it cool:'),('[[용접]]으로 하나가 됩니다.','[[welding]] makes them one.'),('그 둘레엔 열의 흔적이 남습니다.','The heat leaves its trace nearby.'),('서먹해진 지 석 달 되던 날,','Three quiet months between us,'),('네가 먼저 문을 두드렸고','then you knocked on my door,'),('우리는 늦도록 이야기했습니다.','and we talked late into the night.'),('다시 이은 자리는 더 약할까요?','Is a mended place weaker?')]
TS=[0,2.8,5.6,8.4,11.4,14.6,17.4,20.4,23.6,30]
Y0,Y1=640,800; G0=150            # 판 윗면/아랫면, 처음 틈
def draw_all(st):
    torch=orb(34,(255,196,110),(255,240,200),glow=1.6,pad=4)
    rs=np.random.default_rng(27);sp=[(rs.uniform(-1,1),rs.uniform(-1,.2),rs.uniform(.4,1),rs.uniform(0,1)) for _ in range(46)]
    def draw(c,fr,S,t,n,want):
        if not want:return
        gap=G0-(G0-56)*ease((t-3.0)/2.4)          # 끝을 맞댄다(홈은 남긴다)
        fill=ease((t-6.0)/5.0)                    # 쇳물이 아래에서 차오른다
        hot=ease((t-3.6)/2.0)*(1-.86*ease((t-11.0)/6.0))
        for s in(-1,1):
            e=540+s*gap/2; far=540+s*430
            def path():
                c.move_to(far,Y0);c.line_to(e+s*46,Y0);c.line_to(e,Y1);c.line_to(far,Y1);c.close_path()
            g=C.LinearGradient(0,Y0,0,Y1)
            for q,v in((0,.86),(.18,.62),(.7,.40),(1,.24)):g.add_color_stop_rgb(q,v*.88,v*.95,v*1.12 if v<.85 else 1)
            path();c.set_source(g);c.fill()
            c.save();path();c.clip();g=C.LinearGradient(e,0,e+s*190,0)
            g.add_color_stop_rgba(0,1,.45,.10,.85*hot);g.add_color_stop_rgba(1,1,.3,.05,0);c.set_source(g);c.paint()
            mark=ease((t-11.6)/2)                  # 열영향부: 색이 달라진 띠
            if mark:
                c.set_source_rgba(.36,.30,.52,.55*mark);x=e+s*52;c.rectangle(x,Y0,s*44,Y1-Y0);c.fill()
                c.set_source_rgba(.80,.62,.36,.40*mark);c.rectangle(x+s*44,Y0,s*18,Y1-Y0);c.fill()
            c.restore()
        if fill>0:
            yt=Y1-(Y1-Y0+14)*fill
            def bead():
                w=lambda y:gap/2+46*(Y1-y)/(Y1-Y0)
                top=max(yt,Y0);c.move_to(540-w(Y1),Y1);c.line_to(540-w(top),top)
                c.curve_to(540-w(top)*.4,top-24*fill,540+w(top)*.4,top-24*fill,540+w(top),top);c.line_to(540+w(Y1),Y1);c.close_path()
            cool=ease((t-11.0)/4.0);g=C.LinearGradient(0,Y0-20,0,Y1)
            g.add_color_stop_rgb(0,1-.20*cool,.93-.20*cool,.70+.14*cool);g.add_color_stop_rgb(1,1-.64*cool,.55-.20*cool,.16+.28*cool)
            bead();c.set_source(g);c.fill()
            c.set_source_rgba(1,.86,.55,.7);c.set_line_width(3);bead();c.stroke()
        if 5.8<t<11.4:
            a=ease((t-5.8)/.4)*(1-ease((t-11.0)/.4));yt=Y1-(Y1-Y0+14)*fill;x=540+22*math.sin(t*7)
            c.set_operator(C.OPERATOR_ADD);pasteorb(c,torch,x,yt-30,a)
            for dx,dy,v,ph in sp:
                u=(t*1.6+ph)%1;X=x+dx*260*u*v;Y=yt-20+dy*220*u+300*u*u
                c.set_source_rgba(1,.75,.35,a*(1-u));c.new_path();c.arc(X,Y,3.6*(1-u)+1,0,7);c.fill()
            c.set_operator(C.OPERATOR_OVER)
    render('ep27','27','재료역학','용접  WELDING',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  같이 밀어 본 무거운 짐',background((5,9,19),(17,26,46),720),draw,st)
def music():
    from music import make
    make('ep27',[(38,57,62,65),(34,58,62,65),(43,55,58,62),(45,57,61,64),(38,57,62,66),(43,59,62,67)],[(.1,69),(1.5,72),(2.9,74),(4.3,77),(5.7,76),(7.0,74),(8.5,81),(10.0,79),(11.5,76),(13.0,73),(14.7,74),(16.0,78),(17.5,81),(19.0,78),(20.5,83),(22.0,81),(23.7,78),(25.5,79),(27.3,74)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
