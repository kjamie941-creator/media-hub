# EP.18 충격량 | 사용: python3 ep18.py [정지화면 프레임,쉼표] / python3 ep18.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('같은 높이인데 왜 덜 아플까요?','Same fall. Why does it hurt less?'),('같은 공이 같은 속도로 닿으면','Same ball, same speed at contact,'),('멈추는 데 드는 [[충격량]]은 같습니다.','so stopping takes the same [[impulse]].'),('하지만 오래 걸려 멈출수록','But the longer it takes to stop,'),('한순간에 받는 힘은 작아집니다.','the smaller the force each moment.'),('그날 너는 좋지 않은 소식을','That day, you had bad news for me,'),('빙빙 돌려 천천히 꺼냈습니다.','and you circled it, slowly,'),('앞에 놓인 차가 다 식도록.','until the tea between us went cold.'),('왜 그렇게 오래 걸렸을까요?','What took you so long?')]
TS=[0,2.8,5.4,8.4,11.2,14.4,17.2,20.6,23.6,30]
R,Y0,V0,HF=50,640.,450.,250.;G=V0*V0/2/HF;TF=V0/G;T1,T2=.15,.90   # 정지 시간 1:6 → 최대 힘 6:1
FK=150*T1       # 그래프 넓이(충격량)를 같게
def motion(s,T):  # s: 낙하 시작 뒤 시간 → 공 바닥 y, 알짜 제동력(그래프 px)
    if s<TF:return Y0-HF+.5*G*max(0,s)**2,0.
    q=min(s-TF,T);y=Y0+V0*(q/2+T/(2*math.pi)*math.sin(math.pi*q/T));return y,(FK/T)*math.sin(math.pi*q/T)
