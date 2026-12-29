# EP.36 무게중심
from common35 import *
w=orange(62);p=silver(70)
TH=math.radians(17);BW,BH=230,620
def draw(c,fr,S,t,n,want):
    if not want:return
    O=np.array([520,1040.])           # 아래 모서리(회전 축)
    u=np.array([math.sin(TH),-math.cos(TH)]);r=np.array([math.cos(TH),math.sin(TH)])
    L=O-r*BW
    k=ease((t-9)/4.5)
    s=.86-.73*k                        # 추의 높이 비율
    Wp=O-r*BW/2+u*BH*s
    body=O-r*BW/2+u*BH*.5
    G=(Wp*2+body)/3                    # 무게중심
    line(c,[(120,1062),(960,1062)],DIM,10)
    poly(c,[L,O,O+u*BH,L+u*BH],(.20,.29,.45))
    line(c,[L,O,O+u*BH,L+u*BH,L],SILVER,8)
    line(c,[(L[0],1085),(O[0],1085)],SILVER,12,.9)
    # 버팀대: 무게중심이 안으로 들어온 뒤 빠짐
    f=ease((t-14.5)/2.2)
    a=O+u*BH*.75
    end=np.array([a[0]+190,1040.])
    tip=a*(1-f)+np.array([end[0]+210,1025])*f
    line(c,[tip,end],(.62,.68,.80),20)
    pasteorb(c,w,*Wp)
    inside=G[0]<O[0]
    col=GOLD if inside else (1,.45,.40)
    line(c,[G,(G[0],1085)],col,6,1,(16,12));disc(c,G[0],G[1],17,col);disc(c,G[0],1085,13,col)
    if t>18:pasteorb(c,p,830,985,ease((t-18)/1.5))
run(36,'공학역학 · 무게중심','CENTER OF GRAVITY',[('이렇게 기울었는데','Leaning this far,'),('왜 안 넘어질까요?','why doesn’t it fall?'),('무게의 중심에서 내린 선이','If the line from its [[center]]'),('바닥 안에 있으면 섭니다.','lands inside the base, it stands.'),('그 점이 [[무게중심]]입니다.','That is the [[center of gravity]].'),('안 맞는 일을 하던 날,','On a day that didn’t fit me,'),('누군가 점심을 챙겨','someone brought me lunch'),('맞은편에 앉았습니다.','and sat across from me.'),('내 중심은 어디쯤일까요?','Where does my center rest?')],'다음 편  ·  담금질과 뜨임',background(*NAVY,700),draw,
 [(36,55,60,64),(41,57,60,65),(45,57,60,64),(43,55,59,62),(41,57,60,65),(36,55,60,64)],[(0.1,67),(3.0,72),(6.0,76),(7.6,74),(9.0,72),(12.2,79),(15.2,76),(18.0,81),(20.8,79),(23.8,76),(26.0,74),(27.6,72)])
