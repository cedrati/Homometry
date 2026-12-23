// Tous les jumeaux A=PQ, B~P^r Q (coefs 0/1) avec P a coefs {-1,0,1}, diam(P)=DP fixe, longueur<=LM. q_j arbitraire entier.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long U;static int DP,LM,p[32],q[80];static long nodes,pairs,big,H[64];static long BUD;static int stop;
static int best[80];static U bA[80],bB[80];static int bL[80];
static int calc(U a,U b,int L,int lim){int s=0;for(int x=1;2*x<=L;x++){U a1=a&a>>x,b1=b&b>>x;for(int y=x;x+y<=L;y++){U ah=a>>(x+y),bh=b>>(x+y);int d=__builtin_popcountll(a1&ah)-__builtin_popcountll(b1&bh);if(x!=y)d+=__builtin_popcountll(a&a>>y&ah)-__builtin_popcountll(b&b>>y&bh);s+=d<0?-d:d;if(s>2*lim)return 999;}}return s/2;}
static long fam7,autre;
static U rv(U a,int L){U r=0;for(int i=0;i<=L;i++)if(a>>i&1)r|=1ull<<(L-i);return r;}
static void test7(U a,U b,int L,int m){int g=0;for(int i=1;i<=L;i++)if(a>>i&1||b>>i&1){int x=i,y=g;while(y){int t=x%y;x=y;y=t;}g=x;}
 U x=0,y=0;for(int i=0;i<=L;i+=g){if(a>>i&1)x|=1ull<<(i/g);if(b>>i&1)y|=1ull<<(i/g);}L/=g;int n=L-5;U C=1|1ull<<(n-1)|1ull<<n|1ull<<(n+5);for(int i=3;i<=n-4;i++)C|=1ull<<i;
 U fa=C|2|1ull<<(n+1),fb=C|1ull<<(n-2)|1ull<<(n+4);U ra=rv(fa,L),rb=rv(fb,L);
 if(m==7&&(((x==fa||x==ra)&&(y==fb||y==rb))||((y==fa||y==ra)&&(x==fb||x==rb))))fam7++;else{autre++;printf("AUTRE m=%d L=%d %llx %llx\n",m,L,x,y);}}
static void rec(int j,U a,U b){if(stop)return;if(++nodes>BUD){stop=1;return;}
 // fin possible : q_{j-1}!=0
 if(j>1&&q[j-1]){int ok=1;U x=a,y=b;int L=DP+j-1;for(int t=j;t<=L&&ok;t++){int s=0,r=0;for(int i=t-j+1;i<=DP;i++){s+=p[i]*q[t-i];r+=p[DP-i]*q[t-i];}if((s|r)&~1)ok=0;else{x|=(U)s<<t;y|=(U)r<<t;}}
  if(ok){int k=__builtin_popcountll(x);int m=calc(x,y,L,12);if(m){pairs++;if(k>=10){big++;if(m<=7)test7(x,y,L,m);if(m<64)H[m]++;}if(m<best[k]){best[k]=m;bA[k]=x;bB[k]=y;bL[k]=L;}}}}
 if(j+DP>LM)return;
 int s=0,r=0;for(int i=1;i<=DP&&i<=j;i++){s+=p[i]*q[j-i];r+=p[DP-i]*q[j-i];}
 for(int v=0;v<2;v++){int z=v-s;int w=p[DP]*z+r;if(w&~1)continue;q[j]=z;rec(j+1,a|(U)v<<j,b|(U)w<<j);}}
int main(int c,char**v){DP=atoi(v[1]);LM=atoi(v[2]);BUD=atol(v[3]);for(int i=0;i<80;i++)best[i]=999;long np=0,cut=0;long tot=2;for(int i=1;i<DP;i++)tot*=3;
 for(long e=0;e<tot;e++){long t=e;p[0]=1;p[DP]=t&1?1:-1;t>>=1;for(int i=1;i<DP;i++){p[i]=t%3-1;t/=3;}
  int sy=1,an=1,cmp=0;for(int i=0;i<=DP;i++){if(p[i]!=p[DP-i])sy=0;if(p[i]!=-p[DP-i])an=0;}if(sy||an)continue;
  for(int i=0;i<=DP&&!cmp;i++)cmp=p[i]*p[DP]*1-p[DP-i]*1*p[0]*1;/* P ou miroir */ if(p[DP]==1&&cmp<0)continue;
  np++;nodes=0;stop=0;q[0]=1;U a=1,b=p[DP]&1;if(p[DP]<0)continue; /* A0=B0=1 impose p_D=1 */ rec(1,a,b);cut+=stop;if(stop){printf("interrompu P=");for(int i=0;i<=DP;i++)printf(" %d",p[i]);puts("");}}
 printf("DP=%d L<=%d facteurs %ld interrompus %ld paires %ld dont n>=10 %ld | n>=10, histogramme:",DP,LM,np,cut,pairs,big);for(int m=0;m<13;m++)printf(" m%d:%ld",m,H[m]);
 printf(" | m=7: famille %ld, autres %ld",fam7,autre);if(0)for(int k=0;k<80;k++)if(best[k]<=7)printf(" n%d:%d(L%d)",k,best[k],bL[k]);puts("");}
