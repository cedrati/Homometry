// Loops in two general matrices of determinant 1: which pairs with the same trace come from one use of the general rule,
// up to a mirror image? BAD marks a pair that does not. Usage: ./closed_words 12 27
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u;typedef unsigned __int128 U;
#define P ((1ULL<<61)-1)
static u mul(u a,u b){U t=(U)a*b;u r=(u)(t&P)+(u)(t>>61);return r>=P?r-P:r;}
static u add(u a,u b){u r=a+b;return r>=P?r-P:r;}
static u sub(u a,u b){return a>=b?a-b:a+P-b;}
static u pw(u a,u e){u r=1;for(;e;e>>=1){if(e&1)r=mul(r,a);a=mul(a,a);}return r;}
typedef struct{u a,b,c,d;}M;
static M mm(M x,M y){M r={add(mul(x.a,y.a),mul(x.b,y.c)),add(mul(x.a,y.b),mul(x.b,y.d)),add(mul(x.c,y.a),mul(x.d,y.c)),add(mul(x.c,y.b),mul(x.d,y.d))};return r;}
static u s=88172645463325252ULL;static u rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s%P;}
static M rm(){M r;r.a=rn();r.b=rn();r.c=rn();r.d=mul(add(1,mul(r.b,r.c)),pw(r.a,P-2));return r;}
M G[3][2];int n;
typedef struct{u t0,t1,t2;unsigned w;}R;
static int cmp(const void*x,const void*y){const R*a=x,*b=y;if(a->t0!=b->t0)return a->t0<b->t0?-1:1;if(a->t1!=b->t1)return a->t1<b->t1?-1:1;if(a->t2!=b->t2)return a->t2<b->t2?-1:1;return a->w<b->w?-1:a->w>b->w;}
static unsigned rotw(unsigned w,int k){return ((w<<k)|(w>>(n-k)))&((1u<<n)-1);}
static unsigned revw(unsigned w){unsigned r=0;for(int i=0;i<n;i++)r|=((w>>i)&1)<<(n-1-i);return r;}
static unsigned canon(unsigned w){unsigned m=w;for(int i=1;i<n;i++){unsigned q=rotw(w,i);if(q<m)m=q;}return m;}
static u V[40][41][3];// traceless part of piece start i length l: (a-d,b,c)
static int one(unsigned w,unsigned x){
 int a[80],b[80];for(int i=0;i<n;i++)a[i]=a[i+n]=(w>>(n-1-i))&1,b[i]=b[i+n]=(x>>(n-1-i))&1;
 for(int i=0;i<n;i++){M m={1,0,0,1};for(int l=1;l<=n;l++){m=mm(m,G[0][a[i+l-1]]);V[i][l][0]=sub(m.a,m.d);V[i][l][1]=m.b;V[i][l][2]=m.c;}}
 // eq[i][j]= common suffix-free matching computed directly
 for(int i=0;i<n;i++)for(int e=0;e<n;e++){
  // P1=a[i..i+l) sits at the end of the turn of b that ends at e+n
  for(int l=1;l<n-1;l++){int ok=1;for(int k=0;k<l;k++)if(a[i+k]!=b[(e+2*n-l+k)%n]){ok=0;break;}if(!ok)continue;
   for(int m=1;l+m<n;m++){ok=1;for(int k=0;k<m;k++)if(a[i+l+k]!=b[(e+2*n-l-m+k)%n]){ok=0;break;}if(!ok)continue;
    u*p=V[i][l],*q=V[(i+l)%n][m];u D[3]={sub(mul(p[1],q[2]),mul(p[2],q[1])),sub(mul(p[2],q[0]),mul(p[0],q[2])),sub(mul(p[0],q[1]),mul(p[1],q[0]))};
    if(!D[0]&&!D[1]&&!D[2])continue;
    char r[41]={0};r[l+m]=1;
    for(int z=l+m;z<n;z++)if(r[z])for(int t=1;z+t<=n;t++){if(r[z+t])continue;u*v=V[(i+z)%n][t];if(add(add(mul(D[0],v[0]),mul(D[1],v[1])),mul(D[2],v[2])))continue;
      ok=1;for(int k=0;k<t;k++)if(a[i+z+k]!=b[(e+2*n-z-t+k)%n]){ok=0;break;}if(ok)r[z+t]=1;}
    if(r[n])return 1;}}}
 return 0;}
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]);for(int i=0;i<3;i++)for(int j=0;j<2;j++)G[i][j]=rm();
 for(n=lo;n<=hi;n++){size_t N=0,cap=1<<16;R*L=malloc(cap*sizeof(R));
  for(unsigned w=0;w<(1u<<n);w++){int g=1;for(int i=1;i<n;i++)if(rotw(w,i)<w){g=0;break;}if(!g)continue;
   if(N==cap)L=realloc(L,(cap*=2)*sizeof(R));u t[3];for(int k=0;k<3;k++){M m=G[k][(w>>(n-1))&1];for(int i=n-2;i>=0;i--)m=mm(m,G[k][(w>>i)&1]);t[k]=add(m.a,m.d);}
   L[N++]=(R){t[0],t[1],t[2],w};}
  qsort(L,N,sizeof(R),cmp);long fam=0,nonmir=0,big=0,bad=0,pairs=0;
  for(size_t i=0;i<N;){size_t j=i+1;while(j<N&&L[j].t0==L[i].t0&&L[j].t1==L[i].t1&&L[j].t2==L[i].t2)j++;
   if(j-i>1){fam++;int k=j-i;if(k>big)big=k;int nm=0;unsigned mr=canon(revw(L[i].w));
    for(size_t q=i+1;q<j;q++)if(L[q].w!=mr)nm=1;
    if(nm){nonmir++;for(size_t p=i;p<j;p++)for(size_t q=p+1;q<j;q++){if(L[q].w==canon(revw(L[p].w)))continue;pairs++;
      if(!one(L[p].w,L[q].w)&&!one(L[p].w,revw(L[q].w))){if(bad++<6){printf("  BAD ");for(int z=n-1;z>=0;z--)putchar('a'+((L[p].w>>z)&1));putchar(' ');for(int z=n-1;z>=0;z--)putchar('a'+((L[q].w>>z)&1));puts("");}}}
     if(nonmir<=1){printf("  ex ");for(size_t p=i;p<j;p++){for(int z=n-1;z>=0;z--)putchar('a'+((L[p].w>>z)&1));putchar(' ');}puts("");}}}
   i=j;}
  printf("n=%d loops=%zu families=%ld beyond_mirror=%ld largest=%ld pairs=%ld unexplained=%ld\n",n,N,fam,nonmir,big,pairs,bad);fflush(stdout);free(L);}
}
