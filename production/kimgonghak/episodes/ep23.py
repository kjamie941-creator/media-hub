# EP.23 라플라스의 악마 | 사용: python3 ep23.py [정지화면 프레임,쉼표] / python3 ep23.py music
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
import ctypes,hashlib
LINES=[('미래는 이미 정해져 있을까요?','Is the future already decided?'),('모든 위치와 속도를 알면','Know every position and every speed,'),('앞날까지 계산해 낸다는 존재,','and you could work out all that follows.'),('[[라플라스의 악마]]입니다.',"They call it [[Laplace's demon]]."),('작은 오차도 부딪히며 커집니다.','But each bounce makes a tiny error grow.'),('한 정거장 먼저 내린 날,','The day I got off one stop early,'),('모르는 골목을 걷다가','I wandered down a street I did not know,'),('너를 만났습니다.','and there you were.'),('악마는 알고 있었을까요?','Did the demon see it coming?')]
TS=[0,2.8,5.4,8.2,11.0,14.4,17.2,20.2,23.6,30]
R,RP=29,23                                   # 공, 못 반지름
BR,BW,YR=275,212,968                         # 그릇: 호 반지름, 반너비, 테두리 높이
BX=(300,780);BY=YR-math.sqrt(BR*BR-BW*BW)    # 그릇 호의 중심
PEG=[(x,y) for i,y in enumerate((492,612,732,852)) for x in ((190,365,540,715,890) if i%2 else (277,452,628,803))]
T0,TM=2.5,20.4                               # 놓는 때, 만나는 때
DEL=.1                                       # 처음 위치의 오차(px): 공 지름의 약 1/600
SRC=r'''
#include <math.h>
// 중력 속 공 하나(+오른쪽 그릇에 쉬는 공 하나), 못·그릇·벽과 충돌. 부딪힐 때만 튀고 나머지는 자유낙하
int sim(double x0,double y0,int two,int np,const double*pg,const double*bx,double by,double br,double bw,double yr,double R,double RP,int ns,int sub,double dt,double*out,int*hit){
 double p[2][2]={{x0,y0},{bx[1],by+br-R}},v[2][2]={{0,0},{0,0}};int nh=0,last=-1;double e=.78;
 for(int s=0;s<ns;s++){
  out[4*s]=p[0][0];out[4*s+1]=p[0][1];out[4*s+2]=p[1][0];out[4*s+3]=p[1][1];
  for(int q=0;q<sub;q++)for(int b=0;b<=two;b++){
   v[b][1]+=dt;p[b][0]+=v[b][0]*dt;p[b][1]+=v[b][1]*dt;
   for(int i=0;i<np;i++){double dx=p[b][0]-pg[3*i],dy=p[b][1]-pg[3*i+1],D=R+pg[3*i+2],d=sqrt(dx*dx+dy*dy);
    if(d<D){dx/=d;dy/=d;p[b][0]+=dx*(D-d);p[b][1]+=dy*(D-d);double u=v[b][0]*dx+v[b][1]*dy;if(u<0){v[b][0]-=(1+e)*u*dx;v[b][1]-=(1+e)*u*dy;if(!b&&nh<60&&u<-.3){hit[2*nh]=s;hit[2*nh+1]=i;nh++;}}}}
   for(int k=0;k<2;k++){double dx=p[b][0]-bx[k],dy=p[b][1]-by,d=sqrt(dx*dx+dy*dy);
    if(fabs(dx)<bw&&dy>yr-by-R&&d>br-R){dx/=d;dy/=d;p[b][0]-=dx*(d-br+R);p[b][1]-=dy*(d-br+R);double u=v[b][0]*dx+v[b][1]*dy;if(u>0){double g=u>2?.32:0;v[b][0]-=(1+g)*u*dx;v[b][1]-=(1+g)*u*dy;if(!b&&nh<60&&u>2){hit[2*nh]=s;hit[2*nh+1]=100+k;nh++;}}
     v[b][0]*=1-.012*dt;v[b][1]*=1-.012*dt;}}
   if(p[b][0]<R||p[b][0]>1080-R)return -1;
  }
  if(two){double dx=p[1][0]-p[0][0],dy=p[1][1]-p[0][1],d=sqrt(dx*dx+dy*dy);
   if(d<2*R){dx/=d;dy/=d;double m=R-d/2;p[0][0]-=dx*m;p[0][1]-=dy*m;p[1][0]+=dx*m;p[1][1]+=dy*m;
    double u=(v[0][0]-v[1][0])*dx+(v[0][1]-v[1][1])*dy;if(u>0){double J=.5*u*(1+(u>2?.25:0));for(int i=0;i<2;i++){double n=i?dy:dx;v[0][i]-=J*n;v[1][i]+=J*n;}if(nh<60){hit[2*nh]=s;hit[2*nh+1]=200;nh++;}}}}
 }return nh;}
'''
def lib():
    fn='/tmp/dem_'+hashlib.md5(SRC.encode()).hexdigest()[:8]+'.so'
    if not os.path.exists(fn):subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-xc','-','-o',fn,'-lm'],input=SRC.encode(),check=True)
    return ctypes.CDLL(fn).sim
