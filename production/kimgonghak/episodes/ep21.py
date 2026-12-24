# EP.21 각운동량 보존 | 사용: python3 ep21.py [정지화면 프레임,쉼표] / python3 ep21.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
LINES=[('아무도 안 밀었는데 왜 빨라질까?','No one pushed. Why is it faster?'),('밖에서 돌리거나 막지 않을 때','With nothing outside to turn or slow it,'),('안으로 모이면 더 빨리 돕니다.','whatever draws in spins faster.'),('[[각운동량]]은 그대로여서입니다.','Its [[angular momentum]] stays the same.'),('원이 작아지면 한 바퀴도 짧아지죠.','Smaller circle, shorter lap.'),('달력의 마지막 장 앞에서','At the last page of the calendar,'),('올해 만난 이름을 세어 봤습니다.','I counted the people I’d seen this year.'),('손가락이 몇 개 남았습니다.','I had fingers left over.'),('그래서 이렇게 빨랐던 걸까요?','Is that why it went so fast?')]
TS=[0,2.8,5.4,8.3,11.4,14.4,17.2,20.7,23.8,30]
CX,CY,SQ,NB=540,700,.40,10     # 회전면 중심, 기울여 본 비율, 구슬 수
I0=.10*400**2;LL=.115*2*math.pi*(400**2+I0)   # 가운데 몸체의 관성모멘트, 일정한 각운동량
def rad(t):       # 구슬이 도는 반지름
    k=[(0,400),(.25,400),(2.5,170),(2.9,170),(5.0,400),(5.7,400),(7.9,170),(8.7,170),(10.2,330),(11.5,330),(13.0,165),(14.2,165),(16.4,400),(23.6,400),(27.6,165),(31,165)]
    for (a,x),(b,y) in zip(k,k[1:]):
        if a<=t<=b:return x+(y-x)*ease((t-a)/(b-a))
    return k[-1][1]
