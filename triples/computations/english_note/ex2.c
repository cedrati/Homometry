#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long U;typedef struct{U h;unsigned s;}R;
static int cmp(const void*a,const void*b){const R*x=a,*y=b;return x->h<y->h?-1:x->h>y->h?1:(x->s>y->s)-(x->s<y->s);}
static U Z[40];int N;
static unsigned rev(unsigned s){unsigned r=0;for(int i=0;i<=N;i++)if(s>>i&1)r|=1u<<(N-i);return r;}
static short T[40][40];static long H[40][64];
static void tri(unsigned s,int g){int e[40],m=0;for(int i=0;i<=N;i++)if(s>>i&1)e[m++]=i;
 for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++){int p=e[j]-e[i],q=e[k]-e[j];if(p>q){int t=p;p=q;q=t;}T[p][q]+=g;}}
int main(int c,char**v){N=atoi(v[1]);U x=88172645463325252ull;for(int i=0;i<40;i++){x^=x<<13;x^=x>>7;x^=x<<17;Z[i]=x|1;}
 size_t cap=(1u<<(N-2))+(1u<<(N/2+1)),n=0;R*a=malloc(cap*sizeof(R));
 for(unsigned t=0;t<1u<<(N-1);t++){unsigned s=1u|t<<1|1u<<N;if(rev(s)<s)continue;U h=0;for(int d=1;d<=N;d++)h+=Z[d]*__builtin_popcount(s&s>>d);a[n].h=h;a[n++].s=s;}
 qsort(a,n,sizeof(R),cmp);int best[40];long cnt[40]={0};unsigned bs[40][2];for(int i=0;i<40;i++)best[i]=1<<30;long pairs=0,faux=0;
 for(size_t i=0;i<n;){size_t j=i;while(j<n&&a[j].h==a[i].h)j++;
  for(size_t p=i;p<j;p++)for(size_t q=p+1;q<j;q++){int bad=0;for(int d=1;d<=N;d++)if(__builtin_popcount(a[p].s&a[p].s>>d)!=__builtin_popcount(a[q].s&a[q].s>>d))bad=1;if(bad){faux++;continue;}pairs++;memset(T,0,sizeof T);tri(a[p].s,1);tri(a[q].s,-1);int m=0;for(int u=0;u<=N;u++)for(int w=u;w<=N;w++)m+=T[u][w]>0?T[u][w]:0;
   int k=__builtin_popcount(a[p].s);H[k][m>63?63:m]++;if(m<best[k]){best[k]=m;cnt[k]=0;bs[k][0]=a[p].s;bs[k][1]=a[q].s;}if(m==best[k])cnt[k]++;}
  i=j;}
 printf("N=%d paires %ld collisions parasites %ld :",N,pairs,faux);for(int k=0;k<40;k++)if(best[k]<1<<30)printf(" k%d:%d(x%ld)",k,best[k],cnt[k]);puts("");
 for(int k=0;k<40;k++)if(best[k]<=7){printf("   k%d m%d ",k,best[k]);for(int z=0;z<2;z++){for(int i=0;i<=N;i++)putchar(bs[k][z]>>i&1?'1':'0');putchar(' ');}puts("");}
 for(int g=0;g<2;g++){printf("   histogramme %s :",g?"k>=10":"k<=9");for(int m=0;m<13;m++){long z=0;for(int k=g?10:0;k<(g?40:10);k++)z+=H[k][m];printf(" m%d:%ld",m,z);}puts("");}
 fflush(stdout);}