D,I=ctypes.c_double,ctypes.c_int;NS=5200
PG=np.array([(x,y,RP) for x,y in PEG]+[(BX[0]-BW-14,YR+6,14),(540,YR+2,28),(BX[1]+BW+14,YR+6,14)],float);BXA=np.array(BX,float)
def run(f,x0,two):
    o=np.zeros((NS,4));h=np.zeros((60,2),np.int32)
    n=f(D(x0),D(352),I(two),I(len(PG)),PG.ctypes.data_as(ctypes.c_void_p),BXA.ctypes.data_as(ctypes.c_void_p),D(BY),D(BR),D(BW),D(YR),D(R),D(RP),I(NS),I(5),D(.01),o.ctypes.data_as(ctypes.c_void_p),h.ctypes.data_as(ctypes.c_void_p))
    return o,h[:max(n,0)],n
def find():
    f=lib();best=None
    for x0 in np.arange(452,628,.05):
        a,ha,na=run(f,x0,1)
        if na<0:continue
        m=np.nonzero(ha[:,1]==200)[0]
        if not len(m) or a[-1,0]<560:continue
        tm=ha[m[0],0]
        b,hb,nb=run(f,x0-DEL,1)
        if nb<0 or not (hb[:,1]==100).any() or b[-1,0]>520 or (hb[:,1]==200).any():continue
        sep=np.hypot(*(a[:,:2]-b[:,:2]).T);k=np.nonzero(sep>R*.8)[0][0]/tm
        pegs=np.sum(ha[:m[0],1]<len(PEG));land=hb[hb[:,1]>=100][0,0]/tm
        if not(.40<k<.60) or pegs<5 or land>1.05:continue
        s=pegs-8*abs(k-.50)-6*abs(land-.85)
        if best is None or s>best[0]:best=(s,x0,tm,k,pegs,land,a,ha,b,hb)
    print('놓는 곳 %.2f, 만남 %d, 갈라짐 %.2f, 못에 부딪힘 %d, 계산 속 공의 도착 %.2f'%best[1:6]);return best[2],best[6],best[7],best[8],best[9]
def data():
    import pickle;fn='/tmp/ep23_'+hashlib.md5((SRC+str(PEG)+str(DEL)+str((R,RP,BR,BW,YR))).encode()).hexdigest()[:8]+'.pkl'
    if not os.path.exists(fn):pickle.dump(find(),open(fn,'wb'))
    return pickle.load(open(fn,'rb'))
