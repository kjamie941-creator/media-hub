# EP.10~15 실제 제작 코드(참고용). 새 편은 이 구조를 따라 별도 파일로 작성한다.
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
def seq(rows,ts):return [(ts[i],ts[i+1],k,e) for i,(k,e) in enumerate(rows)]
def ep10(st):
    o=orb(58,(196,112,30),(255,182,84));ob=orb(36,(196,112,30),(255,182,84),glow=.35);ro=orb(30,(120,140,170),(200,216,240),glow=.3);wg=orb(42,(206,122,40),(255,196,110),glow=1.2,pad=4.5)
    lines=seq([('손 하나에 왜 버텨졌을까?','How did one hand hold me up?'),('가느다란 기둥은 부러지기 전에','A slender column, before it breaks,'),('먼저 휩니다. [[좌굴]]입니다.','bends first. This is [[buckling]].'),('그런데 한가운데를 잡아 주면','But hold it at the middle,'),('이론상 네 배까지 버팁니다.','and it can bear four times the load.'),('무게를 덜어 준 것도 아닌데.','No weight was taken away.'),('그날 내 등에 닿은 손도','That day, the hand on my back'),('힘껏 민 게 아니었는데','wasn’t even pushing hard.'),('나는 왜 무너지지 않았을까요?','So why didn’t I fall?')],[0,2.8,5,8.2,11.2,14.6,17.6,20.6,23.4,30])
    Y0,L=1040,600
    def draw(c,fr,S,t,n,want):
        if not want:return
        br=ease((t-8.4)/1.8)
        A=118*(1-ease((t-2.6)/1.0))+122*ease((t-5.2)/2.6)*(1-ease((t-9.2)/1.6))
        A+=3*math.sin(t*5)*(1-br); B=7*math.sin(t*1.7)*ease((t-12)/2)
        d=(math.pi*A)**2/(4*L);yt=Y0-L+d
        u=np.linspace(0,1,70);x=540+A*np.sin(np.pi*u)+B*np.sin(2*np.pi*u);y=Y0-u*(L-d)
        # base
        g=C.LinearGradient(0,Y0,0,Y0+26);g.add_color_stop_rgb(0,.72,.78,.88);g.add_color_stop_rgb(.25,.34,.4,.5);g.add_color_stop_rgb(1,.08,.1,.16)
        c.set_source(g);c.rectangle(400,Y0,280,26);c.fill()
        hw=17
        for k in np.arange(-hw,hw+.1,2):
            q=(k+hw)/(2*hw);s=.16+.75*math.exp(-((q-.3)/.13)**2)+.28*math.exp(-((q-.86)/.09)**2);e=.35 if abs(k)>hw-1 else 0
            c.set_source_rgb(min(1,s*.86+e),min(1,s*.93+e),min(1,s*1.04+e));c.set_line_width(2.8)
            c.move_to(x[0]+k,y[0])
            for a,b in zip(x[1:],y[1:]):c.line_to(a+k,b)
            c.stroke()
        # load plate
        g=C.LinearGradient(0,yt-16,0,yt);g.add_color_stop_rgb(0,.85,.9,.98);g.add_color_stop_rgb(1,.2,.25,.34)
        c.set_source(g);pw=70+110*ease((t-11.2)/.8);c.rectangle(540-pw,yt-16,2*pw,16);c.fill()
        # one ball, then four equal ones
        m=ease((t-11.2)/.5)
        for i in range(4):
            ap=1 if i==0 else ease((t-11.7-.45*(i-1))/.5)
            if ap<=0:continue
            tx=540+(-126+84*i);xx=540+(tx-540)*m if i==0 else tx
            drop=0 if i==0 else (1-ap)*-70
            pasteorb(c,ob,xx,yt-16-36+drop,ap)
        # the two hands
        if br>0:
            ym=Y0-(L-d)/2;gl=.55+.25*math.sin(t*1.6)+.2*ease((t-17.6)/1)
            for sg in(1,):
                xx=540+A+hw+43+(1-br)*330
                c.set_operator(C.OPERATOR_ADD);pasteorb(c,wg,xx,ym,br*gl*.5);c.set_operator(C.OPERATOR_OVER);pasteorb(c,wg,xx,ym,br)
    render('ep10','10','재료역학','좌굴  BUCKLING',lines,'다음 편  ·  늘 앞서 걷던 사람',background((4,10,20),(17,26,44)),draw,st)
