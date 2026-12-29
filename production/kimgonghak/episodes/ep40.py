# EP.40 동기화
from common35 import *
A=orange(52);B=silver(52)
ph=[0.0,2.5];hist=[]
W0=2*math.pi*.8
def draw(c,fr,S,t,n,want):
    k=1.1*ease((t-7)/2.5)
    d=math.sin(ph[1]-ph[0])
    ph[0]+=(W0+k*d)/30;ph[1]+=(W0-k*d)/30
    a=[.55*math.sin(p) for p in ph]
    hist.append((a[0],a[1]))
    if not want:return
    roll=ease((t-5.5)/1.5)
    shift=14*roll*(math.sin(ph[0])+math.sin(ph[1]))/2
    by=900-44*roll
    line(c,[(80,972),(1000,972)],DIM,10)
    if t>4.5:
        for x0 in (250,830):
            x=x0+(x0-540)*1.4*(1-roll)+shift*.5
            disc(c,x,945,24,(.55,.62,.76));line(c,[(x,945),(x+20*math.cos(shift/6),945+20*math.sin(shift/6))],(.15,.2,.3),5)
    line(c,[(120+shift,by+22),(960+shift,by+22)],SILVER,26)
    for i,(x,ball) in enumerate(((310,A),(770,B))):
        x+=shift;base=by
        poly(c,[(x-135,base),(x-62,base-330),(x+62,base-330),(x+135,base)],(.20,.29,.46))
        line(c,[(x-135,base),(x-62,base-330),(x+62,base-330),(x+135,base),(x-135,base)],SILVER,7)
        piv=np.array([x,base-70]);tip=piv+np.array([math.sin(a[i]),-math.cos(a[i])])*440
        line(c,[piv,tip],GOLD if i==0 else SILVER,11)
        pasteorb(c,ball,*(piv+(tip-piv)*.86));disc(c,*piv,13,SILVER)
    # 박자 기록
    for i,col in enumerate((ORANGE,SILVER)):
        h=hist[-90:]
        if len(h)>1:line(c,[(140+j*9,1055+v[i]*55) for j,v in enumerate(h)],col,5,.85)
run(40,'진동 · 동기화','SYNCHRONIZATION',[('나만 박자가 다른 것 같을 때,', 'When only I seem off beat,'), ('맞춰 갈 수 있을까요?', 'can I ever fall in step?'), ('움직이는 판에 올려 두면', 'Set two on a rolling board,'), ('작은 흔들림을 주고받아', 'they trade tiny nudges'), ('박자가 맞아 갑니다. [[동기화]]', 'and fall in step: [[sync]].'), ('각자 지쳐 돌아온 저녁,', 'We both came home tired.'), ('같은 식탁에 마주 앉아', 'We sat at the same table'), ('어느새 함께 웃었습니다.', 'and soon were laughing together.'), ('우리의 판은 무엇일까요?', 'What is the board we share?')],'인생역학  ·  김공학',background(*NAVY,680),draw,
 [(36,55,60,64),(43,55,59,62),(45,57,60,64),(41,57,60,65),(36,55,60,64),(43,59,62,67)],[(0.1,72),(1.3,76),(3.0,72),(6.0,74),(9.0,76),(12.2,79),(13.45,79),(15.2,84),(18.0,83),(20.8,79),(23.8,76),(26.3,74),(27.55,72)])