AMB=(1,.72,.32);BLU=(.50,.78,1)
def draw_all(st):
    tm,a,ha,b,hb=data();sc=tm/(TM-T0);idx=lambda t:max(0,min(NS-1.001,(t-T0)*sc))
    def at(o,t):
        s=idx(t);i=int(s);w=s-i;return o[i]*(1-w)+o[i+1]*w
    print('3초 뒤 공 사이 거리(지름 58):',[round(float(np.hypot(*(at(a,t)[:2]-at(a,t)[2:]))),1) for t in(21,23,25,27,30)])
    oA=orb(R,(226,130,38),(255,204,116),glow=1.0,pad=3);oS=orb(R,(150,162,188),(226,236,255),glow=.55,pad=3);oP=orb(RP,(62,76,108),(150,176,222),hi=.55,glow=.16)
    end=int(hb[hb[:,1]>=100][0,0]);pb=b[:end+1:6,:2];wb=np.hypot(*np.diff(pb,axis=0).T);
    lit={}
    for s,i in ha:
        if i<len(PEG):lit.setdefault(int(i),[]).append(T0+s/sc)
    rs=np.random.default_rng(5);stars=[(rs.uniform(30,1050),rs.uniform(280,1120),rs.uniform(.6,1.6),rs.uniform(0,6.3)) for _ in range(60)]
    order=np.argsort([p[1]*3+p[0]*.3 for p in PEG])
    def bowl(c,x):
        th=math.asin(BW/BR);c.set_line_cap(C.LINE_CAP_ROUND)
        for w,col in((22,(.20,.25,.37)),(16,(.36,.44,.60)),(5,(.70,.80,.96))):
            c.new_path();c.arc(x,BY,BR+(11 if w>5 else 4),math.pi/2-th,math.pi/2+th);c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
    def mark(c,x,y,r,al):       # 악마가 읽는 자리표: 네 모서리 꺾쇠
        if al<=0:return
        c.set_source_rgba(*BLU,al);c.set_line_width(3);c.set_line_cap(C.LINE_CAP_BUTT);k=r*.42
        for sx in(-1,1):
            for sy in(-1,1):c.move_to(x+sx*r,y+sy*(r-k));c.line_to(x+sx*r,y+sy*r);c.line_to(x+sx*(r-k),y+sy*r);c.stroke()
    def glow(c,x,y,r,col,al):
        g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,al);g.add_color_stop_rgba(.45,*col,al*.3);g.add_color_stop_rgba(1,*col,0);c.set_operator(C.OPERATOR_ADD);c.set_source(g);c.new_path();c.arc(x,y,r,0,7);c.fill();c.set_operator(C.OPERATOR_OVER)
    def draw(c,fr,S,t,n,want):
        if not want:return
        for x,y,r,p in stars:c.set_source_rgba(.75,.85,1,.14+.10*math.sin(t*1.1+p));c.new_path();c.arc(x,y,r,0,7);c.fill()
        A=at(a,t);B=at(b,t);met=ease((t-TM)/1.4);sep=float(np.hypot(A[0]-B[0],A[1]-B[1]))
        for x in BX:bowl(c,x)
        c.new_path();c.arc(540,YR+2,28,0,7);g=C.LinearGradient(0,YR-26,0,YR+30);g.add_color_stop_rgb(0,.58,.68,.88);g.add_color_stop_rgb(1,.16,.20,.30);c.set_source(g);c.fill()
        # 악마가 계산한 길: 처음부터 끝까지 이미 그어져 있다
        q=(.95-.5*ease((t-13.5)/3)-.12*ease((t-20)/2))
        c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
        for w,al,ds in((13,.13,None),(4,q,[2,12])):
            c.new_path();c.move_to(*pb[0])
            for p in pb[1:]:c.line_to(*p)
            c.set_line_width(w);c.set_source_rgba(*BLU,al*(q if ds is None else 1));c.set_dash(ds or [],-t*10);c.stroke()
        c.set_dash([])
        e=b[end,:2] ;go=1-ease((idx(t)-end+30)/30)
        c.new_path();c.arc(*e,R,0,7);c.set_source_rgba(*BLU,.10*go);c.fill_preserve();c.set_source_rgba(*BLU,.85*go);c.set_line_width(3);c.set_dash([7,8]);c.stroke();c.set_dash([])
        # 못
        for i,(x,y) in enumerate(PEG):
            k=max([math.exp(-(t-h)/.9) if t>=h else 0 for h in lit.get(i,[0])] if i in lit else [0])
            if k>.02:glow(c,x,y,95,(1,.58,.22),.75*k)
            pasteorb(c,oP,x,y)
        for j,i in enumerate(order):   # 위치를 하나씩 읽는다
            u=t-3.0-j*.11;mark(c,*PEG[i],RP+11,.9*ease(u/.25)*(1-ease((t-8.6-j*.03)/.8)))
        # 실제로 지나온 길
        m=int(idx(t));L=a[:m+1:4,:2]
        if len(L)>1:
            for w,al in((14,.13),(5,.80)):
                c.new_path();c.move_to(*L[0])
                for p in L[1:]:c.line_to(*p)
                c.line_to(A[0],A[1]);c.set_line_width(w);c.set_source_rgba(*AMB,al*(1-.45*met));c.stroke()
        # 계산 속의 공: 겹쳐 가다가 갈라진다
        k=ease((t-5.4)/.8)*(1-.35*ease((t-22)/2))
        if k>0:
            glow(c,B[0],B[1],70,(.2,.5,1),.4*k);c.new_path();c.arc(B[0],B[1],R+(7*(1-ease(sep/40))),0,7);c.set_source_rgba(*BLU,.16*k);c.fill_preserve();c.set_source_rgba(*BLU,.95*k);c.set_line_width(3.5);c.stroke()
        # 두 공
        glow(c,A[2],A[3],120+50*met,(.5+.5*met,.62,.95-.6*met),.22+.08*met)
        glow(c,A[0],A[1],120+30*met,(1,.55,.20),.42-.12*met)
        pasteorb(c,oS,A[2],A[3]);pasteorb(c,oA,A[0],A[1])
        # 속도
        h=.05;v=(at(a,t+h)[:2]-at(a,t)[:2])/h;l=float(np.hypot(*v));q=ease((t-3.0)/.5)*(1-ease((t-10.2)/.8))
        if l>40 and q>0:
            u=v/l;L1=min(120,l*.32);x0,y0=A[:2]+u*(R+8);c.set_source_rgba(*BLU,.95*q);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_BUTT);c.move_to(x0,y0);c.line_to(x0+u[0]*(L1-14),y0+u[1]*(L1-14));c.stroke()
            c.move_to(x0+u[0]*L1,y0+u[1]*L1)
            for sg in(-1,1):c.line_to(x0+u[0]*(L1-18)-sg*u[1]*11,y0+u[1]*(L1-18)+sg*u[0]*11)
            c.close_path();c.fill()
        mark(c,A[0],A[1],R+13,.95*ease((t-2.9)/.3)*(1-ease((t-8.8)/.8)))
        # 끝: 만난 둘 둘레에 자리표가 희미하게 나타났다 사라졌다 한다
        q=ease((t-24.6)/1.2)*(.42+.38*math.sin((t-24.6)*1.9));mark(c,(A[0]+A[2])/2,(A[1]+A[3])/2,R*2+24,max(0,q))
    render('ep23','23','동역학',"라플라스의 악마  LAPLACE'S DEMON",[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(LINES)],'인생역학  ·  김공학',background((6,9,22),(20,25,48),680),draw,st)
