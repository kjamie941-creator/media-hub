# EP.37 담금질과 뜨임
from common35 import *
hit=silver(70);cup=orange(58)
def draw(c,fr,S,t,n,want):
    if not want:return
    # 위: 담금질만 한 조각(깨짐)
    for pts,col in (([(150,430),(500,430),(540,500),(470,545),(150,545)],(.62,.72,.90)),([(620,455),(930,400),(945,515),(590,575),(650,515)],(.62,.72,.90))):
        poly(c,pts,col)
    for x,y,s in ((565,590,16),(535,625,11),(600,640,8)):poly(c,[(x-s,y),(x+s,y-s),(x+s*.6,y+s)],SILVER)
    # 아래: 다시 낮게 데운 조각
    heat=ease((t-6)/5);bend=0
    dt=t-15.6
    if dt>0:bend=34*ease(dt/.35)-22*ease((dt-.35)/1.6)
    tone=np.array([.62,.72,.90])*(1-heat)+np.array([.86,.64,.34])*heat
    pts=[(150+i*39,850+bend*math.sin(math.pi*i/20)) for i in range(21)]
    line(c,[(165,930),(165,880)],DIM,26);line(c,[(915,930),(915,880)],DIM,26)
    line(c,pts,tuple(tone),70)
    fa=ease((t-5)/1)*(1-ease((t-12)/1))
    if fa>0:
        for i,x in enumerate(range(270,850,115)):
            h=75+14*math.sin(t*7+i*2)
            poly(c,[(x-26,1060),(x,1060-h),(x+26,1060)],ORANGE,.85*fa)
            poly(c,[(x-12,1060),(x,1060-h*.55),(x+12,1060)],(1,.9,.6),.9*fa)
    if t>13:
        y=300+(850-105-300)*min(1,max(0,(t-14.4)/1.2))**2
        if dt>0:y=745+bend-60*ease((dt-.2)/1.5)
        pasteorb(c,hit,540,y,ease((t-13)/.8)*(1-ease((t-18)/1.5)))
    if t>19:
        a=ease((t-19)/1.5);pasteorb(c,cup,810,1015,a)
run(37,'재료역학 · 담금질과 뜨임','TEMPERING',[('강해지려고 애썼는데', 'I tried so hard to be tough.'), ('왜 더 잘 부서질까요?', 'Why do I break more easily?'), ('달군 강철을 확 식히면', 'Cool hot steel too fast:'), ('단단해도 잘 깨집니다.', 'hard, but easy to crack.'), ('살짝 다시 데우면 [[뜨임]]', 'Warm it gently: [[tempering]].'), ('센 척하고 돌아온 밤,', 'I came home acting strong.'), ('“오늘 힘들었지?”', '“Rough day?”'), ('그 말에 마음이 녹았습니다.', 'And something in me softened.'), ('꼭 강해야만 할까요?', 'Do I always have to be strong?')],'인생역학  ·  김공학',background(*WARM,800),draw,
 [(45,57,60,64),(38,57,62,65),(43,55,59,62),(36,55,60,64),(41,57,60,65),(40,56,59,64)],[(0.1,69),(3.0,76),(6.0,72),(9.0,74),(12.2,76),(15.6,81),(18.0,79),(20.8,76),(23.8,72),(26.0,71),(27.6,69)])
