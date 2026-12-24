# EP.22 자유도 | 사용: python3 ep22.py [정지화면 프레임,쉼표] / python3 ep22.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('안 사도, 못 사도 빈손입니다.',"Won't buy, can't buy: empty hands."),('멈춰 있으면 둘은 똑같습니다.','At rest, the two look the same.'),('하나는 밀면 레일을 따라가고','Push one, and it slides on its rail.'),('하나는 핀에 걸려 못 움직입니다.','The other is held by a hidden pin.'),('[[자유도]]는 하나가 1, 하나가 0.','[[Degrees of freedom]]: one, and zero.'),('쇼윈도 앞에 한참 서 있다가','I once stood long at a shop window,'),('빈손으로 돌아선 날이 있습니다.','then turned away empty-handed.'),('돈이 생긴 뒤에도 안 샀습니다.',"Later I had the money. I still didn't."),('두 빈손은 같은 빈손이었을까요?','Were they the same empty hands?')]
TS=[0,2.8,5.4,8.4,11.4,14.4,17.2,20.4,23.8,30]
YU,YL,HX,R=590,965,390,80        # 위·아래 레일 높이, 처음 자리, 구 반지름
CW,CH=262,44                     # 받침차 너비, 높이
MOVES=[(5.7,6.9,300),(7.0,8.2,-300),(20.8,21.9,215),(22.5,23.6,-215)]
def pos(t):       # 최소저크 이동
    x=HX
    for a,b,d in MOVES:
        s=min(1,max(0,(t-a)/(b-a)));x+=d*s**3*(10-15*s+6*s*s)
    return x
def force(t):     # 그 움직임에 필요한 힘 = 질량×가속도
    h=1/120;return (pos(t+h)-2*pos(t)+pos(t-h))/h**2
AMB=(1,.74,.36);BLU=(.62,.80,1)
def box(c,x,y,w,h,r):
    c.new_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def arrow(c,x,y,dx,col,a,w=11):
    l=abs(dx);s=1 if dx>0 else -1
    if l<14 or a<=0:return
    h=min(30,l*.5);c.set_line_cap(C.LINE_CAP_BUTT);c.set_source_rgba(*col,a);c.set_line_width(w)
    c.move_to(x,y);c.line_to(x+s*(l-h),y);c.stroke()
    c.move_to(x+dx,y);c.line_to(x+s*(l-h),y-h*.6);c.line_to(x+s*(l-h),y+h*.6);c.close_path();c.fill()
def rail(c,y):
    g=C.LinearGradient(0,y,0,y+24)
    for p,v in((0,.92),(.2,.55),(.55,.30),(1,.14)):g.add_color_stop_rgb(p,v*.86,v*.94,min(1,v*1.1))
    box(c,90,y,900,24,6);c.set_source(g);c.fill()
    for x in(90,964):
        g=C.LinearGradient(x,0,x+26,0);g.add_color_stop_rgb(0,.72,.78,.9);g.add_color_stop_rgb(1,.24,.28,.38);box(c,x,y-34,26,58,6);c.set_source(g);c.fill()
def cart(c,o,x,y):
    g=C.LinearGradient(0,y-CH,0,y)
    for p,v in((0,.95),(.12,.56),(.6,.36),(1,.2)):g.add_color_stop_rgb(p,v*.93,v*.93,v)
    box(c,x-CW/2,y-CH-2,CW,CH,9);c.set_source(g);c.fill()
    g=C.RadialGradient(x,y-CH,4,x,y-CH,110);g.add_color_stop_rgba(0,1,.72,.32,.75);g.add_color_stop_rgba(1,1,.5,.1,0)
    box(c,x-CW/2,y-CH-2,CW,CH,9);c.set_source(g);c.fill()
    pasteorb(c,o,x,y-CH-R-1)
def pin(c,x,y,a):                # 겉에서는 안 보이는 핀을 비춰 본 모습
    if a<=0:return
    X=x+CW/2-34;top=y-CH+4;bot=y+20
    c.set_operator(C.OPERATOR_ADD);g=C.RadialGradient(X,y-10,4,X,y-10,95);g.add_color_stop_rgba(0,.35,.6,1,.6*a);g.add_color_stop_rgba(1,.1,.3,.8,0);c.set_source(g);c.arc(X,y-10,95,0,7);c.fill();c.set_operator(C.OPERATOR_OVER)
    c.set_source_rgba(.02,.04,.1,.85*a);box(c,X-14,top-3,28,bot-top+6,5);c.fill()
    g=C.LinearGradient(X-9,0,X+9,0)
    for p,v in((0,.55),(.35,1),(1,.5)):g.add_color_stop_rgba(p,v*.75,v*.9,v,a)
    c.set_source(g);box(c,X-9,top,18,bot-top,4);c.fill()
