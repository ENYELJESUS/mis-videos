#include <math.h>
#include <stdlib.h>
#define F float
typedef struct{F x,y,z;}V; static V v(F a,F b,F c){V r={a,b,c};return r;} static V ad(V a,V b,F s){return v(a.x+s*b.x,a.y+s*b.y,a.z+s*b.z);} static F dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static V nm(V a){F l=1/sqrtf(dt(a,a));return v(a.x*l,a.y*l,a.z*l);}
/* m: 8 floats/pixel: r1,phi1,g1,r2,phi2,g2,u,v (v<0: capturado) */
void trace(int W,int H,F D,F el,F roll,F foc,F cx,F cy,F rin,F rout,F*m){
 V cam=v(D*cosf(el),0,D*sinf(el)),f=nm(v(-cam.x,-cam.y,-cam.z)),rt=nm(cr(f,v(0,0,1))),up=cr(rt,f); F cR=cosf(roll),sR=sinf(roll);
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){F*o=m+8*((long)j*W+i);for(int k=0;k<8;k++)o[k]=0;
  F px=(i-cx)/foc,py=-(j-cy)/foc,a=px*cR+py*sR,b=-px*sR+py*cR; V d=nm(ad(ad(f,rt,a),up,b)),p=cam; V L=cr(p,d);F h2=dt(L,L);int n=0,esc=0;
  for(int s=0;s<900;s++){F r2=dt(p,p),r=sqrtf(r2); if(r<1.0f)break; if(r>D*1.6f&&dt(p,d)>0){esc=1;break;}
   F h=r*0.045f; if(r<4)h=r*.03f; if(h>1.2f)h=1.2f;
   F k=-1.5f*h2/(r2*r2*r); V d2=ad(d,p,k*h*.5f); V q=ad(p,d2,h); F R2=dt(q,q),R=sqrtf(R2); V d3=ad(d2,q,-1.5f*h2/(R2*R2*R)*h*.5f);
   if(p.z*q.z<0&&n<2){F t=p.z/(p.z-q.z);V c=ad(p,ad(q,p,-1),t);F rr=sqrtf(c.x*c.x+c.y*c.y); if(rr>rin&&rr<rout){F be=sqrtf(.5f/(rr-1));V vd=v(-c.y/rr*be,c.x/rr*be,0);V dn=nm(d2);F g=sqrtf(fmaxf(0,1-1/rr))*sqrtf(1-be*be)/(1+dt(vd,dn)); o[n*3]=rr;o[n*3+1]=atan2f(c.y,c.x);o[n*3+2]=g;n++;}}
   p=q;d=d3;}
  if(esc){V e=nm(d);o[6]=atan2f(e.y,e.x)/(2*M_PI)+.5f;o[7]=acosf(e.z)/M_PI;}else o[7]=-1;}}
static F hs(int a,int b){unsigned n=a*374761393u+b*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static F vn(F x,F y,int N){int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);int i0=((i%N)+N)%N,i1=(i0+1)%N;return (hs(i0,j)*(1-a)+hs(i1,j)*a)*(1-b)+(hs(i0,j+1)*(1-a)+hs(i1,j+1)*a)*b;}
static F tex(F r,F ph){F u=ph/(2*M_PI);return .5f*vn(u*9,r*4.2f,9)+.3f*vn(u*22,r*10,22)+.2f*vn(u*50,r*21,50);}
void shade(int n,const F*m,const float*bg,F t,F rin,F rout,F br,float*o){const F TA=9;
 for(int i=0;i<n;i++){const F*p=m+8*i;F c0=0,c1=0,c2=0,al=1;
  for(int k=0;k<2;k++){F r=p[k*3];if(r<=0)break;F ph=p[k*3+1],g=p[k*3+2],om=2.6f*powf(r,-1.5f)*1.6f;F a=t/TA,fa=a-floorf(a),b=a+.5f,fb=b-floorf(b);
   F A=tex(r+7*floorf(a),ph-om*fa*TA),B=tex(r+7*floorf(b)+3,ph-om*fb*TA),w=fabsf(2*fa-1);F N=A*(1-w)+B*w;N=N*N*3.0f;
   F e=(r-rin)/.5f;if(e>1)e=1;F q=(rout-r)/(rout-rin)*1.6f;if(q>1)q=1;F T=powf(rin/r,1.1f)*powf(g,1.0f);F I=br*e*q*powf(rin/r,1.5f)*(.25f+N)*powf(g,3.0f)*1.9f;
   F R=1,G=.30f+.62f*fminf(1,T*1.0f),Bl=.06f+.85f*fminf(1,T*T*.95f);F op=fminf(1,e*q*(.45f+N*.6f));
   c0+=al*I*Bl;c1+=al*I*G;c2+=al*I*R;al*=1-op*.85f;}
  o[3*i]=c0+al*bg[3*i];o[3*i+1]=c1+al*bg[3*i+1];o[3*i+2]=c2+al*bg[3*i+2];}}
