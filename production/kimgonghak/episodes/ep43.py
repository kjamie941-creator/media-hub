# EP.43 움직도르래
from common35 import *
me=orange(50);mate=silver(50)
def draw(c,fr,S,t,n,want):
    if not want:return
    on=ease((t-3.5)/3)                 # 도르래가 내려와 걸림
    pull=ease((t-9)/11)
    rise=200*pull
    top=330
    line(c,[(150,top),(930,top)],SILVER,22)
    cx=480;py=690-rise                 # 움직도르래 중심
    ly=py+120
    line(c,[(150,1090),(930,1090)],DIM,10)
    poly(c,[(cx-150,ly+60),(cx+150,ly+60),(cx+150,ly+280),(cx-150,ly+280)],(.24,.34,.54))
    line(c,[(cx-150,ly+60),(cx+150,ly+60),(cx+150,ly+280),(cx-150,ly+280),(cx-150,ly+60)],SILVER,8)
    R=80
    if on<1:
        # 한 줄로는 꿈쩍 않음: 손의 힘이 모자람
        jig=4*math.sin(t*14) if t<3 else 0
        line(c,[(cx,ly+60),(cx,top+30),(820,top+30),(820,720+jig)],GOLD,8,1-on)
    wy=py-(1-on)*260
    if on>0:
        wx=cx-R;rx=cx+R
        line(c,[(wx,top),(wx,wy)],GOLD,8,on)
        c.set_line_width(8);c.set_source_rgba(*GOLD,on);c.new_sub_path();c.arc_negative(cx,wy,R,math.pi,0);c.stroke()
        hy=640-400*pull+0
        line(c,[(rx,wy),(rx,top+60)],GOLD,8,on)
        line(c,[(rx,top+60),(820,top+60),(820,620+400*pull)],GOLD,8,on)
        ring(c,700,top+60,1,SILVER,1,0)
        disc(c,rx+40,top+55,36,(.55,.62,.76),on);disc(c,rx+40,top+55,9,(.1,.15,.25),on)
        ring(c,cx,wy,R-6,SILVER,12,on);disc(c,cx,wy,13,SILVER,on)
        line(c,[(cx,wy),(cx,ly+60+(wy-py))],SILVER,10,on)
    hx,hyy=820,(720 if on<.5 else 620+400*pull)
    pasteorb(c,me,hx,hyy)
    if t>18.5:
        a=ease((t-18.5)/1.5);pasteorb(c,mate,950,hyy,a)
    if t>12:
        a=ease((t-12)/1)
        line(c,[(200,930),(200,930-rise)],SILVER,7,a);line(c,[(975,620),(975,620+400*pull)],ORANGE,7,a)
        for y in (930,930-rise):line(c,[(182,y),(218,y)],SILVER,7,a)
        for y in (620,620+400*pull):line(c,[(957,y),(993,y)],ORANGE,7,a)
run(43,'기계요소 · 움직도르래','MOVABLE PULLEY',[('혼자 당기기엔 무겁습니다.','Too heavy to pull alone.'),('절반의 힘이면 될까요?','Could half the force do it?'),('도르래가 짐과 함께 움직이면','Let a pulley ride with the load,'),('이론상 힘은 절반,','and ideally the force halves,'),('당길 줄은 두 배. [[움직도르래]]','the rope doubles: [[movable]].'),('빨리 끝내고 싶던 일을,','Rushing to be done with it,'),('누가 곁에서 말했습니다.','I heard someone beside me:'),('길게 가도 같이 가자고.','“Go long, but go together.”'),('줄을 얼마나 당겼을까요?','How much rope have I pulled?')],'인생역학  ·  김공학',background(*NAVY,700),draw,
 [(36,55,60,64),(38,57,62,65),(40,55,59,64),(41,57,60,65),(43,55,59,62),(36,55,60,64)],[(0.1,64),(3.0,67),(6.0,72),(9.0,74),(12.2,76),(15.2,79),(18.0,81),(20.8,79),(23.8,76),(26.0,74),(27.6,72)])
