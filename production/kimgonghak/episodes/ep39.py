# EP.39 확산
from common35 import *
rs=np.random.default_rng(39);N=420
ang=rs.uniform(0,2*np.pi,N);rad=np.sqrt(rs.uniform(0,1,N))*62
P=np.c_[540+rad*np.cos(ang),560+rad*np.sin(ang)]
drop=orange(70);pot=silver(46)
def refl(v,a,b):
    v=np.where(v<a,2*a-v,v);return np.where(v>b,2*b-v,v)
def draw(c,fr,S,t,n,want):
    if t>3.6:
        s=13*ease((t-3.6)/1.5)
        P[:]+=rs.normal(0,s,P.shape)
        P[:,0]=refl(P[:,0],140,940);P[:,1]=refl(P[:,1],450,1070)
    if not want:return
    line(c,[(120,400),(120,1090),(960,1090),(960,400)],SILVER,12)
    poly(c,[(126,430),(954,430),(954,1084),(126,1084)],(.30,.50,.80),.14)
    line(c,[(126,430),(954,430)],BLUE,4,.7)
    if t<3.6:
        y=330+230*min(1,max(0,(t-2.2)/1.4))**2
        pasteorb(c,drop,540,y)
    else:
        for x,y in P:disc(c,x,y,9,ORANGE,.85)
    if t>19.5:pasteorb(c,pot,880,340,ease((t-19.5)/1.5))
run(39,'물질전달 · 확산','DIFFUSION',[('조용해진 단톡방,', 'The group chat went quiet.'), ('우리는 멀어진 걸까요?', 'Have we drifted apart?'), ('잉크 한 방울을 떨어뜨리면', 'Let one drop of ink fall,'), ('넓게 퍼져 갑니다. [[확산]]', 'and it spreads: [[diffusion]].'), ('옅어져도 사라지진 않습니다.', 'Fainter, but not gone.'), ('다들 바빠진 어느 밤,', 'One night, everyone busy,'), ('오랜만에 뜬 알림 하나,', 'one notification lit up:'), ('“잘 지내?”', '“You doing okay?”'), ('멀어져도 남는 게 있을까요?', 'Does something stay, even apart?')],'다음 편  ·  동기화',background(*NAVY,720),draw,
 [(41,57,60,65),(40,55,59,64),(38,57,62,65),(36,55,60,64),(45,57,60,64),(43,55,59,62)],[(0.1,72),(3.6,84),(6.0,81),(9.0,79),(12.2,76),(15.2,74),(18.0,76),(20.8,72),(23.8,79),(26.0,77),(27.6,76)])