def ep11(st):
    NP=3000;D=np.memmap('flow.bin',np.float32,'r').reshape(945,3+NP*3);SC=1080/280;ox=-5*SC;oy=290
    f1=orb(19*SC,(196,112,30),(255,182,84),glow=.8);f2=orb(12*SC,(70,120,190),(150,200,255),glow=.7)
    lines=seq([('왜 늘 반 걸음 앞에서 걸었을까?','Why did you always walk ahead?'),('바람은 앞선 쪽에 먼저 부딪히고','Wind strikes the one in front'),('그 뒤엔 느린 [[후류]]가 남습니다.','and leaves a slow [[wake]] behind.'),('그 자리에 들어서면','Step into that quiet place'),('받는 바람이 약해집니다.','and the wind grows gentler.'),('바람 불던 겨울 골목,','A windy alley, one winter.'),('너는 말없이 앞서 걸었습니다.','You walked ahead, saying nothing.'),('나는 그날 춥지 않았는데','I wasn’t cold that day.'),('그 바람은 누가 다 맞았을까요?','Then who took all that wind?')],[0,2.8,5.6,8.6,11,14.2,16.8,20,23,30])
    HH=800;buf=np.zeros((HH,W,4),np.uint8);yy=np.arange(HH)
    mask=np.clip(np.minimum(yy/130,(HH-1-yy)/110),0,1);mask=mask*mask*(3-2*mask);mask=np.repeat((mask*255).astype(np.uint8)[:,None],W*4,1).reshape(HH,W,4)
    NC=16
    cols=[tuple(float(np.interp(i/(NC-1)*1.6,[0,.3,.7,1.1,1.6],q)) for q in((58,80,112,170,235),(66,66,72,112,186),(92,72,34,40,96))) for i in range(NC)]
    show=np.arange(NP)<1500
    def draw(c,fr,S,t,n,want):
        nonlocal buf
        rng=range(n+6,n+46) if (st and want) or n==0 else ([n+45] if not st else [])
        if st and want:buf[:]=0
        for m in rng:
            P=D[m,3:].reshape(NP,3);Q=D[m-1,3:].reshape(NP,3)
            buf=cv2.convertScaleAbs(buf,alpha=.90)
            a=np.stack([Q[:,0]*SC+ox,Q[:,1]*SC],1);b=np.stack([P[:,0]*SC+ox,P[:,1]*SC],1)
            ok=(P[:,2]>=0)&(np.hypot(*(b-a).T)<40);k=np.clip((P[:,2]/1.6*NC).astype(int),0,NC-1)
            seg=(np.stack([a,b],1)*16).astype(np.int32)
            for j in range(NC):
                q=seg[ok&show&(k==j)]
                if len(q):cv2.polylines(buf,q,False,cols[j]+(0,),2,cv2.LINE_AA,4)
        if not want:return
        S.flush();v=cv2.multiply(buf,mask,scale=1/255);fr[oy:oy+HH]=cv2.add(fr[oy:oy+HH],v)
        sm=cv2.GaussianBlur(cv2.resize(v,(270,200),interpolation=cv2.INTER_AREA),(0,0),5);fr[oy:oy+HH]=cv2.addWeighted(fr[oy:oy+HH],1,cv2.resize(sm,(W,HH)),.45,0);S.mark_dirty()
        e=ease((t-8.6)/4.4);x2,y2=D[n+45,0],D[n+45,1];j=(1-e)*2.4
        pasteorb(c,f1,107*SC+ox,95*SC+oy);pasteorb(c,f2,x2*SC+ox+j*math.sin(n*2.1),y2*SC+oy+j*math.sin(n*1.7))
    render('ep11','11','유체역학','후류  WAKE',lines,'다음 편  ·  새벽에 덮여 있던 이불',background((3,11,24),(8,34,62)),draw,st)
