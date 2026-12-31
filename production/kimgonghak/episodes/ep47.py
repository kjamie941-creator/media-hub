# EP.47 세차운동: 도는 팽이는 기울어도 축이 원을 그리고, 멈춘 팽이는 쓰러진다
from common35 import *
L=330;FL=930
def top(c,x,th,ph,col,spin,sp):
    ax=(math.sin(th)*math.cos(ph),-math.cos(th)+.22*math.sin(th)*math.sin(ph))
    nx,ny=-ax[1],ax[0]
    at=lambda d,w:(x+ax[0]*d+nx*w,FL+ax[1]*d+ny*w)
    ell=[at(200+38*math.sin(a),150*math.cos(a)) for a in np.linspace(0,2*math.pi,48)]
    poly(c,[at(0,0),at(200,150),at(200,-150)],col,.55);poly(c,ell,col,.95)
    line(c,ell+ell[:1],SILVER,6,.9);line(c,[at(200,0),at(L,0)],SILVER,20)
    for j in range(4):
        a=spin+j*math.pi/2
        if sp:
            for m in range(5):
                b=a-m*.13;disc(c,*at(200+28*math.sin(b),112*math.cos(b)),14,GOLD,.8-m*.15)
        else:disc(c,*at(200+28*math.sin(a),112*math.cos(a)),15,(.16,.22,.36))
    disc(c,x,FL,11,SILVER)
st=[0.30,0.0]
def draw(c,fr,S,t,n,want):
    if t>7.0 and st[0]<0.96:
        st[1]+=3.2*math.sin(st[0])/30;st[0]=min(0.96,st[0]+st[1]/30)
        if st[0]>=0.96 and st[1]>.6:st[0]=0.9599;st[1]=-st[1]*.25
    if not want:return
    line(c,[(70,FL+12),(1010,FL+12)],DIM,9)
    ph=2*math.pi*t/6.0+.6;th=.36
    top(c,340,st[0],math.pi,SILVER[:],0.5,False)
    # 도는 팽이의 축 끝이 그린 원
    pts=[]
    for i in range(90):
        p=ph-(2*math.pi*min(1,max(0,(t-9)/6)))*i/89
        pts.append((760+L*math.sin(th)*math.cos(p),FL+L*(-math.cos(th)+.22*math.sin(th)*math.sin(p))))
    if t>9:line(c,pts,ORANGE,9,.75,(2,22))
    top(c,760,th,ph,(.92,.52,.22),t*14,True)
run(47,'동역학 · 세차운동','PRECESSION',[('마음이 한쪽으로 기운 날,','On a day I lean to one side,'),('꼭 쓰러져야 할까요?','must I fall?'),('멈춰 있는 팽이는','A top standing still'),('기울면 바로 쓰러지지만,','topples once it tilts.'),('돌면 원을 그립니다. [[세차]]','A spinning one circles instead: [[precession]].'),('아무것도 하기 싫던 아침,','A morning I wanted to do nothing,'),('이불부터 개고','I folded the blanket'),('물 한 잔을 마셨습니다.','and drank a glass of water.'),('오늘은 그거면 될까요?','Is that enough for today?')],'인생역학  ·  김공학',background(*NAVY,760),draw,
 [(36,55,60,64),(45,57,60,64),(41,57,60,65),(43,55,59,62),(36,55,60,64),(36,55,60,64)],[(0.1,64),(3.0,67),(6.0,69),(7.6,62),(9.2,72),(12.2,74),(15.2,76),(18.0,74),(20.8,72),(23.8,76),(26.4,79)])
