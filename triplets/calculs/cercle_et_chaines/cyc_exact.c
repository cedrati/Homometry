// Ensembles de Z_n, a rotation et miroir pres : paires de memes intervalles, nombre m d'accords de 3 notes differents, parite.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long U;typedef struct{U h;unsigned s;}R;static int cmp(const void*a,const void*b){const R*x=a,*y=b;return x->h<y->h?-1:x->h>y->h?1:(x->s>y->s)-(x->s<y->s);}
static int n;static unsigned rot(unsigned s){return (s<<1|s>>(n-1))&((1u<<n)-1);}static unsigned mir(unsigned s){unsigned r=0;for(int i=0;i<n;i++)if(s>>i&1)r|=1u<<((n-i)%n);return r;}
static unsigned can(unsigned s){unsigned b=~0u;for(int k=0;k<2;k++){for(int i=0;i<n;i++){if(s<b)b=s;s=rot(s);}s=mir(s);}return b;}
static int id[32][32],nt,rep[600][2];static int c1[600];
static void tri(unsigned s,int g){int e[32],m=0;for(int i=0;i<n;i++)if(s>>i&1)e[m++]=i;for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++)c1[id[e[j]-e[i]][e[k]-e[i]]]+=g;}
int main(int c,char**v){U Z[32],x=88172645463325252ull;for(int i=0;i<32;i++){x^=x<<13;x^=x>>7;x^=x<<17;Z[i]=x|1;}
 for(n=6;n<=atoi(v[1]);n++){nt=0;memset(id,-1,sizeof id);for(int a=1;a<n;a++)for(int b=a+1;b<n;b++){unsigned t=can(1|1u<<a|1u<<b);int f=-1;for(int i=0;i<nt;i++)if((unsigned)rep[i][0]==t)f=i;if(f<0){rep[nt][0]=t;f=nt++;}id[a][b]=f;}
  size_t N=0;R*a=malloc(sizeof(R)<<(n>16?n-4:n));for(unsigned s=1;s<1u<<n;s+=2){if(can(s)!=s)continue;U h=0;for(int d=1;d<=n/2;d++){unsigned r=s;for(int i=0;i<d;i++)r=rot(r);h+=Z[d]*__builtin_popcount(s&r);}h+=Z[0]*__builtin_popcount(s);a[N].h=h;a[N++].s=s;}
  qsort(a,N,sizeof(R),cmp);long P=0,coll=0,bad=0,H[12]={0};int best[33];for(int i=0;i<33;i++)best[i]=999;unsigned ex[2]={0,0};
  for(size_t i=0;i<N;){size_t j=i;while(j<N&&a[j].h==a[i].h)j++;for(size_t p=i;p<j;p++)for(size_t q=p+1;q<j;q++){{int ok=1;for(int d=0;d<=n/2&&ok;d++){unsigned r1=a[p].s,r2=a[q].s;for(int i=0;i<d;i++){r1=rot(r1);r2=rot(r2);}if(__builtin_popcount(a[p].s&r1)!=__builtin_popcount(a[q].s&r2))ok=0;}if(!ok){coll++;continue;}}P++;memset(c1,0,sizeof c1);tri(a[p].s,1);tri(a[q].s,-1);int m=0;int w[32]={0};
     for(int t=0;t<nt;t++)if(c1[t]){if(c1[t]>0)m+=c1[t];int e[3],k=0;for(int u=0;u<n;u++)if(rep[t][0]>>u&1)e[k++]=u;for(int u=0;u<3;u++){int z=((e[(u+1)%3]+e[(u+2)%3]-2*e[u])%n+n)%n;w[z]+=abs(c1[t]);w[(n-z)%n]+=abs(c1[t]);}}
     for(int z=1;2*z<n;z++)if(w[z]&1){bad++;break;}
     int k=__builtin_popcount(a[p].s);if(m<best[k])best[k]=m;H[m>11?11:m]++;if(n==12&&k==4&&!ex[0]){ex[0]=a[p].s;ex[1]=a[q].s;}}i=j;}
  printf("n=%d collisions %ld paires %ld parite violee %ld | histogramme m:",n,coll,P,bad);for(int m=0;m<12;m++)printf(" %ld",H[m]);printf(" | min par taille:");for(int k=0;k<=n;k++)if(best[k]<999)printf(" %d:%d",k,best[k]);puts("");fflush(stdout);
  if(n==12){printf("  4 notes : ");for(int z=0;z<2;z++){for(int i=0;i<12;i++)if(ex[z]>>i&1)printf("%d ",i);printf("/ ");}puts("");}
  free(a);}}