def draw_all(st):
    ball=orb(R,(204,116,34),(255,190,96),glow=.75);lF=text('힘',SAN,24,(168,184,210));lT=text('시간',SAN,24,(168,184,210))
    BLUE=(.66,.80,1);GOLD=(1,.74,.36)
    def band(c,cx,hw,yb,col,al,soft):
        yc=yb-R;pts=[(cx-hw,Y0)]
        if yb>Y0+.5:
            dx,dy=hw,yc-Y0;d=math.hypot(dx,dy);b=math.asin(min(1,R/d));th=math.atan2(dy,dx)+b   # 왼쪽 기둥에서 공 아래로 그은 접선
            a=th+math.pi/2;ax=math.pi-a   # 접점 각도
            for k in np.linspace(a,ax,24):pts.append((cx+R*math.cos(k),yc+R*math.sin(k)))
        pts.append((cx+hw,Y0));c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
        if soft:   # 천: 아래로 옅어지는 늘어진 자락
            for j in range(1,9):
                c.set_source_rgba(*col,al*.30*(1-j/9));c.set_line_width(3);c.move_to(pts[0][0],pts[0][1]+j*7)
                for p,q in pts[1:]:c.line_to(p,q+j*7)
                c.stroke()
        for lw,a in((20,.10),(11,.2),(5.5,1)):
            c.set_source_rgba(*col,a*al);c.set_line_width(lw);c.move_to(*pts[0])
            for p in pts[1:]:c.line_to(*p)
            c.stroke()
        for sg in(-1,1):
            g=C.LinearGradient(0,Y0-14,0,905);g.add_color_stop_rgba(0,.82,.88,.97,al);g.add_color_stop_rgba(.3,.36,.43,.55,al);g.add_color_stop_rgba(1,.14,.18,.26,al*.5)
            c.set_source(g);c.rectangle(cx+sg*hw-5+sg*4,Y0-14,10,265);c.fill()
    def graph(c,x0,w,col,al,s,T,sc,hk=1.,gl=0):   # s: 닿은 뒤 시간, sc: px/초
        if al<=0:return
        yb=1092;c.set_source_rgba(.62,.72,.88,.55*al);c.rectangle(x0,yb,w,2);c.fill();c.rectangle(x0,yb-160,2,161);c.fill()
        put(c,lF,yb-142,.9*al,x=x0-2);put(c,lT,yb-10,.9*al,x=x0+w-66)
        xo=x0+44
        if s>0:
            q=np.linspace(0,min(s,T),60);X=xo+q*sc;Y=yb-FK*hk/T*np.sin(math.pi*q/T)
            def path():
                c.new_path();c.move_to(X[0],Y[0])
                for a,b in zip(X[1:],Y[1:]):c.line_to(a,b)
            path();c.line_to(X[-1],yb);c.close_path();c.set_source_rgba(*col,(.34+.5*gl)*al);c.fill();path();c.set_source_rgba(*col,al);c.set_line_width(4);c.stroke()
    def arrow(c,x,y,l,col,al):
        if l<10 or al<=0:return
        h=min(26,l*.6);c.set_source_rgba(*col,al);c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(9);c.move_to(x,y);c.line_to(x,y-l+h);c.stroke();c.move_to(x,y-l);c.line_to(x-h*.6,y-l+h);c.line_to(x+h*.6,y-l+h);c.close_path();c.fill()
    def draw(c,fr,S,t,n,want):
        if not want:return
        # 같은 낙하를 세 번: 실제 → 그래프와 함께 → 느리게
        if t<3:s=t+.62;fo=1-ease((t-2.55)/.3);ga=0
        elif t<8.3:s=(t-3.05)*.9;fo=ease((t-2.95)/.3)*(1-ease((t-7.95)/.3));ga=ease((t-3)/.6)
        else:
            u=t-8.4;s=min(u,TF)+max(0,u-TF)*.38;fo=ease((t-8.3)/.3);ga=1
        L=1-ease((t-13.9)/.6)
        sh=ease((t-14.0)/1.2);cx2=780-240*sh;hw=165+95*sh
        glow=ease((t-5.4)/.5)*(1-ease((t-7.6)/.4))*(.6+.4*math.sin((t-5.4)*3))
        if L>0:
            y1,f1=motion(s,T1);y2,f2=motion(s,T2)
            band(c,300,165,y1 if fo>.02 else Y0,BLUE,L,False);pasteorb(c,ball,300,y1-R,fo*L)
            if s>=TF:    # 단단한 쪽: 닿는 순간의 충격 고리
                q=s-TF
                if q<.6:
                    c.set_source_rgba(.8,.9,1,.65*(1-q/.6)*L);c.set_line_width(3);c.new_path();c.save();c.translate(300,y1);c.scale(1,.3);c.arc(0,0,R+q*230,0,7);c.restore();c.stroke()
            aa=L*(1 if t>3 else 0);arrow(c,300,y1-2*R-12,f1*1.25,BLUE,aa);arrow(c,cx2,y2-2*R-12,f2*1.25,GOLD,aa)
            graph(c,130,340,BLUE,ga*L,s-TF,T1,215,gl=glow);graph(c,610,340,GOLD,ga*L,s-TF,T2,215,gl=glow)
        if t<13.9:
            band(c,cx2,hw,y2 if fo>.02 else Y0,GOLD,1,True);pasteorb(c,ball,780,y2-R,fo)
        else:
            # 오래 걸려 받아 내기: 17.2초에 닿아 8.6초 동안 멈춘다
            TT=8.6;tc=17.2;v=54.;q=t-tc
            if q<0:yb=Y0+v*q-0*q
            else:
                p=min(q,TT);yb=Y0+v*(p/2+TT/(2*math.pi)*math.sin(math.pi*p/TT))
            old=1-ease((t-13.9)/.5);nw=ease((t-14.7)/.7)
            y2,_=motion(s,T2);yband=max(Y0,Y0+(y2-Y0)*(1-ease((t-13.9)/.8)),yb)
            band(c,cx2,hw,yband,GOLD,1,True)
            if old>0:pasteorb(c,ball,cx2,yband-R,old)
            if nw>0:pasteorb(c,ball,cx2,yb-R,nw)
            graph(c,250,580,GOLD,ease((t-15)/.8),q,TT,56,hk=TT*26/FK)
            if q>0:
                gl=.35+.15*math.sin(t*1.5)+.25*ease((t-23.6)/1.5);c.set_operator(C.OPERATOR_ADD);rg=C.RadialGradient(cx2,yb,10,cx2,yb,230);rg.add_color_stop_rgba(0,.95,.52,.18,.5*gl*ease(q/2));rg.add_color_stop_rgba(1,.6,.2,.05,0);c.set_source(rg);c.arc(cx2,yb,230,0,7);c.fill();c.set_operator(C.OPERATOR_OVER)
    render('ep18','18','동역학','충격량  IMPULSE',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((6,9,18),(22,25,42),660),draw,st)
def music():   # A 장조
    from music import make
    make('ep18',[(45,57,61,64),(42,57,61,66),(38,57,62,66),(40,56,59,64),(42,57,61,64),(45,57,61,69)],[(.1,69),(.6,73),(2.9,76),(5.5,78),(8.5,74),(11.3,73),(14.5,71),(17.3,73),(18.9,69),(20.7,76),(23.7,80),(25.7,78),(27.5,81)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
