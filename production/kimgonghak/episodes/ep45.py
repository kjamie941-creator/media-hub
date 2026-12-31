# EP.45 케이블 장력  T = W/(2 sinθ)
from common35 import *
hand=orange(46);load=silver(92)
XL,XR,Y=270,810,520;h=(XR-XL)/2;WL=55
def draw(c,fr,S,t,n,want):
    if not want:return
    k=ease((t-9.4)/3.6);s=40+240*k
    wob=math.sin(t*19)*3.5*(1-k)
    my=Y+s+wob;sn=s/math.hypot(h,s);T=WL/(2*sn)
    hot=tuple(a*(1-k)+b*k for a,b in zip((1.0,.40,.24),SILVER))
    for x in (XL,XR):
        line(c,[(x,Y),(x,1060)],DIM,26);disc(c,x,Y,27,SILVER)
    line(c,[(XL,Y),(540,my),(XR,Y)],hot,26,.18*(1-k));line(c,[(XL,Y),(540,my),(XR,Y)],hot,11)
    for x,sg in ((XL,-1),(XR,1)):
        ux,uy=sg*h/math.hypot(h,s),-sn
        arrow(c,(x+ux*30,Y+uy*30),(x+ux*(30+T),Y+uy*(30+T)),GOLD,.95,9)
    pasteorb(c,load,540,my+78)
    arrow(c,(540,my+182),(540,my+182+WL+20),GOLD,.8,9)
    if t>7.2:
        a=ease((t-7.2)/.5);m=ease((t-7.4)/2.0)
        pasteorb(c,hand,60+(XL-60)*m,330+(Y-330)*m,a)
run(45,'정역학 · 장력','TENSION',[('잘하려고 할수록','The harder I try,'),('왜 더 버거울까요?','why does it feel heavier?'),('줄은 팽팽하게 걸수록','A line strung tighter'),('더 큰 힘을 받습니다.','carries a bigger pull.'),('처지게 두면 덜 받습니다. [[장력]]','Let it sag: less [[tension]].'),('완벽하려고 버티던 밤,','A night of holding it all perfect,'),('너는 웃으며 말했습니다.','you smiled and said,'),('“좀 느슨해도 돼.”','“It’s okay to slack a little.”'),('왜 그리 팽팽했을까요?','Why was I strung so tight?')],'인생역학  ·  비열',background(*NAVY,660),draw,
 [(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62),(41,57,60,65),(48,55,60,64)],[(0.1,76),(3.0,74),(6.0,72),(9.0,69),(10.8,72),(13.0,76),(15.2,77),(18.0,76),(20.8,72),(23.8,74),(26.4,79),(27.9,76)])
