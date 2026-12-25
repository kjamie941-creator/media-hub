# EP.25 트러스 | 사용: python3 ep25.py [정지화면 프레임,쉼표] / python3 ep25.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('네모난 틀은 왜 기울어질까요?','Why does a square frame lean?'),('네 변의 길이는 그대로인데','Its four sides never change length,'),('이음새가 돌며 쓰러집니다.','yet the joints turn, and it folds.'),('대각선 하나를 이어 주면','Fix one diagonal across it, and'),('삼각형 뼈대, [[트러스]]가 됩니다.','it is all triangles now: a [[truss]].'),('이사한 첫날 밤, 너는','My first night in the new place,'),('흔들리던 책장 뒤에','behind my wobbly bookshelf,'),('나무 하나를 비스듬히 댔습니다.','you fixed a single slanted board.'),('흔들리던 건 책장이었을까요?','Was it the shelf that was shaking?')]
TS=[0,2.8,5.4,8.4,11.4,14.4,17.2,20.4,23.6,30]
X0,Y0,WW,HH=240,1062,560,600;RB=52            # 왼쪽 아래 모서리, 너비, 높이
LV=[0,200,400,600]                            # 선반 높이
AMB=(1,.72,.32);BLU=(.55,.80,1)
def lean(t):       # 기울어진 각(라디안). 네 변 길이는 언제나 같다
    if t<8.4:a=8.5+1.3*math.sin(t*2.3)*(1-ease((t-5)/1))+8.5*ease((t-5.2)/2.6)
    else:a=17*(1-ease((t-8.7)/1.5))
    return math.radians(a)