def ep12(st):
    R=122;FL=1050;yc=FL-R;hot=orb(R,(214,84,24),(255,150,70),hi=.45,glow=1.1);cold=orb(R,(52,74,116),(120,160,215),hi=.4,glow=.35)
    lines=seq([('이불은 따뜻하지 않습니다.','A blanket isn’t warm.'),('열을 만들지 못하니까요.','It makes no heat of its own.'),('다만 빠져나가는 열을','It only makes the heat'),('늦출 뿐입니다. [[단열]]입니다.','leave slowly. That is [[insulation]].'),('그래서 온기가 오래 머뭅니다.','So the warmth stays longer.'),('새벽에 잠깐 깼을 때','I stirred before dawn, and'),('걷어찬 이불이 덮여 있었습니다.','the blanket I’d kicked off was back.'),('나를 데운 건 내 체온이었을까요,','Was it my own heat that warmed me,'),('다녀간 네 마음이었을까요?','or your heart, passing by?')],[0,2.8,5.4,8,10.8,14,16.8,20.4,23.8,30])
    rs=np.random.default_rng(3);N=620;X=np.full(N,-1.);Y=np.zeros(N);life=np.zeros(N);age=np.zeros(N);ph=rs.uniform(0,6.28,N);T=[.75];dim=np.zeros(N)
    def cov(t):return max(0,ease((t-7.6)/2.4)-ease((t-13.8)/1.6)+ease((t-17)/2.4))
    def curve(x,k,t,l=0):
        z=(x-540);bell=np.exp(-np.abs(z/215)**4);hh=70+(292-70)*k;lift=(1-k)*430
        return FL-l*1.0-lift-hh*bell-(6+10*(1-k))*np.sin(z/62+t*1.3+l*.05)*(.35+.65*(1-bell))*(1 if k<.95 else .8)-6*(1-k)*np.sin(t*2)
    xs=np.linspace(120,960,150);dot=orb(4,(255,150,70),(255,190,120),hi=0,glow=2,pad=3.2)
    def draw(c,fr,S,t,n,want):
        if n==0:
            for _ in range(110):sim(0);T[0]=.75
        sim(t);k=cov(t);q=T[0]
        if want:paint(c,t,k)
    def sim(t):
        k=cov(t);cv=k>.85
        T[0]+=((.95 if cv else .30)-T[0])*(.016 if cv else .009)
        dead=age>=life;em=dead&(rs.random(N)<(.05))
        th=rs.uniform(-math.pi*.95,-math.pi*.05,N);X[em]=(540+R*np.cos(th))[em];Y[em]=(yc+R*np.sin(th))[em];age[em]=0;life[em]=rs.uniform(110,210,N)[em]
        al=age<life;dx=(X-540);sp=np.full(N,3.1)
        top=curve(X,k,t);near=(Y<top+34)&(Y>top-30)
        if k>.5:sp[near]=.16+.5*(np.sin(ph[near]*3)>.55)
        dim[:]=np.maximum(dim-.06,0);dim[near&(k>.5)]=np.minimum(dim[near&(k>.5)]+.12,1)
        X[al]+=((dx/260+.55*np.sin(age/17+ph))*sp/2.4)[al];Y[al]-=(sp*(.75+.25*np.sin(ph)))[al];age[al]+=1
    def paint(c,t,k):
        al=age<life
        # warm air kept near the body
        q=T[0];rg=C.RadialGradient(540,yc,R*.6,540,yc,430);rg.add_color_stop_rgba(0,.85,.32,.1,.42*q);rg.add_color_stop_rgba(1,.6,.2,.05,0)
        c.set_operator(C.OPERATOR_ADD);c.set_source(rg);c.rectangle(80,300,920,FL-300);c.fill()
        c.set_operator(C.OPERATOR_OVER)
        g=C.LinearGradient(140,0,940,0);g.add_color_stop_rgba(0,.6,.7,.85,0);g.add_color_stop_rgba(.5,.75,.8,.9,.55);g.add_color_stop_rgba(1,.6,.7,.85,0);c.set_source(g);c.rectangle(140,FL,800,2);c.fill()
        pasteorb(c,cold,540,yc);pasteorb(c,hot,540,yc,min(1,max(0,(q-.12)*1.15)))
        c.set_operator(C.OPERATOR_ADD)
        for i in np.nonzero(al)[0]:
            a=min(1,age[i]/12)*min(1,(life[i]-age[i])/45)*(.35+.65*q)*(1-.72*dim[i])
            if Y[i]>285:pasteorb(c,dot,X[i],Y[i],a*min(1,(Y[i]-285)/90))
        c.set_operator(C.OPERATOR_OVER)
        w=k*q
        for j in range(17):
            l=j*2.6;y=curve(xs,k,t,l);s=.35+.6*math.exp(-((j-11)/3.2)**2)+(.35 if j in(0,16) else 0)
            f=1-j/16;rr=.46+.52*w*f+.1*f;gg=.60+.05*w*f;bb=.86-.42*w*f
            g=C.LinearGradient(120,0,960,0);cl=(min(1,rr*s*1.25),min(1,gg*s*1.2),min(1,bb*s*1.2))
            for p,a in((0,0),(.14,.85),(.86,.85),(1,0)):g.add_color_stop_rgba(p,*cl,a)
            c.set_source(g);c.set_line_width(2.9);c.move_to(xs[0],y[0])
            for a,b in zip(xs[1:],y[1:]):c.line_to(a,b)
            c.stroke()
    render('ep12','12','열역학','단열  INSULATION',lines,'다음 편  ·  힘을 빼면 떠오르는 이유',background((7,6,10),(20,10,10),700,(38,14,12)),draw,st)