def music():   # 올림다단조 → 마장조. 못에 닿을 때마다 작은 유리 소리
    from music import make,N,sr
    tm,a,ha,b,hb=data();sc=tm/(TM-T0);L=np.zeros(N+sr);Q=L.copy();sca=[73,76,78,80,83,85,88];tt=np.arange(sr)/sr
    for s,i in ha:
        t=T0+s/sc
        if t>TM+.05:break
        f=440*2**((sca[int(s*7/tm)%7]+12-69)/12);w=(np.sin(6.2832*f*tt)+.35*np.sin(6.2832*2.76*f*tt)*np.exp(-tt*9))*np.exp(-tt*5.5)*np.minimum(1,tt/.003)*.05;k=int(t*sr);p=a[s,0]/1080;L[k:k+sr]+=w*(1-p);Q[k:k+sr]+=w*p
    make('ep23',[(37,56,61,64),(45,57,61,64),(42,57,61,66),(44,56,59,63),(45,57,61,64),(40,56,59,68)],[(.1,80),(1.5,76),(2.9,73),(4.2,75),(5.5,76),(6.9,81),(8.3,80),(9.7,73),(11.1,78),(12.7,75),(14.5,68),(15.9,71),(17.3,73),(18.8,76),(TM,83),(21.9,80),(23.7,78),(25.4,76),(27.3,71)],(L[:N],Q[:N]))
if __name__=='__main__':
    a=sys.argv[1] if len(sys.argv)>1 else None
    music() if a=='music' else draw_all([int(v) for v in a.split(',')] if a else None)
