# EP.42 굴절
from common35 import *
eye=silver(42);friend=orange(46)
E=np.array([850,330.]);A0=np.array([790,380.]);B0=np.array([360,990.])
def surfpoint(P,ys):
    lo,hi=P[0],E[0]
    for _ in range(40):
        x=(lo+hi)/2
        s1=(x-P[0])/math.hypot(x-P[0],P[1]-ys);s2=(E[0]-x)/math.hypot(E[0]-x,ys-E[1])
        if 1.333*s1>s2:hi=x
        else:lo=x
    return np.array([x,ys])
def apparent(P,ys):
    Q=surfpoint(P,ys);k=(P[0]-Q[0])/(Q[0]-E[0])
    return np.array([P[0],Q[1]+(Q[1]-E[1])*k]),Q
def draw(c,fr,S,t,n,want):
    if not want:return
    ys=560+500*ease((t-8)/8)
    wet=ys<B0[1]-2
    if ys<1040:poly(c,[(230,ys),(850,ys),(850,1054),(230,1054)],(.30,.55,.95),.30);line(c,[(230,ys),(850,ys)],BLUE,6)
    line(c,[(220,450),(220,1064),(860,1064),(860,450)],SILVER,12)
    d=B0-A0
    if wet:
        S0=A0+d*(ys-A0[1])/d[1]
        line(c,[S0,B0],DIM,8,.9,(10,18))
        pts=[S0]+[apparent(S0+(B0-S0)*f,ys)[0] for f in np.linspace(0,1,24)[1:]]
        line(c,[A0,S0],GOLD,24);line(c,pts,GOLD,24)
        Bi,Q=apparent(B0,ys)
        fa=ease((t-5.5)/1)
        line(c,[B0,Q,E],(1,.96,.8),5,fa)
        line(c,[Q,Bi],(1,.96,.8),4,fa*.8,(8,12))
        disc(c,*Bi,15,(1,.96,.8),fa)
    else:
        line(c,[A0,B0],GOLD,24)
        line(c,[B0,E],(1,.96,.8),5,.9)
    disc(c,*B0,15,ORANGE)
    pasteorb(c,eye,*E)
    if t>18:pasteorb(c,friend,150,360,ease((t-18)/1.5))
run(42,'광학 · 굴절','REFRACTION',[('분명 곧은 막대인데', 'The stick is perfectly straight.'), ('왜 꺾여 보일까요?', 'Why does it look bent?'), ('빛은 물 밖으로 나오면서', 'As light leaves the water,'), ('방향을 살짝 바꿉니다.', 'it changes direction a little.'), ('그게 [[굴절]]입니다.', 'That is [[refraction]].'), ('내가 초라해 보이던 날,', 'On a day I felt so small,'), ('너는 다르게 보인다며', 'you said you saw it differently'), ('내 좋은 점을 말해 줬습니다.', 'and named what’s good in me.'), ('내가 본 나는 진짜였을까요?', 'Was the me I saw the real one?')],'다음 편  ·  움직도르래',background(*NAVY,700),draw,
 [(40,55,59,64),(45,57,60,64),(38,57,62,65),(43,55,59,62),(36,55,60,64),(41,57,60,65)],[(0.1,76),(3.0,71),(6.0,79),(9.0,77),(12.2,76),(15.6,84),(18.0,79),(20.8,81),(23.8,76),(26.0,74),(27.6,72)])
