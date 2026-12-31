# EP.46 비열: 같은 질량, 같은 열 손실 → 온도 변화는 c에 반비례 (물 4.18, 돌 약 0.84)
from common35 import *
warm=(1.0,.50,.20);cold=(.36,.56,.95)
def mix(k):return tuple(a*k+b*(1-k) for a,b in zip(warm,cold))
def rock(c,x,y,col,a=1):
    pts=[(-150,95),(-165,-10),(-95,-105),(30,-125),(140,-60),(160,55),(90,110)]
    poly(c,[(x+p,y+q) for p,q in pts],col,a);line(c,[(x+p,y+q) for p,q in pts+pts[:1]],SILVER,8,.8)
def draw(c,fr,S,t,n,want):
    if not want:return
    q=ease((t-6.5)/11.0)
    T1=80-50*q;T2=80-10*q          # 돌, 물
    k1=(T1-30)/50;k2=(T2-30)/50
    for x,k in ((300,k1),(780,k2)):
        for r,a in ((235,.05),(195,.08),(160,.10)):disc(c,x,720,r,mix(k),a*(.35+.65*k))
    rock(c,300,740,mix(k1))
    top=[(780-160+i*16,648+7*math.sin(i*.7+t*2.2)) for i in range(21)]
    poly(c,top+[(940,850),(620,850)],mix(k2),.95)
    line(c,[(605,560),(620,850),(940,850),(955,560)],SILVER,11)
    for x,k in ((300,k1),(780,k2)):
        line(c,[(x-120,960),(x+120,960)],DIM,30);line(c,[(x-120,960),(x-120+240*(.18+.82*k),960)],mix(k),22)
        if 6<t<18.5:
            a=ease((t-6)/.6)*(1-ease((t-17.8)/.7))
            for j in range(3):
                ph=(t*.55+j/3)%1
                arrow(c,(x-90+j*90,560-ph*130),(x-90+j*90,500-ph*130),BLUE,a*math.sin(math.pi*ph),8)
run(46,'열역학 · 비열','SPECIFIC HEAT',[('금방 식는 마음이 많은데','So many hearts cool fast.'),('너는 왜 늘 따뜻할까요?','Why do you stay warm?'),('같은 양의 돌과 물에서','Take equal stone and water,'),('같은 열을 빼앗아도','draw the same heat away,'),('물은 덜 식습니다. [[비열]]','water cools less: [[specific heat]].'),('연락이 뜸해진 겨울에도','Even in a quiet winter,'),('너의 안부는 늘','your “how are you?”'),('같은 온도로 왔습니다.','arrived just as warm.'),('그 온기는 어디서 왔을까요?','Where did that warmth come from?')],'인생역학  ·  세차운동',background(*NAVY,720),draw,
 [(41,57,60,64),(43,55,59,64),(40,55,59,62),(45,57,60,64),(38,57,60,65),(43,55,59,62)],[(0.1,69),(3.0,72),(6.0,71),(9.0,67),(12.2,69),(15.2,72),(18.0,76),(20.8,74),(23.8,72),(26.0,71),(27.8,67)])
