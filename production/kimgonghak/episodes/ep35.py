# EP.35 크리프
from common35 import *
load=orange(105);friend=silver(62)
def draw(c,fr,S,t,n,want):
    if not want:return
    sup=ease((t-14)/3.5)              # 받침이 올라옴
    stretch=40+170*ease(min(t,17)/17)
    top=330;bot=640+stretch;y=bot+100
    line(c,[(230,top-6),(850,top-6)],SILVER,22)
    neck=34-13*min(1,stretch/210)
    poly(c,[(492,top),(588,top),(588,top+60),(540+neck,(top+bot)/2),(588,bot-50),(588,bot),(492,bot),(492,bot-50),(540-neck,(top+bot)/2),(492,top+60)],(.55,.62,.74))
    line(c,[(505,top+20),(540-neck+10,(top+bot)/2)],(.85,.9,1),5,.6)
    line(c,[(760,640),(760,960)],DIM,4)
    for k in range(9):line(c,[(745,640+k*40),(775,640+k*40)],DIM,4)
    line(c,[(600,680),(820,680)],SILVER,3,.6,(8,10));line(c,[(600,bot),(820,bot)],ORANGE,6)
    pasteorb(c,load,540,y)
    py=1180-(1180-(850+100+105))*sup
    if t>13.5:
        a=ease((t-13.5)/1)
        line(c,[(400,py+12),(680,py+12)],SILVER,22,a)
        pasteorb(c,friend,330+40*sup,py-30,a)
run(35,'재료역학 · 크리프','CREEP',[('아무 일도 없었는데','Nothing really happened.'),('왜 늘어나 있을까요?','So why has it stretched?'),('같은 무게가 오래 걸리면','Under one long load,'),('납은 천천히 늘어납니다.','lead slowly lengthens.'),('이것이 [[크리프]]입니다.','Engineers call it [[creep]].'),('같은 일을 여러 해 한 저녁,','Years of the same work later,'),('친구가 말없이','a friend, saying nothing,'),('내 가방을 들어 줍니다.','took my bag from me.'),('나는 얼마나 늘어났을까요?','How far have I stretched?')],'다음 편  ·  무게중심',background(*NAVY,660),draw,
 [(43,59,62,67),(38,57,62,66),(40,55,59,64),(36,55,60,64),(43,59,62,67),(38,54,57,62)],[(0.1,71),(3.0,74),(6.0,76),(9.0,74),(12.2,71),(15.2,79),(18.0,78),(20.8,74),(23.8,71),(26.2,69),(27.8,67)])