def draw_all(st):
    P=lambda u,h,a:(X0+u+h*math.sin(a),Y0-h*math.cos(a))
    sil=orb(RB,(128,142,170),(222,234,255),glow=.45);amb=orb(RB,(214,122,36),(255,198,110),glow=1.0,pad=3)
    rs=np.random.default_rng(25);cols=[(.34,.44,.62),(.24,.34,.52),(.46,.54,.68),(.62,.66,.74),(.28,.40,.48),(.40,.36,.52)]
    books=[];
    for lv in(0,1,2):
        x=34 if lv!=1 else 60;k=0
        while x<WW-(60 if lv!=1 else 40):
            w=rs.uniform(26,46);books.append((lv,x,w,rs.uniform(112,166),cols[rs.integers(6)],len(books)));x+=w+1.5;k+=1
    first={b[5] for b in books if b[0]==1 and b[1]<240}|{b[5] for b in books if b[0]==0 and b[1]>370}   # 처음부터 꽂혀 있던 몇 권
    rest=[b[5] for b in books if b[5] not in first];when={i:14.6+.115*j for j,i in enumerate(rest)}
    def board(c,p,q,w,c1,c2,grain=0,ed=(.9,.95,1,.5)):
        L=math.hypot(q[0]-p[0],q[1]-p[1]);c.save();c.translate(*p);c.rotate(math.atan2(q[1]-p[1],q[0]-p[0]))
        g=C.LinearGradient(0,-w/2,0,w/2);g.add_color_stop_rgb(0,*c1);g.add_color_stop_rgb(1,*c2);c.set_source(g);c.rectangle(-w*.4,-w/2,L+w*.8,w);c.fill_preserve();c.set_source_rgba(*ed);c.set_line_width(1.8);c.stroke()
        r2=np.random.default_rng(grain)
        for _ in range(int(L/22) if grain else 0):c.set_source_rgba(0,0,0,r2.uniform(.06,.2));c.rectangle(r2.uniform(0,L-60),r2.uniform(-w/2+2,w/2-3),r2.uniform(30,120),1.4);c.fill()
        c.restore()
    def pin(c,x,y,hot=0):
        c.new_path();c.arc(x,y,11,0,7);c.set_source_rgb(.74+.26*hot,.80,.92-.5*hot);c.fill();c.new_path();c.arc(x,y,4.5,0,7);c.set_source_rgb(.10,.13,.20);c.fill()
    def draw(c,fr,S,t,n,want):
        if not want:return
        a=lean(t);fix=ease((t-9.5)/1.0);warm=ease((t-17.0)/2.5)
        # 바닥
        c.save();c.translate(540,Y0+16);c.scale(1,.10);g=C.RadialGradient(0,0,20,0,0,560);g.add_color_stop_rgba(0,.36+.34*warm,.40,.50-.22*warm,.55);g.add_color_stop_rgba(1,.2,.25,.35,0);c.set_source(g);c.new_path();c.arc(0,0,560,0,7);c.fill();c.restore()
        # 뒤에서 번지는 따뜻한 빛
        if warm>0:
            g=C.RadialGradient(540,720,40,540,720,520);g.add_color_stop_rgba(0,.80,.42,.16,.34*warm*(.92+.08*math.sin(t*1.3)));g.add_color_stop_rgba(1,.4,.2,.1,0);c.set_operator(C.OPERATOR_ADD);c.set_source(g);c.rectangle(0,280,W,830);c.fill();c.set_operator(C.OPERATOR_OVER)
        # 삼각형 두 개
        tri=ease((t-11.2)/.7)*(1-.72*ease((t-14.2)/1))
        if tri>0:
            for pts,al in((((0,0),(WW,HH),(0,HH)),.20),(((0,0),(WW,0),(WW,HH)),.11)):
                c.new_path();[ (c.line_to if i else c.move_to)(*P(*p,a)) for i,p in enumerate(pts)];c.close_path();c.set_source_rgba(1,.62,.24,al*tri);c.fill()
        # 책
        for lv,x,w,h,col,i in books:
            q=1 if i in first else ease((t-when[i])/.45)
            if q<=0:continue
            bx,by=P(x,LV[lv]+12,a);c.save();c.translate(bx,by-(1-q)*46);c.rotate(a)
            c.push_group();k=.92+.25*warm;g=C.LinearGradient(0,0,w,0)
            for p,m in((0,.55),(.3,1.1),(1,.62)):g.add_color_stop_rgb(p,*(min(1,v*m*k*(1+z*warm)) for v,z in zip(col,(.35,.05,-.25))))
            c.set_source(g);c.rectangle(0,-h,w,h);c.fill();c.set_source_rgba(.95,.90,.75,.5);c.rectangle(3,-h*.84,w-6,3);c.rectangle(3,-h*.80,w-6,1.6);c.fill();c.pop_group_to_source();c.paint_with_alpha(q);c.restore()
        # 틀: 기둥 둘, 선반 넷
        hi=ease((t-2.9)/.5)*(1-ease((t-5.3)/.5))
        c1,c2=(.74+.12*warm,.78,.86-.14*warm),(.30+.08*warm,.35,.45-.08*warm)
        for h in LV:board(c,P(0,h,a),P(WW,h,a),24,c1,c2,int(h)+3)
        for u in(0,WW):board(c,P(u,0,a),P(u,HH,a),26,c1,c2,u+7)
        if hi>0:
            c.set_line_cap(C.LINE_CAP_ROUND)
            for lw,al in((26,.16),(6,.95)):
                c.new_path();[(c.line_to if i else c.move_to)(*P(*p,a)) for i,p in enumerate(((0,0),(WW,0),(WW,HH),(0,HH)))];c.close_path();c.set_source_rgba(*BLU,al*hi);c.set_line_width(lw);c.stroke()
        # 대각선 길이만 달라진다: 하나는 길어지고 하나는 짧아진다
        q=ease((t-5.3)/.5)*(1-ease((t-9.3)/.6))
        if q>0:
            for p1,p2,col in(((0,0),(WW,HH),AMB),((WW,0),(0,HH),BLU)):
                c.set_line_cap(C.LINE_CAP_BUTT);c.set_dash([16,13]);c.set_source_rgba(*col,.95*q);c.set_line_width(6);c.move_to(*P(*p1,a));c.line_to(*P(*p2,a));c.stroke();c.set_dash([])
        # 비스듬히 대는 나무: 틀이 바로 선 뒤에 맞춰 들어온다
        if fix>0:
            e=1-ease((t-9.5)/1.0);ox,oy=-70*e,90*e;p=P(0,0,a);r=P(WW,HH,a)
            push=ease((t-11.7)/.35)*(1-ease((t-13.7)/.5));gl=.35*push+.30*ease((t-20.4)/.8)+.12*math.sin(t*1.7)*ease((t-23.6)/1)
            c.push_group()
            if gl>0:
                c.set_line_cap(C.LINE_CAP_ROUND)
                for lw in(84,62,46):c.set_source_rgba(1,.58,.20,.22*gl);c.set_line_width(lw);c.move_to(*p);c.line_to(*r);c.stroke()
            board(c,(p[0]+ox,p[1]+oy),(r[0]+ox,r[1]+oy),34,(1,.76,.40),(.74,.42,.16),99,(1,.92,.72,.8));c.pop_group_to_source();c.paint_with_alpha(fix)
        for h in LV:
            for u in(0,WW):pin(c,*P(u,h,a),ease((t-10.5)/.3) if (u,h) in((0,0),(WW,HH)) else 0)
        z=(t-10.5)/.6
        if 0<z<1:
            for p in((0,0),(WW,HH)):x,y=P(*p,a);c.new_path();c.arc(x,y,14+60*z,0,7);c.set_source_rgba(1,.85,.55,.8*(1-z));c.set_line_width(4);c.stroke()
        # 버팀 확인: 옆에서 밀어도 그대로
        e=ease((t-11.6)/.4)*(1-ease((t-13.7)/.5))
        if e>0:
            x,y=P(0,HH,a);x-=30;l=120+8*math.sin(t*5);c.set_source_rgba(*BLU,e);c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(13);c.move_to(x-l,y);c.line_to(x-30,y);c.stroke();c.move_to(x,y);c.line_to(x-34,y-22);c.line_to(x-34,y+22);c.close_path();c.fill()
        # 위에 놓인 은색 공: 선반은 늘 수평이라 기운 틀과 함께 밀려간다
        bx,by=P(150,HH,a);pasteorb(c,sil,bx,by-12-RB)
        # 주황 공(너): 기운 기둥을 밀어 세우고, 끝에는 곁에 와 앉는다
        if t>7.7:
            x,y=P(WW,HH*.80,a);come=1-ease((t-7.7)/.8);x1=x+13+RB+190*come
            m=ease((t-14.9)/2.2);tx,ty=P(150+2*RB+6,HH,0);ty-=12+RB
            xx=x1*(1-m)+tx*m;yy=y*(1-m)+ty*m-120*math.sin(math.pi*m)
            pasteorb(c,amb,xx,yy,ease((t-7.7)/.5))
    render('ep25','25','정역학','트러스  TRUSS',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'다음 편  ·  영하에도 얼지 않은 물',background((6,9,19),(20,26,44),700),draw,st)
def music():   # 마장조
    from music import make
    make('ep25',[(40,56,59,64),(37,56,61,64),(45,57,61,64),(47,57,59,66),(44,56,59,64),(40,56,59,68)],[(.1,71),(.9,68),(1.7,71),(2.9,73),(4.2,69),(5.5,68),(7.0,64),(8.5,76),(9.6,78),(10.6,80),(11.5,83),(13.2,78),(14.5,76),(16.0,73),(17.3,75),(18.7,71),(20.5,80),(22.0,78),(23.7,76),(25.3,75),(27.3,76)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
