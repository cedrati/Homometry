// Two words that one qubit cannot separate with certainty: tr(U^-1 V) is never 0 for A, B in SU(2). Numerical search, not a proof.
// Pairs with a common first or last letter are left out. Usage: ./one_qubit LENGTH NUMBER_OF_RANDOM_SETTINGS
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a,b,c,d;}Q;
static Q m(Q x,Q y){return(Q){x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static double rn(){return rand()/(double)RAND_MAX;}
// up to conjugation: A=(cos s, sin s,0,0), B=(cos t, sin t cos p, sin t sin p,0)
static void AB(double s,double t,double p,Q*G){G[0]=(Q){cos(s),sin(s),0,0};G[1]=(Q){cos(t),sin(t)*cos(p),sin(t)*sin(p),0};}
static int n;static Q W(unsigned w,Q*G){Q r={1,0,0,0};for(int i=n-1;i>=0;i--)r=m(r,G[(w>>i)&1]);return r;}
static double dot(Q x,Q y){return x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;}
static double f(unsigned u,unsigned v,double*x){Q G[2];AB(x[0],x[1],x[2],G);return dot(W(u,G),W(v,G));}
int main(int c,char**z){n=atoi(z[1]);int K=atoi(z[2]);unsigned N=1u<<n;Q*T=malloc(sizeof(Q)*K*(size_t)N);double(*X)[3]=malloc(K*24);
 for(int k=0;k<K;k++){X[k][0]=M_PI*rn();X[k][1]=M_PI*rn();X[k][2]=M_PI*rn();Q G[2];AB(X[k][0],X[k][1],X[k][2],G);for(unsigned w=0;w<N;w++)T[(size_t)w*K+k]=W(w,G);}
 long cand=0,hard=0;
 for(unsigned u=0;u<N;u++)for(unsigned v=u+1;v<N;v++){if(__builtin_popcount(u)!=__builtin_popcount(v))continue;
  if((u>>(n-1))==(v>>(n-1))||(u&1)==(v&1))continue; // a common first or last letter reduces to a shorter pair
  Q*a=T+(size_t)u*K,*b=T+(size_t)v*K;double lo=9;int bk=0,neg=0;for(int k=0;k<K;k++){double d=dot(a[k],b[k]);if(d<=0){neg=1;break;}if(d<lo){lo=d;bk=k;}}
  if(neg)continue;cand++;double best=lo;int ok=0;
  for(int r=0;r<400&&!ok;r++){double x[3];if(r==0)memcpy(x,X[bk],24);else for(int i=0;i<3;i++)x[i]=M_PI*rn();double fx=f(u,v,x),h=.3;
   while(h>1e-7){int im=0;for(int i=0;i<3;i++)for(int s=-1;s<=1;s+=2){double y[3]={x[0],x[1],x[2]};y[i]+=s*h;double g=f(u,v,y);if(g<fx){fx=g;memcpy(x,y,24);im=1;}}if(!im)h*=.5;if(fx<=1e-12)break;}
   if(fx<best)best=fx;if(best<=1e-9)ok=1;}
  if(!ok){hard++;for(int i=n-1;i>=0;i--)putchar('a'+((u>>i)&1));putchar(' ');for(int i=n-1;i>=0;i--)putchar('a'+((v>>i)&1));printf(" min trace %.6f\n",2*best);fflush(stdout);}}
 printf("n=%d candidates %ld hard %ld\n",n,cand,hard);}
