# EP.35~44 공통 도우미
import os,sys,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from lib import *
TS=[0,3,6,9,12.2,15.2,18,20.8,23.8,30]
SILVER=(.72,.80,.92);BLUE=(.50,.70,1.0);ORANGE=(1.0,.66,.30);GOLD=(1.0,.80,.46);DIM=(.34,.42,.56)
def line(c,pts,col,w,a=1,dash=()):
    c.set_line_width(w);c.set_source_rgba(*col,a);c.set_dash(list(dash));c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.stroke();c.set_dash([])
def poly(c,pts,col,a=1):
    c.set_source_rgba(*col,a);c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.close_path();c.fill()
def disc(c,x,y,r,col,a=1):
    c.set_source_rgba(*col,a);c.new_sub_path();c.arc(x,y,r,0,2*math.pi);c.fill()
def ring(c,x,y,r,col,w,a=1):
    c.set_line_width(w);c.set_source_rgba(*col,a);c.new_sub_path();c.arc(x,y,r,0,2*math.pi);c.stroke()
def arrow(c,a,b,col,al=1,w=10):
    a=np.array(a,float);b=np.array(b,float);d=(b-a)/np.linalg.norm(b-a);m=np.array([-d[1],d[0]])
    line(c,[a,b-d*w*1.5],col,w,al);poly(c,[b,b-d*w*2.6+m*w*1.6,b-d*w*2.6-m*w*1.6],col,al)
def silver(R):return orb(R,(150,176,214),(225,236,255))
def orange(R):return orb(R,(226,128,52),(255,200,130),glow=1.0)
NAMES={}
def run(num,subj,name,pairs,nxt,bg,draw,chords,mel):
    lines=[(TS[i],TS[i+1],k,e) for i,(k,e) in enumerate(pairs)]
    a=sys.argv[1]
    if a=='music':
        from music import make;make(f'ep{num}',chords,mel,None)
    else:render(f'ep{num}',str(num),subj,name,lines,nxt,bg,draw,[int(v) for v in a.split(',')] if a!='full' else None)
NAVY=((4,10,19),(12,30,48));WARM=((17,8,7),(46,20,10))
