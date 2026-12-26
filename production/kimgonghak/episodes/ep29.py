# EP.29 소성변형 | 사용: python3 ep29.py [정지화면 프레임,쉼표] / music   (시험: 첫 줄을 질문 대신 뜻밖의 문장으로)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('휜다고 다 돌아오진 않습니다.','Not all that bends springs back.'),('금속은 살짝 휘었다 놓으면','Bend metal gently, let go,'),('제 모양을 되찾지만,','and it finds its shape again.'),('한계를 넘겨 휘면 남습니다.','Past its limit, the bend remains:'),('이것이 [[소성변형]]입니다.','this is [[plastic deformation]].'),('깔고 자서 휜 안경다리를','The glasses I had slept on,'),('너는 두 손으로 감싸 쥐고','you held them in both hands'),('조금씩 되펴 주었습니다.','and eased them straight again.'),('나는 얼마나 휘어 있었을까요?','How bent had I been?')]
TS=[0,2.8,5.6,8.4,11.4,14.6,17.4,20.4,23.6,30]
X0,L=190,660
def pts(y,tip,hinge,n=80):
    out=[]
    for i in range(n+1):
        u=i/n
        el=tip[0]*(3*u*u-u**3)/2                      # 끝에 힘을 받는 외팔보의 탄성 처짐
        pl=hinge*max(0,u-.12)/.88 if hinge else 0     # 뿌리 근처 소성 꺾임 뒤는 곧게
        out.append((X0+L*u,y+el+pl))
    return out
def draw_all(st):
    ball=orb(46,(128,142,170),(222,234,255),glow=.35);hand=orb(52,(214,122,36),(255,198,110),glow=1.1,pad=3)
    def strip(c,P,glow):
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
        for w,col in((30,(.34,.40,.56)),(20,(.72,.80,.95)),(5,(.96,.98,1))):
            c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
        if glow>0:
            c.set_operator(C.OPERATOR_ADD);x,y=P[10]
            g=C.RadialGradient(x,y,2,x,y,70);g.add_color_stop_rgba(0,1,.55,.15,.8*glow);g.add_color_stop_rgba(1,1,.4,.05,0);c.set_source(g);c.new_path();c.arc(x,y,70,0,7);c.fill();c.set_operator(C.OPERATOR_OVER)
    def draw(c,fr,S,t,n,want):
        if not want:return
        r1=ease((t-4.6)/.9);r2=ease((t-9.0)/.9)
        # 위: 작게 휘어 놓으면 감쇠하며 제자리
        s=max(0,t-4.6);top=90*(1 if s==0 else math.exp(-2.2*s)*math.cos(9*s))
        # 아래: 크게 휘면 탄성분만 되돌아오고 영구 처짐이 남는다
        fix=ease((t-17.8)/7.2)
        if t<9.0:el,pl=80,170
        else:
            s=t-9.0;el=80*math.exp(-2.2*s)*math.cos(9*s);pl=170
        pl*=1-.93*fix
        for y in(460,760):
            g=C.LinearGradient(X0-90,0,X0,0);g.add_color_stop_rgb(0,.14,.18,.28);g.add_color_stop_rgb(1,.42,.50,.68)
            c.set_source(g);c.rectangle(X0-90,y-62,92,124);c.fill()
        A=pts(460,(top,),0);B=pts(760,(el,),pl)
        strip(c,A,0);strip(c,B,ease((t-10)/1.5)*(1-.6*fix))
        # 처음 모양(점선)
        c.set_source_rgba(.8,.86,1,.30);c.set_line_width(3);c.set_dash([14,14])
        for y in(460,760):c.move_to(X0,y);c.line_to(X0+L,y);c.stroke()
        c.set_dash([])
        for P,u,away in((A,top,r1),(B,el+pl if t<9 else 250,r2)):
            x,y=P[-1]
            yy=(y if away==0 else (460+90 if P is A else 760+250))-61-away*60
            pasteorb(c,ball,x,yy,1-away)
        h=ease((t-16.8)/1.2)*(1-ease((t-26.0)/1.0))
        if h>0:
            x,y=B[56]
            for d in(-1,1):pasteorb(c,hand,x,y+d*(64+(1-ease((t-16.8)/1.2))*140),h)
    render('ep29','29','재료역학','소성변형  PLASTIC DEFORMATION',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((5,8,19),(18,25,47),640),draw,st)
def music():
    from music import make
    make('ep29',[(40,55,59,64),(48,55,60,64),(45,57,60,64),(47,59,63,66),(40,56,59,64),(45,57,61,64)],[(.1,76),(1.4,71),(2.8,74),(4.6,79),(5.8,76),(7.2,72),(8.6,71),(10.1,69),(11.5,72),(13.0,76),(14.6,75),(16.0,71),(17.5,76),(19.0,80),(20.5,83),(22.0,81),(23.7,80),(25.5,76),(27.3,73)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