def arrow(c,x,y,dx,dy,col,a,w=9):
    l=math.hypot(dx,dy)
    if l<14 or a<=0:return
    ux,uy=dx/l,dy/l;h=min(30,l*.5)
    for ww,aa in((w*3.2,.10),(w*2,.16),(w,1)):
        c.set_source_rgba(*col,a*aa);c.set_line_width(ww);c.set_line_cap(C.LINE_CAP_ROUND)
        c.move_to(x,y);c.line_to(x+ux*(l-h),y+uy*(l-h));c.stroke()
    c.set_source_rgba(*col,a);c.move_to(x+dx,y+dy);c.line_to(x+ux*(l-h)-uy*h*.55,y+uy*(l-h)+ux*h*.55);c.line_to(x+ux*(l-h)+uy*h*.55,y+uy*(l-h)-ux*h*.55);c.close_path();c.fill()
AMB=(1,.72,.33);BLU=(.62,.80,1)
def ep13(st):
    R=92;S0=600;o=orb(R,(206,118,34),(255,190,96),glow=.75);hd=orb(40,(206,122,40),(255,196,110),glow=1.2,pad=4.5)
    lines=seq([('힘을 빼니 왜 떠올랐을까?','Why did I float when I let go?'),('몸이 물에 잠기면','When a body sinks in,'),('물은 잠긴 만큼 밀어 올립니다.','the water it displaces pushes up.'),('그 힘이 [[부력]]입니다.','That force is [[buoyancy]].'),('무게와 같아지는 곳에서 뜹니다.','Where it equals the weight, we float.'),('수영을 처음 배우던 날','The day I learned to swim,'),('등 아래에 네 손이 있었습니다.','your hand was under my back.'),('언제 손을 뗐는지도 모르게.','I never knew when you let go.'),('나를 띄운 건 물뿐이었을까요?','Was it only the water that held me?')],[0,2.8,5,8,10.6,14.2,17,20.4,23.6,30])
    def sub(d): # submerged fraction of a sphere whose centre is d below the surface
        h=min(2,max(0,1+d/R));return h*h*(3-h)/4
    FR=sub(28.);dt=1/240;y=250.;v=0.;Y=[];HD=[]
    G=2600.
    for i in range(900*8):   # real float: weight, buoyancy, drag
        t=i*dt
        if 2.9<=t<4.2:  # lifted out for the second beat
            y+=(-R-30-y)*.012;v=0
        elif 4.2<=t<7.6: # lowered slowly
            y+=(150-y)*.0022;v=0
        else:
            f=sub(y);a=G*(1-f/FR)/1.9;v+=(a-(1.5+2.2*f)*v)*dt;y+=v*dt
        if i%8==0:Y.append((y,v))
    xs=np.linspace(0,W,136)
    def surfy(t,yy,v):
        w=5*np.sin(xs/88+t*1.5)+3.5*np.sin(xs/47-t*2.1);r=np.abs(xs-540)
        return S0+w+np.clip(v*.045,-16,16)*np.exp(-r/260)*np.cos(r/42-t*6)
    def draw(c,fr,S,t,n,want):
        if not want:return
        d,v=Y[n];sy=surfy(t,d,v);yo=S0+d+3*math.sin(t*1.5+6)
        ha=ease((t-16.6)/1.2)*(1-ease((t-20.2)/2.6));hy=yo+R+42+150*ease((t-20.2)/2.6)+(1-ease((t-16.6)/1.2))*140
        if ha>0:
            c.set_operator(C.OPERATOR_ADD);pasteorb(c,hd,540,hy,ha*.6);c.set_operator(C.OPERATOR_OVER);pasteorb(c,hd,540,hy,ha)
        pasteorb(c,o,540,yo)
        def path():
            c.move_to(0,1130)
            for a,b in zip(xs,sy):c.line_to(a,b)
            c.line_to(W,1130);c.close_path()
        g=C.LinearGradient(0,S0-10,0,1125)
        for p,a in((0,.50),(.35,.40),(.75,.20),(1,0)):g.add_color_stop_rgba(p,.05,.36+.1*(1-p),.68,a)
        path();c.set_source(g);c.fill()
        c.save();path();c.clip();c.set_operator(C.OPERATOR_ADD)
        for i in range(9): # light shafts
            x0=(i*137+40*math.sin(t*.35+i))%1200-60;wd=26+16*math.sin(i*2.2+t*.5);g=C.LinearGradient(0,S0,0,1060);a=.04+.028*math.sin(t*.8+i*1.7);g.add_color_stop_rgba(0,.2,.6,.9,a);g.add_color_stop_rgba(1,.1,.4,.8,0)
            c.set_source(g);c.move_to(x0,S0-20);c.line_to(x0+wd,S0-20);c.line_to(x0+wd*2.4-110,1070);c.line_to(x0-110,1070);c.close_path();c.fill()
        c.restore();c.set_operator(C.OPERATOR_OVER)
        for lw,a in((14,.10),(7,.2),(2.6,.95)):
            c.set_source_rgba(.45,.95,.95,a);c.set_line_width(lw);c.move_to(xs[0],sy[0])
            for q,b in zip(xs[1:],sy[1:]):c.line_to(q,b)
            c.stroke()
        a=ease((t-4.9)/.6)*(1-ease((t-13.8)/.8));f=sub(d)
        arrow(c,540-R-62,yo-60,0,120,BLU,a);arrow(c,540+R+62,yo+60,0,-120*f/FR,AMB,a)
    render('ep13','13','유체역학','부력  BUOYANCY',lines,'다음 편  ·  별일 없던 하루들',background((3,11,22),(6,30,56),560),draw,st)
