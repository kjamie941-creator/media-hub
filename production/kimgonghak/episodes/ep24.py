# EP.24 프리스트레스 | 사용: python3 ep24.py [정지화면 프레임,쉼표] / python3 ep24.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('낱개의 돌이 왜 다리가 될까요?','How do loose blocks make a bridge?'),('돌은 누르는 힘에는 강하지만','Stone is strong when it is squeezed,'),('휘면 아래쪽 틈이 벌어집니다.','but when it bends, gaps open below.'),('그래서 미리 꽉 눌러 둡니다.','So we squeeze it tight beforehand.'),('이것이 [[프리스트레스]]입니다.','This is called [[prestress]].'),('면접을 보러 가던 아침,','The morning of my interview,'),('너는 나를 한 번 꽉 안았습니다.','you hugged me once, tight,'),('긴 하루가 시작되기 전에.','before the long day began.'),('그 힘은 언제까지 남았을까요?','How long did that stay with me?')]
TS=[0,2.8,5.4,8.4,11.4,14.4,17.2,20.4,23.6,30]
NB,BW,BH=9,82,158;YT,CD=650,112              # 돌 개수, 너비, 높이 / 윗면 높이, 강선 깊이(윗면에서)
HALF=NB*BW/2;SUP=HALF-BW/2;R=76              # 받침 위치, 공 반지름
AMB=(1,.70,.30)
# 이음새마다 벌어지는 각은 휨모멘트(가운데 공 하나 → 삼각형 분포)에 비례. 돌은 윗모서리끼리 닿고 아래에서 벌어진다(아래 강선이 당김을 맡음)
JX=np.array([-HALF+BW*(j+1) for j in range(NB-1)]);TH=np.clip(1-np.abs(JX)/SUP,0,1);TH=TH/TH.max()*.150
def sag(t):
    if t<8.5:return .70+.30*ease((t-4.8)/2.8)+.012*math.sin(t*3.1)
    s=t-8.5;return -.035+1.035*math.exp(-1.9*s)*(math.cos(2.6*s)+.73*math.sin(2.6*s)) if s<6 else -.035
def chain(k):    # 돌마다 (왼쪽 윗모서리 x,y, 기울기)
    th=TH*k;a=th.sum()/2;out=[];x=y=0.
    for i in range(NB):
        out.append([x,y,a]);x+=BW*math.cos(a);y+=BW*math.sin(a)
        if i<NB-1:a-=th[i]
    x0=540-x/2;y0=YT-(out[0][1]+BW/2*math.sin(out[0][2]))   # 받침 위의 점을 고정
    return [(p+x0,q+y0,r) for p,q,r in out]
