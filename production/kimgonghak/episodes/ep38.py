# EP.38 대류
from common35 import *
rs=np.random.default_rng(38);N=170
P=np.c_[rs.uniform(-1,1,N),rs.uniform(0,1,N)**2*.4+.03]   # x(-1..1), 높이(0..1)
state=P.copy()
bowl=orange(52)
def vel(p):
    x,h=p[:,0],p[:,1];ax=np.abs(x);sg_=np.sign(x+1e-9)
    # 두 개의 순환: 가운데 상승, 양옆 하강
    u=-np.sin(np.pi*x)*np.cos(np.pi*h)
    v=np.cos(np.pi*ax)*np.sin(np.pi*h)
    return np.c_[u*.20,v*.20]
def draw(c,fr,S,t,n,want):
    g=ease((t-5.5)/3)
    if g>0:
        state[:]+=vel(state)/30*g
        state[:]+=rs.normal(0,.004,state.shape)*g
        state[:,0]=np.clip(state[:,0],-.97,.97);state[:,1]=np.clip(state[:,1],.03,.97)
    if not want:return
    line(c,[(170,400),(170,960),(910,960),(910,400)],SILVER,12)
    poly(c,[(176,460),(904,460),(904,954),(176,954)],(.30,.50,.80),.16)
    line(c,[(176,460),(904,460)],BLUE,4,.7)
    for x,h in state:
        X=540+x*350;Y=945-h*475
        heat=g*max(0,1-abs(x)*1.6)
        col=tuple(np.array(BLUE)*(1-heat)+np.array(ORANGE)*heat)
        disc(c,X,Y,11,col,.95)
    fa=ease((t-4.5)/1.2)
    if fa>0:
        for i,x in enumerate((470,540,610)):
            h=85+13*math.sin(t*7+i*2)+(20 if i==1 else 0)
            poly(c,[(x-34,1095),(x,1095-h),(x+34,1095)],ORANGE,.9*fa)
            poly(c,[(x-14,1095),(x,1095-h*.55),(x+14,1095)],(1,.92,.65),fa)
    if g>0:
        a=g*.75
        arrow(c,(540,800),(540,585),GOLD,a,9)
        arrow(c,(230,560),(230,800),BLUE,a,9);arrow(c,(850,560),(850,800),BLUE,a,9)
    if t>19.5:pasteorb(c,bowl,890,340,ease((t-19.5)/1.5))
run(38,'열전달 · 대류','CONVECTION',[('물이 가만히 멈춰 있습니다.','The water is perfectly still.'),('언제 다시 움직일까요?','When will it move again?'),('아래를 데우면','Warm it from below,'),('따뜻한 물은 올라가고','and warm water rises'),('찬물은 내려옵니다. [[대류]]','while cold sinks: [[convection]].'),('전화가 뜸해진 겨울,','One slow winter, no calls came.'),('옆 가게 사장님이','The shop owner next door'),('어묵 국물을 건넸습니다.','handed me a cup of hot broth.'),('먼저 데울 곳은 어디일까요?','What should I warm first?')],'다음 편  ·  확산',background(*WARM,860),draw,
 [(38,57,62,65),(43,55,59,62),(36,55,60,64),(45,57,60,64),(41,57,60,65),(38,54,57,62)],[(0.1,65),(3.0,69),(5.6,72),(7.6,74),(9.0,76),(12.2,77),(15.2,76),(18.0,81),(20.8,77),(23.8,74),(26.4,72),(27.8,69)])
