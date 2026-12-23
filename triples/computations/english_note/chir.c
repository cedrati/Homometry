#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N;static unsigned rev(unsigned s){unsigned r=0;for(int i=0;i<=N;i++)if(s>>i&1)r|=1u<<(N-i);return r;}
int main(int c,char**v){int N1=atoi(v[1]),N2=atoi(v[2]);int gb[40];for(int i=0;i<40;i++)gb[i]=1<<30;unsigned gs[40];int gn[40];
 for(N=N1;N<=N2;N++){int best[40];long cnt[40]={0};unsigned bs[40];for(int i=0;i<40;i++)best[i]=1<<30;
 unsigned M=(1u<<(N+1))-1;
 for(unsigned t=0;t<1u<<(N-1);t++){unsigned s=1u|t<<1|1u<<N,r=rev(s);if(r<=s)continue;int k=__builtin_popcount(s),b=best[k],m=0;
  // T(p,q)=|s & s>>p & s>>(p+q)|
  for(int p=1;p<N&&m<=b;p++){unsigned u=s&s>>p;for(int q=p+1;p+q<=N;q++){unsigned h=s>>(p+q);int d=__builtin_popcount(u&h)-__builtin_popcount(s&s>>q&h);m+=d<0?-d:d;if(m>b)break;}}
  if(m<b){best[k]=m;cnt[k]=0;bs[k]=s;}if(m==best[k])cnt[k]++;}
 printf("N=%d",N);for(int k=0;k<40;k++)if(best[k]<1<<30){printf(" k%d:%d(x%ld)",k,best[k],cnt[k]);if(best[k]<gb[k]){gb[k]=best[k];gs[k]=bs[k];gn[k]=N;}}puts("");fflush(stdout);}
 for(int k=0;k<40;k++)if(gb[k]<1<<30){printf("k%d t%d ",k,gb[k]);for(int i=0;i<=gn[k];i++)putchar(gs[k]>>i&1?'1':'0');puts("");}}
