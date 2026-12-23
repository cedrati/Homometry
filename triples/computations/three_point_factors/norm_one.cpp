// Integer polynomials P with end coefficients 1 and inner coefficients in [-C,C]: which ones have t(P)=1 ?
#include <bits/stdc++.h>
using namespace std; static int p[40],N; static int U[64][64];
static int norm(){ memset(U,0,sizeof U); int o=N; for(int i=0;i<=N;i++)if(p[i])for(int j=0;j<=N;j++)if(p[j])for(int k=0;k<=N;k++)if(p[k]){int w=p[i]*p[j]*p[k];U[i-k+o][j-k+o]+=w;U[k-i+o][k-j+o]-=w;} int s=0;for(int a=0;a<=2*N;a++)for(int b=0;b<=2*N;b++)s+=abs(U[a][b]);return s;}
int main(){ N=2;p[0]=1;p[1]=3;p[2]=2;printf("1+3y+2y^2 : t=%g, P(1)=6\n",norm()/12.); memset(p,0,sizeof p);
 for(int C=1;C<=3;C++){ long tot=0,one=0,bad=0,low=0; for(N=2;N<=(C==1?13:C==2?9:7);N++){ long n=1;for(int i=1;i<N;i++)n*=2*C+1; for(long c=0;c<n;c++){long x=c;int nz=2;for(int i=1;i<N;i++){p[i]=x%(2*C+1)-C;x/=2*C+1;nz+=p[i]!=0;}p[0]=p[N]=1;
   int d=0;for(int i=0;i<=N;i++)d+=abs(p[i]-p[N-i]);if(!d)continue;tot++;int s=norm();if(s<6*d)low++;if(s==12){one++;bool ok=nz==3;for(int i=1;i<N;i++)if(p[i]&&p[i]!=1)ok=false;if(!ok)bad++;}}}
  printf("coefficients in [-%d,%d]: %ld non symmetric polynomials, t=1 for %ld, of which not 1+y^a+y^N: %ld ; norm below the edge bound: %ld\n",C,C,tot,one,bad,low);}}
