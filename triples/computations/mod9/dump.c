// toutes les paires homometriques de diametre N : plus grand cote restant = N ? pgcd des cotes restants vs pgcd des ensembles ; m<=6 -> n ?
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long U;typedef struct{U h;unsigned s;}R;static int cmp(const void*a,const void*b){const R*x=a,*y=b;return x->h<y->h?-1:x->h>y->h;}
static int N;static unsigned rev(unsigned s){unsigned r=0;for(int i=0;i<=N;i++)if(s>>i&1)r|=1u<<(N-i);return r;}
static int g_(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int T[40][40];static void tri(unsigned s,int g){int e[40],m=0;for(int i=0;i<=N;i++)if(s>>i&1)e[m++]=i;for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++){int p=e[j]-e[i],q=e[k]-e[j];if(p>q){int t=p;p=q;q=t;}T[p][q]+=g;}}
int main(int c,char**v){U Z[40],x=88172645463325252ull;for(int i=0;i<40;i++){x^=x<<13;x^=x>>7;x^=x<<17;Z[i]=x|1;}
 long tot=0,badD=0,badG=0;static long H[40][8];
 for(N=5;N<=atoi(v[1]);N++){size_t cap=(1u<<(N-2))+(1u<<(N/2+1)),n=0;R*a=malloc(cap*sizeof(R));
  for(unsigned t=0;t<1u<<(N-1);t++){unsigned s=1u|t<<1|1u<<N;if(rev(s)<s)continue;U h=0;for(int d=1;d<=N;d++)h+=Z[d]*__builtin_popcount(s&s>>d);a[n].h=h;a[n++].s=s;}
  qsort(a,n,sizeof(R),cmp);
  for(size_t i=0;i<n;){size_t j=i;while(j<n&&a[j].h==a[i].h)j++;for(size_t p=i;p<j;p++)for(size_t q=p+1;q<j;q++){memset(T,0,sizeof T);tri(a[p].s,1);tri(a[q].s,-1);int L=0,g=0,m=0,gs=0;
    for(int u=0;u<=N;u++)for(int w=u;w<=N;w++)if(T[u][w]){if(u+w>L)L=u+w;g=g_(g,g_(u,w));if(T[u][w]>0)m+=T[u][w];}
    for(int u=1;u<=N;u++)if((a[p].s|a[q].s)>>u&1)gs=g_(gs,u);tot++;if(L!=N)badD++;if(g!=gs){badG++;if(badG<6)printf("pgcd %d vs %d N=%d n=%d m=%d %x %x\n",g,gs,N,__builtin_popcount(a[p].s),m,a[p].s,a[q].s);}
    if(m<8){H[__builtin_popcount(a[p].s)][m]++;printf("PAIRE %d %u %u %d\n",N,a[p].s,a[q].s,m);}}i=j;}free(a);}
 printf("paires %ld ; plus grand cote != diametre : %ld ; pgcd different : %ld\n",tot,badD,badG);for(int n=0;n<40;n++){int z=0;for(int m=0;m<8;m++)z|=H[n][m]>0;if(z){printf("n=%d :",n);for(int m=3;m<8;m++)printf(" m%d:%ld",m,H[n][m]);puts("");}}}
