# EP.44 관성모멘트
from common35 import *
hand=orange(44)
th=[0.0,0.0];om=[0.0,0.0];I=[1.0,3.6]
def draw(c,fr,S,t,n,want):
    dt=1/30
    for i in range(2):
        if 3<t<6: om[i]+=2.6/I[i]*dt                        # 같은 힘, 같은 시간
        if 11<t<16 and i==1: om[1]=min(om[0]+0,om[1]+1.2*dt) if om[1]<om[0] else om[1]
        if t>=16: om[i]=max(0,om[i]-.9/I[i]*dt)             # 같은 마찰
        th[i]+=om[i]*dt
    if 6<=t<11:om[0]=om[0]
    if not want:return
    for i,(x,y) in enumerate(((290,560),(750,860))):
        R=215
        ring(c,x,y,R,SILVER,16);disc(c,x,y,22,SILVER)
        for k in range(6):
            a=th[i]+k*math.pi/3
            line(c,[(x,y),(x+R*math.cos(a),y+R*math.sin(a))],DIM,8)
        rr=62 if i==0 else R
        for k in range(6):
            a=th[i]+k*math.pi/3
            sweep=min(1.0,om[i]*.3)
            if sweep>.03:
                c.set_line_width(14);c.set_source_rgba(*ORANGE,.35);c.new_sub_path();c.arc(x,y,rr,a-sweep,a);c.stroke()
            disc(c,x+rr*math.cos(a),y+rr*math.sin(a),27,ORANGE if k==0 else (.82,.60,.40))
    if 2.6<t<6.4:
        a=ease((t-2.6)/.4)*(1-ease((t-6)/.4))
        arrow(c,(200,320),(380,320),GOLD,a,12);arrow(c,(660,620),(840,620),GOLD,a,12)
    if 10.6<t<16.5:
        a=ease((t-10.6)/.5)*(1-ease((t-16)/.5))
        pasteorb(c,hand,750+255*math.cos(th[1]),860+255*math.sin(th[1]),a)
run(44,'동역학 · 관성모멘트','MOMENT OF INERTIA',[('남들은 벌써 도는데', 'Others are already spinning.'), ('왜 나만 늦을까요?', 'Why am I so slow?'), ('무게가 바깥에 있는 바퀴는', 'A wheel weighted at the rim'), ('시작이 느린 대신', 'is slow to start,'), ('쉽게 안 멈춥니다. [[관성모멘트]]', 'but slow to stop: [[inertia]].'), ('남과 비교하다 지친 새해,', 'A new year, tired of comparing.'), ('너는 재촉하는 대신', 'Instead of rushing me,'), ('가만히 밀어 주었습니다.', 'you gave a gentle push.'), ('내 속도여도 괜찮을까요?', 'Is my own pace okay?')],'인생역학  ·  김공학',background(*NAVY,700),draw,
 [(43,59,62,67),(40,55,59,64),(36,55,60,64),(38,54,57,62),(36,55,60,64),(43,59,62,67)],[(0.1,71),(3.0,74),(6.0,71),(9.0,76),(11.0,79),(13.5,81),(16.0,83),(18.0,79),(20.8,76),(23.8,74),(26.0,72),(27.6,71)])