def ep14(st):
    lines=seq([('왜 미끄러지지 않았을까?','Why didn’t it slip?'),('비탈이 조금씩 기울어도','The slope keeps tilting,'),('상자는 그 자리에 있습니다.','yet the box stays where it is.'),('[[정지마찰]]이 버티고 있어서죠.','[[Static friction]] is holding on.'),('밀리는 만큼, 꼭 그만큼만.','Exactly as much as it needs to.'),('그래서 아무 일 없어 보입니다.','So it looks like nothing happened.'),('별일 없던 하루들이 있었습니다.','There were days nothing went wrong.'),('그 하루는 저절로 온 걸까요,','Did those days come by themselves,'),('네가 버티고 있던 걸까요?','or were you holding on?')],[0,2.8,5.4,8.2,11,14,17.2,20.4,23.8,30])
    PX,PY,LN=130,960,880;BW=190;BH=150
    def draw(c,fr,S,t,n,want):
        if not want:return
        th=math.radians(24-19*ease((t-1.7)/1.3)+19*ease((t-3.2)/6.2)+.25*math.sin(t*1.2))
        gl=.35+.65*ease((t-8)/1)*(1-.55*ease((t-14)/1.5))+.6*ease((t-23.8)/1.4);gl*=.9+.1*math.sin(t*2)
        # ground and wedge
        X2,Y2=PX+LN*math.cos(th),PY-LN*math.sin(th)
        g=C.LinearGradient(0,Y2,0,PY+30);g.add_color_stop_rgba(0,.22,.30,.42,.55);g.add_color_stop_rgba(1,.10,.15,.24,.06)
        c.set_source(g);c.move_to(PX,PY);c.line_to(X2,Y2);c.line_to(X2,PY);c.close_path();c.fill()
        g=C.LinearGradient(60,0,1020,0)
        for p,a in((0,0),(.15,.6),(.85,.6),(1,0)):g.add_color_stop_rgba(p,.65,.75,.9,a)
        c.set_source(g);c.rectangle(60,PY,960,2);c.fill()
        # angle arc
        c.set_source_rgba(.8,.7,.48,.8);c.set_line_width(2.5);c.new_path();c.arc_negative(PX,PY,150,0,-th);c.stroke()
        c.save();c.translate(PX,PY);c.rotate(-th)
        g=C.LinearGradient(0,-2,0,20);g.add_color_stop_rgb(0,.85,.9,1);g.add_color_stop_rgb(.25,.38,.45,.56);g.add_color_stop_rgb(1,.08,.11,.17)
        c.set_source(g);c.rectangle(0,0,LN,20);c.fill()
        bx=430
        # warm contact
        c.save();c.translate(bx+BW/2,2);c.scale(1,.26);q=C.RadialGradient(0,0,10,0,0,190);q.add_color_stop_rgba(0,1,.62,.22,.85*min(1,gl));q.add_color_stop_rgba(.5,.9,.42,.12,.32*min(1,gl));q.add_color_stop_rgba(1,.8,.3,.05,0)
        c.set_operator(C.OPERATOR_ADD);c.set_source(q);c.arc(0,0,190,0,7);c.fill();c.set_operator(C.OPERATOR_OVER);c.restore()
        # block of brushed steel
        g=C.LinearGradient(bx,0,bx+BW,0)
        for p,v in((0,.30),(.22,.78),(.42,.40),(.7,.22),(.9,.46),(1,.3)):g.add_color_stop_rgb(p,v*.86,v*.94,v*1.06)
        c.set_source(g);c.rectangle(bx,-BH,BW,BH);c.fill()
        for i in range(48):
            c.set_source_rgba(1,1,1,.05 if i%3 else .10) if (i*7)%5<3 else c.set_source_rgba(0,0,0,.12)
            c.rectangle(bx+i*BW/48,-BH,1.6,BH);c.fill()
        c.set_source_rgba(.86,.93,1,.75);c.set_line_width(2);c.rectangle(bx+1,-BH+1,BW-2,BH-2);c.stroke()
        c.set_source_rgba(1,.74,.36,min(1,gl));c.rectangle(bx,-3,BW,4);c.fill()
        a=ease((t-5.4)/.7)*(1-ease((t-16.6)/.9));l=430*math.sin(th)
        a2=ease((t-8)/.6)*(1-ease((t-16.6)/.9))
        arrow(c,bx-14,-BH*.62,-l,0,BLU,a);arrow(c,bx+BW+14,-BH*.16,l,0,AMB,a2)
        c.restore()
    render('ep14','14','공학역학','정지마찰  STATIC FRICTION',lines,'다음 편  ·  그네를 밀어 주던 손',background((5,9,17),(20,28,44)),draw,st)
