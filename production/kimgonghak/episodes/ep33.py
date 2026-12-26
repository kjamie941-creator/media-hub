# EP.33 물방울
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
TS=[0,2.8,5.6,8.4,11.4,14.6,17.4,20.4,23.6,30]
LINES=[('물방울 둘이 닿으면 어떨까요?','What if two drops touch?'),('따로 둥글게 맺혀 있던 물은','Each sat round and apart,'),('맞닿는 순간 다리를 놓고','until they met and made a bridge.'),('[[표면장력]]에 이끌려','Drawn by [[surface tension]],'),('하나의 방울이 됩니다.','they become a single drop.'),('버스를 놓친 비 오는 저녁,','A rainy night, I missed my bus.'),('너는 먼저 가지 않고','You didn’t go on ahead.'),('다음 차까지 곁에 있었습니다.','You waited with me for the next.'),('어디까지가 너였을까요?','Where did you end, and I begin?')]
def draw_all(st):
    yy,xx=np.mgrid[300:1100,0:1080].astype(np.float32)
    rs=np.random.default_rng(33);rain=[(rs.uniform(40,1040),rs.uniform(0,800),rs.uniform(30,90),rs.uniform(.6,1.6)) for _ in range(60)]
    r=132;R2=r*2**(1/3);CY=690
    def mask(t):
        x2=800-(800-(375+2*r-6))*ease((t-3.6)/5.0)
        m=ease((t-8.6)/3.2)
        d1=np.hypot(xx-375,yy-CY)-r;d2=np.hypot(xx-x2,yy-CY)-r
        k=1+130*ease((t-8.5)/.8)
        h=np.clip(.5+.5*(d2-d1)/k,0,1);d=d2*(1-h)+d1*h-k*h*(1-h)
        if m>0:
            s=max(0,t-9.4);wob=.10*math.exp(-.8*s)*math.cos(5.5*s)
            cx=(375+x2)/2;a=R2*(1+wob);b=R2*(1-wob)
            d3=(np.hypot((xx-cx)/a,(yy-CY)/b)-1)*R2
            d=d*(1-m)+d3*m
        return d
    def draw(c,fr,S,t,n,want):
        if not want:return
        c.set_line_width(2)
        for x,y,l,v in rain:
            Y=300+(y+t*260*v)%800;c.set_source_rgba(.6,.74,1,.16);c.move_to(x,Y);c.line_to(x-8,Y+l);c.stroke()
        S.flush()
        d=mask(t);al=np.clip(.5-d,0,1)[...,None];depth=np.clip(-d/110,0,1)
        gy,gx=np.gradient(d);lit=np.clip(-(gx*.45+gy*.8),-1,1)
        rim=np.exp(-((d+5)/5)**2);warm=np.clip(1-np.hypot(xx-560,yy-790)/230,0,1)*depth
        base=np.stack([110+70*(1-depth),72+44*(1-depth),38+22*(1-depth)],2)
        col=base+rim[...,None]*np.array([255,232,212],np.float32)*(.45+.45*lit[...,None])+warm[...,None]*np.array([30,110,190],np.float32)*ease((t-17.4)/3)
        spec=np.exp(-((d+34)/13)**2)*np.clip(lit-.55,0,1)*2.2
        col+=spec[...,None]*255
        sub=fr[300:1100,:,:3];sub[:]=np.clip(sub*(1-al*.88)+col*al*.88,0,255).astype(np.uint8)
        S.mark_dirty()
    render('ep33','33','유체역학','표면장력  SURFACE TENSION',[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((4,10,19),(12,30,48),690),draw,st)
def music():
    from music import make
    make('ep33',[(36, 60, 64, 67), (40, 59, 64, 67), (41, 60, 65, 69), (43, 62, 67, 71), (45, 60, 64, 69), (36, 64, 67, 72)],[(0.1, 79), (1.5, 76), (2.9, 72), (4.3, 74), (5.7, 76), (7.1, 79), (8.5, 84), (10.0, 83), (11.5, 81), (13.0, 79), (14.6, 76), (16.0, 77), (17.5, 81), (19.0, 84), (20.5, 86), (22.0, 84), (23.7, 83), (25.5, 79), (27.3, 84)],None)

if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