FN=8;TT=np.arange(-2*30*FN,900*FN+1)/(30*FN);RR=np.array([rad(max(0,q)) for q in TT])
OM=LL/(RR**2+I0);PH=np.concatenate([[0],np.cumsum((OM[1:]+OM[:-1])/2)/(30*FN)])   # 각속도 = L / I 적분
def draw_all(st):
    R=25;silver=orb(R,(96,130,186),(196,220,255),glow=.75);gold=orb(R,(216,128,40),(255,204,116),glow=1.0,pad=3);dim=orb(R,(34,46,70),(92,116,156),hi=.25,glow=.12)
    core=orb(48,(176,190,214),(236,244,255),hi=.8,glow=.55)
    LIT=[0,3,6,1,8,4,7]     # 17.2초부터 하나씩 켜지는 일곱
    def P(r,a,z=0):return CX+r*math.cos(a),CY-z-r*SQ*math.sin(a)   # 위에서 볼 때 반시계 방향
    fing=ease
    def draw(c,fr,S,t,n,want):
        if not want:return
        i0=(n+60)*FN;r=RR[i0];ph=PH[i0]
        vA=ease((t-14.3)/.8)            # 일상 장면
        # 바깥 큰 원(처음의 너비) - 비교용
        c.save();c.translate(CX,CY);c.scale(1,SQ);c.new_path();c.arc(0,0,400,0,2*math.pi);c.restore();c.set_source_rgba(.5,.64,.86,.26);c.set_line_width(2);c.set_dash([3,11]);c.stroke();c.set_dash([])
        # 회전면의 빛
        c.save();c.translate(CX,CY);c.scale(1,SQ);g=C.RadialGradient(0,0,10,0,0,r+70);w=OM[i0]/OM.max()
        g.add_color_stop_rgba(0,.36,.50,.85,.20+.30*w);g.add_color_stop_rgba(.75,.16,.28,.55,.10+.16*w);g.add_color_stop_rgba(1,.1,.2,.4,0);c.set_operator(C.OPERATOR_ADD);c.set_source(g);c.arc(0,0,r+70,0,7);c.fill();c.restore();c.set_operator(C.OPERATOR_OVER)
        # 달력 한 장: 회전면 아래 바닥
        if vA>0:
            def F(u,v):  # u:-1..1, v:0..1  바닥에 누운 종이
                s=.80+.20*v;return CX+u*300*s,942+v*150
            c.set_source_rgba(.92,.88,.80,.10*vA);c.new_path()
            for q in((-1.06,-.06),(1.06,-.06),(1.06,1.06),(-1.06,1.06)):c.line_to(*F(*q))
            c.close_path();c.fill_preserve();c.set_source_rgba(.92,.88,.80,.55*vA);c.set_line_width(2);c.stroke()
            for j in range(5):
                for i in range(7):
                    day=j*7+i-1   # 2026년 12월 1일은 화요일(일요일 시작)
                    if not 1<=day-0<=31:continue
                    u0,u1=-1+i*2/7+.03,-1+(i+1)*2/7-.03;v0,v1=j/5+.03,(j+1)/5-.03;c.new_path()
                    for q in((u0,v0),(u1,v0),(u1,v1),(u0,v1)):c.line_to(*F(*q))
                    c.close_path();last=day==31
                    c.set_source_rgba(*((1,.72,.32) if last else (.72,.78,.90)),(.95 if last else .32)*vA);c.fill()
        # 꼬리
        c.set_operator(C.OPERATOR_ADD);c.set_line_cap(C.LINE_CAP_BUTT);K=int(FN*30*.34)
        def lit(b):
            if t<17:return 0.
            return ease((t-17.35-.44*LIT.index(b))/.4) if b in LIT else 0.
        for b in range(NB):
            l=lit(b);col=(1,.62,.24) if (l>.5 or (b==0 and t<14.4)) else (.36,.58,1);dk=1-.8*ease((t-20.7)/.8)*(b not in LIT);A0=b*2*math.pi/NB
            pts=[P(RR[i0-j],PH[i0-j]+A0) for j in range(0,K,4)]
            for j,(p,q) in enumerate(zip(pts,pts[1:])):
                u=1-j/(len(pts)-1);c.set_source_rgba(*col,.42*u*u*dk);c.set_line_width(4+30*u);c.move_to(*p);c.line_to(*q);c.stroke()
        c.set_operator(C.OPERATOR_OVER)
        # 각운동량 벡터(길이 일정) - 오른손 법칙으로 위쪽
        def body():
            g=C.LinearGradient(CX-9,0,CX+9,0);g.add_color_stop_rgb(0,.34,.40,.52);g.add_color_stop_rgb(.35,.95,.97,1);g.add_color_stop_rgb(1,.28,.33,.44)
            c.set_source(g);c.rectangle(CX-7,CY-150,14,300);c.fill();pasteorb(c,core,CX,CY)
        beads=sorted(range(NB),key=lambda b:-math.sin(ph+b*2*math.pi/NB));done=False
        for b in beads+[None]:
            s=math.sin(ph+b*2*math.pi/NB) if b is not None else -9
            if not done and s<0:body();done=True
            if b is None:continue
            a=ph+b*2*math.pi/NB;x,y=P(r,a);c.set_source_rgba(.80,.87,.97,.55-.2*s);c.set_line_width(3.2);x0,y0=P(44,a);c.move_to(x0,y0);c.line_to(x,y);c.stroke()
            k=1-.13*s;c.save();c.translate(x,y);c.scale(k,k);l=lit(b)
            un=ease((t-20.7)/.8)*(b not in LIT)
            if t<14.4 and b==0:pasteorb(c,gold,0,0)
            else:
                g0=1-ease((t-14.4)/.8) if b==0 else 0
                pasteorb(c,dim,0,0);pasteorb(c,silver,0,0,(1-l)*(1-un));pasteorb(c,gold,0,0,max(l,g0))
            c.restore()
        e=ease((t-8.4)/.7)*(1-ease((t-13.9)/.5))
        if e>0:
            y0,y1=CY-60,CY-60-300*ease((t-8.4)/1.0)
            for lw,al in((34,.10),(22,.18),(11,1)):
                c.set_source_rgba(1,.76,.36,al*e);c.set_line_width(lw);c.move_to(CX,y0);c.line_to(CX,y1+34);c.stroke()
            c.move_to(CX,y1);c.line_to(CX-23,y1+40);c.line_to(CX+23,y1+40);c.close_path();c.fill()
    render('ep21','21','동역학','각운동량 보존  ANGULAR MOMENTUM',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((3,8,20),(16,22,56),690),draw,st)
def music():   # D 장조, 뒤로 갈수록 음 간격이 좁아진다
    from music import make
    make('ep21',[(38,57,62,66),(47,59,62,66),(43,55,59,62),(45,57,61,64),(40,55,59,64),(38,57,62,69)],[(.1,78),(1.2,81),(2.1,83),(2.9,81),(5.5,79),(7.0,78),(8.4,74),(11.5,76),(12.9,73),(14.5,69),(17.4,71),(19.0,74),(20.8,73),(23.9,78),(25.2,79),(26.2,81),(27.0,83),(27.7,86)],None)
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