def ep15(st):
    R=62;PX,PY,LL=540,330,560;P=2.5;o=orb(R,(74,122,190),(160,206,255),glow=.7);hd=orb(42,(206,122,40),(255,196,110),glow=1.2,pad=4.5)
    lines=seq([('살짝 밀었는데 왜 높이 날았을까?','Such a small push. Why so high?'),('그네에는 제 박자가 있습니다.','A swing has a rhythm of its own.'),('그 박자에 맞춰 밀면','Push in time with it,'),('작은 힘도 차곡차곡 쌓입니다.','and small pushes add up.'),('이것을 [[공진]]이라 부릅니다.','This is called [[resonance]].'),('어릴 적 내 등을 밀던 손은','The hand behind me, as a child,'),('한 번도 세게 민 적이 없습니다.','never once pushed hard.'),('내가 돌아오길 기다렸을 뿐.','It only waited for me to return.'),('누가 내 박자를 알고 있었을까요?','Who knew my rhythm so well?')],[0,3,5.6,8,11,14.2,17.2,20.4,23.6,30])
    AM=[7,13,19,25,30,34,36]
    def state(t):  # amplitude, phase from the left extreme
        if t<3:return 36,(t+.0)/P,None
        s=t-3.0;k=int(s//P);f=s/P-k
        a0=AM[min(k,6)];a1=AM[min(k+1,6)]
        return a0+(a1-a0)*ease(f/.45),f,k
    def pos(a,L=LL):return PX+L*math.sin(a),PY+L*math.cos(a)
    def draw(c,fr,S,t,n,want):
        if not want:return
        vis=1-ease((t-2.55)/.4)+ease((t-3.0)/.45) if t<3.5 else 1
        def ang(q):A,f,_=state(q);return -math.radians(A)*math.cos(2*math.pi*f)
        A,f,k=state(t);a=ang(t);am=math.radians(A)
        # reach of the swing
        c.set_source_rgba(.45,.62,.85,.20*vis);c.set_line_width(2);c.set_dash([4,12]);c.new_path();c.arc(PX,PY,LL,math.pi/2-am,math.pi/2+am);c.stroke();c.set_dash([])
        # trail
        c.set_operator(C.OPERATOR_ADD);lo=0 if t<3 else 3.0
        for i in range(52,0,-1):
            q=t-i*.009
            if q<lo:continue
            x0,y0=pos(ang(q));x1,y1=pos(ang(q+.0092));u=1-i/53
            c.set_source_rgba(.20,.45,.85,.20*u*vis);c.set_line_width(2*R*(.35+.55*u));c.set_line_cap(C.LINE_CAP_BUTT);c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
        c.set_operator(C.OPERATOR_OVER)
        x,y=pos(a)
        g=C.LinearGradient(PX-150,0,PX+150,0);g.add_color_stop_rgba(0,.6,.7,.85,0);g.add_color_stop_rgba(.5,.85,.9,1,.95);g.add_color_stop_rgba(1,.6,.7,.85,0);c.set_source(g);c.rectangle(PX-150,PY-4,300,5);c.fill()
        for s in(-1,1):
            c.set_source_rgba(.78,.85,.96,.85*vis);c.set_line_width(2.4);c.move_to(PX+s*22,PY);c.line_to(x+s*22*math.cos(a),y-s*22*math.sin(a)-R*.5);c.stroke()
        pasteorb(c,o,x,y,vis)
        # hand waits at the left extreme, follows for a moment, then steps back
        w=f if f<.5 else f-1   # time from contact, in periods
        nxt=AM[min((k or 0)+1,6)] if k is not None else 36
        AA=A if w>=0 else (A if k is None else nxt if f>.5 else A)
        ha=-math.radians(AA)
        if 0<=w<.09:ha=a
        elif w>=.09:ha=-math.radians(AA)*math.cos(2*math.pi*.09)*(1-ease((w-.09)/.2))-math.radians(nxt)*ease((w-.09)/.2)
        back=(R+42)+(0 if 0<=w<.09 else 46*ease((w-.09)/.12) if w>0 else 46*ease(-w/.12))
        hx,hy=pos(ha);hx-=back*math.cos(ha);hy+=back*math.sin(ha)
        fl=math.exp(-max(0,w)*14) if w>=0 else 0
        c.set_operator(C.OPERATOR_ADD);pasteorb(c,hd,hx,hy,vis*(.25+.75*fl));c.set_operator(C.OPERATOR_OVER);pasteorb(c,hd,hx,hy,vis)
    render('ep15','15','동역학','공진  RESONANCE',lines,'인생역학  ·  김공학',background((4,10,20),(15,27,46)),draw,st)
if __name__=='__main__':
    st=[int(v) for v in sys.argv[2].split(',')] if len(sys.argv)>2 else None
    globals()[sys.argv[1]](st)