def ballx(t):return 300*ease((t-20.6)/6.4)
def draw_all(st):
    ball=orb(R,(128,142,170),(222,234,255),glow=.45);hand=orb(54,(214,122,36),(255,198,110),glow=1.1,pad=3)
    rs=np.random.default_rng(24);tone=rs.uniform(-.05,.05,NB);sp=[[(rs.uniform(3,BW-3),rs.uniform(3,BH-3),rs.uniform(-1,1),rs.uniform(.8,2.8)) for _ in range(120)] for _ in range(NB)]
    mote=[(rs.uniform(60,1020),rs.uniform(1010,1105),rs.uniform(40,170),rs.uniform(0,6.3)) for _ in range(34)]
    def arrow(c,x,y,l,al):
        if al<=0:return
        s=math.copysign(1,l);c.set_source_rgba(*AMB,al);c.set_line_width(13);c.move_to(x,y);c.line_to(x+l-s*30,y);c.stroke();c.move_to(x+l,y);c.line_to(x+l-s*34,y-22);c.line_to(x+l-s*34,y+22);c.close_path();c.fill()
    def draw(c,fr,S,t,n,want):
        if not want:return
        k=sag(t);B=chain(k);P=ease((t-8.5)/1.5);bx=ballx(t)
        hug=ease((t-17.0)/.9)*(1-ease((t-20.1)/1.0));sq=ease((t-17.6)/.4)*(1-ease((t-19.9)/.5))
        # 골짜기 물빛
        for x,y,w,p in mote:
            g=C.LinearGradient(x-w/2,0,x+w/2,0);a=.16+.12*math.sin(t*1.3+p)
            for q,v in((0,0),(.5,a),(1,0)):g.add_color_stop_rgba(q,.42,.62,.92,v)
            c.set_source(g);c.rectangle(x-w/2+8*math.sin(t*.7+p),y,w,2.4);c.fill()
        # 교각
        for sg in(-1,1):
            xc=540+sg*SUP;g=C.LinearGradient(xc-40,0,xc+40,0)
            for q,v in((0,.16),(.3,.52),(.7,.26),(1,.12)):g.add_color_stop_rgb(q,v*.86,v*.96,v*1.2)
            yt=YT+BH+16;c.set_source(g);c.rectangle(xc-30,yt,60,1000-yt+60);c.fill();c.rectangle(xc-46,yt,92,16);c.fill()
            g=C.LinearGradient(0,940,0,1062);g.add_color_stop_rgba(0,.02,.04,.09,0);g.add_color_stop_rgba(1,.02,.04,.09,1);c.set_source(g);c.rectangle(xc-32,940,64,124);c.fill()
            c.set_source_rgb(.55,.62,.74);c.new_path();c.arc(xc,yt-8,8,0,7);c.fill()
        # 강선: 틈 사이로 보이는 주황 줄
        pt=[]
        for x,y,a in B:
            for u in(0,BW):pt.append((x+u*math.cos(a)-CD*math.sin(a),y+u*math.sin(a)+CD*math.cos(a)))
        # 돌
        for i,(x,y,a) in enumerate(B):
            c.save();c.translate(x,y);c.rotate(a);g=C.LinearGradient(0,0,BW*.5,BH);w=P*(.30+.10*sq+.06*math.sin(t*1.6)*(t>23));v=1+tone[i]*2
            for q,m in((0,.80),(.12,.60),(.6,.44),(1,.32)):g.add_color_stop_rgb(q,min(1,m*v*(.90+.34*w)),m*v*(.96-.02*w),m*v*(1.10-.42*w))
            c.rectangle(.8,0,BW-1.6,BH);c.set_source(g);c.fill()
            for u,q,s,r in sp[i]:c.set_source_rgba(*((1,1,1) if s>0 else (0,0,0)),.05+.15*abs(s));c.new_path();c.arc(u,q,r,0,7);c.fill()
            c.rectangle(1.8,1,BW-3.6,BH-2);c.set_source_rgba(.92,.96,1,.60);c.set_line_width(2);c.stroke();c.restore()
        # 강선은 돌 속을 지난다: 속은 옅게, 틈에서는 또렷하게
        c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_BUTT)
        for lw,al in((26,.10),(9,.34+.46*P)):
            c.new_path();c.move_to(*pt[0]);[c.line_to(*q) for q in pt[1:]];c.set_source_rgba(*AMB,al);c.set_line_width(lw);c.stroke()
        for j in range(1,NB):
            c.move_to(*pt[2*j-1]);c.line_to(*pt[2*j]);c.set_source_rgb(1,.80,.46);c.set_line_width(9);c.stroke()
        # 이음새 응력: 미리 누른 힘 + 공의 휨. 어디서나 누름으로 남는다
        if P>.02:
            c.set_operator(C.OPERATOR_ADD);load=.62
            for j in range(1,NB):
                x,y,a=B[j];s=JX[j-1];M=load*((SUP-bx)*(SUP+s) if s<bx else (SUP+bx)*(SUP-s))/(SUP*SUP) if abs(bx)<SUP else 0
                c.save();c.translate(x,y);c.rotate(a);g=C.LinearGradient(-26,0,26,0)
                for d in range(12):
                    z=(d+.5)/12*2-1;sig=max(0,.92+.25*sq-M*z*.95+.0*z);q=P*(.10+.34*sig)
                    g=C.LinearGradient(-24,0,24,0);g.add_color_stop_rgba(0,*AMB,0);g.add_color_stop_rgba(.5,*AMB,min(1,q));g.add_color_stop_rgba(1,*AMB,0);c.set_source(g);c.rectangle(-24,d*BH/12,48,BH/12);c.fill()
                c.restore()
            c.set_operator(C.OPERATOR_OVER)
        # 양 끝 정착판과 너트, 당겨져 나온 강선 꼬리
        tail=20+52*P
        for sg,(x,y),a in((-1,pt[0],B[0][2]),(1,pt[-1],B[-1][2])):
            c.save();c.translate(x,y);c.rotate(a)
            c.set_source_rgb(1,.80,.46);c.rectangle(0 if sg>0 else -34-tail,-5,34+tail,10);c.fill()
            g=C.LinearGradient(0,-46,0,46);g.add_color_stop_rgb(0,.88,.93,1);g.add_color_stop_rgb(1,.28,.34,.46);c.set_source(g);c.rectangle(2 if sg>0 else -18,-46,16,92);c.fill();c.rectangle(18 if sg>0 else -36,-17,18,34);c.fill();c.restore()
        # 공
        i=min(NB-1,max(0,int((bx+HALF)/BW)));x,y,a=B[i];u=bx+HALF-i*BW;X=x+u*math.cos(a);Y=y+u*math.sin(a)
        pasteorb(c,ball,540+bx,Y-R-1)
        # 미리 누르는 힘(양쪽 크기 같음)
        e=ease((t-8.4)/.5)*(1-ease((t-13.6)/.7))
        for sg in(-1,1):arrow(c,540+sg*(HALF+134),YT+CD-66,-sg*(88+6*math.sin(t*4)),e)
        # 꽉 안는 두 손
        if hug>0:
            for sg in(-1,1):
                xx=540+sg*(HALF+18+54+(1-ease((t-17.0)/.75))*150+ease((t-20.1)/1.0)*150);yy=YT+CD-30
                c.set_operator(C.OPERATOR_ADD);pasteorb(c,hand,xx,yy,hug*.45*sq);c.set_operator(C.OPERATOR_OVER);pasteorb(c,hand,xx,yy,hug)
    render('ep24','24','재료역학','프리스트레스  PRESTRESS',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  흔들리던 책장 뒤의 나무',background((4,9,20),(16,27,48),680),draw,st)
def music():   # 사단조 → 내림나장조
    from music import make
    make('ep24',[(43,58,62,67),(39,58,63,67),(41,57,60,65),(34,58,62,65),(39,55,58,65),(46,58,62,69)],[(.1,74),(1.6,70),(2.9,67),(4.1,69),(5.5,70),(7.2,67),(8.5,79),(10.0,77),(11.5,74),(13.0,72),(14.5,70),(15.8,74),(17.3,82),(19.0,81),(20.5,77),(22.0,75),(23.7,74),(25.6,72),(27.4,70)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
