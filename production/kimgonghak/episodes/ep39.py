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
run(39,'물질전달 · 확산','DIFFUSION',[('이 잉크 한 방울은','This single drop of ink,'),('어디로 갈까요?','where will it go?'),('알갱이는 제멋대로 움직이다','Its particles wander at random'),('넓게 퍼져 갑니다. [[확산]]','and spread out: [[diffusion]].'),('저절로 다시 모이긴 어렵습니다.','They hardly ever regather.'),('오래 산 동네를 떠나던 날,','The day I left my old street,'),('옆집이 화분을 건넸습니다.','my neighbor gave me a plant.'),('새 창가에 놓아 봅니다.','I set it by a new window.'),('동네는 사라진 걸까요?','Is the neighborhood gone?')],'다음 편  ·  동기화',background(*NAVY,720),draw,
 [(41,57,60,65),(40,55,59,64),(38,57,62,65),(36,55,60,64),(45,57,60,64),(43,55,59,62)],[(0.1,72),(3.6,84),(6.0,81),(9.0,79),(12.2,76),(15.2,74),(18.0,76),(20.8,72),(23.8,79),(26.0,77),(27.6,76)])
