// D2Q9 flow past two cylinders; writes tracer particles per video frame
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NX 290
#define NY 208
#define NP 3000
static float f[9][NY][NX],g[9][NY][NX],ux[NY][NX],uy[NY][NX];static unsigned char s[NY][NX];
static const int cx[9]={0,1,0,-1,0,1,-1,-1,1},cy[9]={0,0,1,0,-1,1,1,-1,-1},op[9]={0,3,4,1,2,7,8,5,6};
static const float w[9]={4./9,1./9,1./9,1./9,1./9,1./36,1./36,1./36,1./36};
static const float U=0.08f;float om;double drag2;
static float feq(int i,float r,float u,float v){float c=3*(cx[i]*u+cy[i]*v);return w[i]*r*(1+c+.5f*c*c-1.5f*(u*u+v*v));}
float x1=107,yy1=95,r1=19,x2,y2,r2=12;
void mask(){for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){int o=s[y][x]>0;int a=hypotf(x-x1,y-yy1)<=r1,b=hypotf(x-x2,y-y2)<=r2;s[y][x]=a?1:b?2:0;
 if(o&&!s[y][x])for(int i=0;i<9;i++)f[i][y][x]=feq(i,1,0,0);}}
void step(){
 for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){if(s[y][x]){ux[y][x]=uy[y][x]=0;continue;}
  float r=0,u=0,v=0;for(int i=0;i<9;i++){float q=f[i][y][x];r+=q;u+=q*cx[i];v+=q*cy[i];}u/=r;v/=r;
  if(x==0||y==0||y==NY-1){r=1;u=U;v=0;for(int i=0;i<9;i++)f[i][y][x]=feq(i,1,U,0);}
  ux[y][x]=u;uy[y][x]=v;for(int i=0;i<9;i++)f[i][y][x]+=om*(feq(i,r,u,v)-f[i][y][x]);}
 for(int i=0;i<9;i++)for(int y=0;y<NY;y++)for(int x=0;x<NX;x++){if(s[y][x])continue;int a=x-cx[i],b=y-cy[i];
  if(a<0||b<0||b>=NY){g[i][y][x]=feq(i,1,U,0);continue;}if(a>=NX){g[i][y][x]=f[i][y][x-1];continue;}
  if(s[b][a]){g[i][y][x]=f[op[i]][y][x];if(s[b][a]==2)drag2-=2*f[op[i]][y][x]*cx[i];}else g[i][y][x]=f[i][b][a];}
 memcpy(f,g,sizeof f);}
float R(){return rand()/(float)RAND_MAX;}
float ease(float t){t=t<0?0:t>1?1:t;return t*t*(3-2*t);}
int main(){float nu=U*38/130;om=1/(3*nu+.5f);FILE*o=fopen("flow.bin","wb");
 static float p[NP][3];for(int k=0;k<NP;k++){p[k][0]=R()*NX;p[k][1]=R()*NY;}
 for(int i=0;i<9;i++)for(int y=0;y<NY;y++)for(int x=0;x<NX;x++)f[i][y][x]=feq(i,1,U,(y>95?.004:0));
 x2=172;y2=172;mask();for(int k=0;k<14000;k++)step();
 for(int n=-90;n<900;n++){float t=n/30.f,e=ease((t-8.6)/4.4);x2=172;y2=172+e*(96-172);mask();drag2=0;
  for(int k=0;k<26;k++){step();if(k%2)for(int q=0;q<NP;q++){float X=p[q][0],Y=p[q][1];int a=X,b=Y;if(a<0||b<0||a>=NX-1||b>=NY-1){p[q][0]=R()*3;p[q][1]=1+R()*(NY-3);p[q][2]=-1;continue;}
    float fx=X-a,fy=Y-b;
    #define B(A) ((1-fy)*((1-fx)*A[b][a]+fx*A[b][a+1])+fy*((1-fx)*A[b+1][a]+fx*A[b+1][a+1]))
    float u=B(ux),v=B(uy);p[q][0]+=2*u;p[q][1]+=2*v;if(p[q][2]>=0||k==25)p[q][2]=hypotf(u,v)/U;
    if(hypotf(X-x1,Y-yy1)<r1||hypotf(X-x2,Y-y2)<r2||R()<.0002){p[q][0]=R()*NX*.9;p[q][1]=1+R()*(NY-3);p[q][2]=-1;}}}
  if(n>=-45){float h[3]={x2,y2,(float)(drag2/26)};fwrite(h,4,3,o);fwrite(p,4,NP*3,o);if(n%60==0)printf("t=%.0f y2=%.0f drag2=%.4f\n",t,y2,drag2/26);}}
}
