# EP.41 사이펀
from common35 import *
buyer=silver(52)
def along(pts,f):
    L=[np.linalg.norm(np.subtract(b,a)) for a,b in zip(pts,pts[1:])];s=f*sum(L);out=[pts[0]]
    for (a,b),l in zip(zip(pts,pts[1:]),L):
        if s>=l:out.append(b);s-=l
        else:out.append(tuple(np.add(a,np.subtract(b,a)*(s/l))));break
    return out
TUBE=[(360,850),(360,420),(400,380),(600,380),(640,420),(640,1000)]
def draw(c,fr,S,t,n,want):
    if not want:return
    fill=ease((t-7)/3.5);flow=ease((t-11)/13)
    hy=520+240*flow                   # 위 통 수면
    ly=1070-130*flow                  # 아래 통 수면
    poly(c,[(146,hy),(454,hy),(454,874),(146,874)],(.30,.55,.95),.75)
    line(c,[(140,470),(140,880),(460,880),(460,470)],SILVER,12)
    line(c,[(110,900),(490,900)],DIM,14)
    poly(c,[(546,ly),(934,ly),(934,1084),(546,1084)],(.30,.55,.95),.75)
    line(c,[(540,900),(540,1090),(940,1090),(940,900)],SILVER,12)
    line(c,TUBE,(.55,.65,.82),40);line(c,TUBE,(.06,.11,.20),26)
    line(c,along(TUBE,max(.001,(850-hy)/1640)),(.40,.66,1),24)
    if fill>0:line(c,along(TUBE,max(.001,fill)),ORANGE if t<11 else (.40,.66,1),24)
    if t>11:
        end=ly
        line(c,TUBE,(.75,.88,1),10,.9,(14,40)) if False else None
        c.set_dash_offset=None
        for k in range(14):
            f=((k/14)+t*.22)%1;p=along(TUBE,max(.001,f))[-1];disc(c,p[0],p[1],8,(.92,.97,1))
    if 6<t<11:arrow(c,(700,300),(700,300+40),ORANGE,.0)
    if t>18:pasteorb(c,buyer,850,700,ease((t-18)/1.5))
run(41,'유체역학 · 사이펀','SIPHON',[('관은 이어져 있는데','The tube is connected.'),('왜 물이 안 흐를까요?','So why won’t it flow?'),('관을 먼저 가득 채우고','First, fill the whole tube,'),('나가는 끝을 더 낮게 두면','keep the outlet lower,'),('턱을 넘어 흐릅니다. [[사이펀]]','and it climbs over: a [[siphon]].'),('아무도 찾지 않던 첫 가게,','My first shop, and no one came.'),('친구가 첫 손님이 되어','A friend became customer one'),('값을 치르고 갔습니다.','and paid full price.'),('내 첫 물은 누구였을까요?','Who was my first pour?')],'다음 편  ·  굴절',background(*NAVY,720),draw,
 [(43,59,62,67),(36,55,60,64),(45,57,60,64),(41,57,60,65),(43,55,59,62),(36,55,60,64)],[(0.1,67),(3.0,71),(7.0,74),(9.0,76),(11.0,84),(12.2,83),(15.2,79),(18.0,76),(20.8,74),(23.8,79),(26.0,74),(27.8,72)])