def window(c,y,a,lit):           # 쇼윈도: 레일 뒤쪽에 켜지는 창, 안에는 유리병 하나
    if a<=0:return
    w,h=190,236;x=752;y0=y-h-6;c.push_group()
    c.set_operator(C.OPERATOR_ADD);g=C.RadialGradient(x+w/2,y0+h/2,40,x+w/2,y0+h/2,270);g.add_color_stop_rgba(0,1,.62,.25,.42*lit);g.add_color_stop_rgba(1,.9,.4,.1,0);c.set_source(g);c.arc(x+w/2,y0+h/2,270,0,7);c.fill();c.set_operator(C.OPERATOR_OVER)
    g=C.LinearGradient(0,y0,0,y0+h);k=.10+.90*lit
    g.add_color_stop_rgb(0,.98*k,.76*k,.44*k);g.add_color_stop_rgb(1,.66*k,.36*k,.17*k);c.set_source(g);box(c,x,y0,w,h,5);c.fill()
    X=x+w/2;b=y0+h-34
    c.set_source_rgb(.32*k,.18*k,.10*k);c.rectangle(x,b,w,34);c.fill()
    c.new_path();c.move_to(X-13,b-128);c.line_to(X+13,b-128);c.curve_to(X+11,b-92,X+46,b-84,X+44,b-42);c.curve_to(X+43,b-12,X+30,b,X+22,b);c.line_to(X-22,b);c.curve_to(X-30,b,X-43,b-12,X-44,b-42);c.curve_to(X-46,b-84,X-11,b-92,X-13,b-128);c.close_path()
    g=C.LinearGradient(X-44,0,X+44,0);q=.18+.82*lit
    for p,v in((0,.40),(.28,1),(.45,.62),(1,.26)):g.add_color_stop_rgb(p,v*.50*q,v*.78*q,v*q)
    c.set_source(g);c.fill()
    c.set_source_rgb(.60,.64,.74);c.set_line_width(7);box(c,x,y0,w,h,5);c.stroke()
    c.pop_group_to_source();c.paint_with_alpha(a)
def draw_all(st):
    o=orb(R,(214,124,36),(255,194,100),glow=.75);one=text('1',SER,150,(255,214,140));zero=text('0',SER,150,(176,208,255))
    lab=text('자유도',SAN,28,(196,204,220));rs=np.random.default_rng(22);pk=max(abs(force(t/60)) for t in range(330,500))
    stars=[(rs.uniform(40,1040),rs.uniform(290,1080),rs.uniform(.7,1.8),rs.uniform(0,6.3)) for _ in range(70)]
    def draw(c,fr,S,t,n,want):
        if not want:return
        for x,y,r,p in stars:c.set_source_rgba(.75,.85,1,.16+.12*math.sin(t*1.1+p));c.arc(x,y,r,0,7);c.fill()
        x=pos(t);end=1-ease((t-24)/1.2)
        window(c,YL,ease((t-14.3)/.7)*end,1-.97*ease((t-18.2)/1.3))
        window(c,YU,ease((t-20.2)/.6)*end,1-.97*ease((t-23.0)/.9))
        for y,X in((YU,x),(YL,HX)):
            c.save();c.translate(X,y+34);c.scale(1,.12);g=C.RadialGradient(0,0,5,0,0,260);g.add_color_stop_rgba(0,1,.6,.25,.45);g.add_color_stop_rgba(1,.6,.3,.1,0);c.set_source(g);c.arc(0,0,260,0,7);c.fill();c.restore()
            rail(c,y)
        if 5.5<t<8.8:                                       # 지나온 자취
            k=ease((t-5.7)/.4)*(1-ease((t-8.2)/.5));hi=max(pos(u/30) for u in range(168,n+1)) if n>=168 else HX
            c.set_source_rgba(*AMB,.55*k);c.set_line_width(4);c.set_dash([4,10]);c.move_to(HX,YU+46);c.line_to(hi,YU+46);c.stroke();c.set_dash([])
        cart(c,o,x,YU);cart(c,o,HX,YL)
        pa=ease((t-8.5)/.6)*(1-.55*ease((t-14.2)/.8))*(1-ease((t-23.9)/1.0));pin(c,HX,YL,pa)
        if 5.5<t<8.4:                                       # 미는 힘: 길이가 실제 가속도에 비례
            f=force(t)/pk*112;s=1 if f>0 else -1;arrow(c,x+s*(R+22),YU-CH-R,f,AMB,.95)
        q=ease((t-8.9)/.5)*(1-ease((t-11.0)/.5))
        if q>0:                                             # 같은 힘으로 밀어도 핀이 같은 크기로 되민다
            l=112*q;arrow(c,HX+R+22,YL-CH-R,l,AMB,q);arrow(c,HX-CW/2-14,YL-22,-l,BLU,q)
        q=ease((t-11.5)/.5)*(1-ease((t-13.9)/.5))
        if q>0:
            for im,y in((one,YU),(zero,YL)):put(c,im,y-58,q,x=835-im.w/2);put(c,lab,y-208,q*.9,x=835-lab.w/2)
    render('ep22','22','기계공학','자유도  DEGREES OF FREEDOM',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((7,9,22),(28,26,46),700),draw,st)
def music():   # 내림가장조, 한 음에 머물다 움직였다 돌아오는 선율
    from music import make
    make('ep22',[(44,56,60,63),(41,56,60,65),(37,56,61,65),(39,55,58,63),(46,58,61,65),(44,56,60,68)],[(.1,72),(1.4,72),(2.9,72),(5.5,77),(6.3,80),(7.1,77),(8.5,72),(9.4,72),(11.5,77),(12.7,73),(14.5,77),(15.9,75),(17.3,70),(18.8,67),(20.5,73),(21.7,77),(22.6,73),(23.9,70),(25.4,72),(27.2,72)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
