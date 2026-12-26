/* All stacks of N layers of equal crossing time (every sequence of faces, up to a flip): which ones transmit the same
   light? Equality is tested modulo 2^61 - 1 at one random setting; general_rule.py checks each family at 4 others.
   gcc -O3 -march=native all_stacks.c -o all_stacks && ./all_stacks 3 29 > families.txt    (about 1 minute, 5 GB) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 W;typedef uint64_t u;
#define P ((1ULL<<61)-1)
static inline u mu(u a,u b){W x=(W)a*b;u r=(u)(x&P)+(u)(x>>61);return r>=P?r-P:r;}
static inline u ad(u a,u b){u r=a+b;return r>=P?r-P:r;}static inline u ne(u a){return a?P-a:0;}
static u pw(u a,u e){u r=1;while(e){if(e&1)r=mu(r,a);a=mu(a,a);e>>=1;}return r;}
u c,s,z,y,*H;long nh;int N;
static void go(int pos,u A,u B,uint32_t m){ // first row of the product; m = faces already placed
  if(pos==N){return;}
  u a=A,b=B;
  for(int p=pos+1;p<=N;p++){a=mu(a,y);b=mu(b,z);u a2=ad(mu(a,c),mu(b,s)),b2=ad(mu(a,s),ne(mu(b,c)));
    if(p==N){uint32_t r=0;for(int i=0;i<N;i++)if(m>>i&1)r|=1u<<(N-i);r|=1;uint32_t full=m|1u<<N;if(full<=r)  H[nh++]=a2;}
    else go(p,a2,b2,m|1u<<p);}}
static u *want;static long nw;static int cmp(const void*a,const void*b){u x=*(u*)a,q=*(u*)b;return x<q?-1:x>q;}
static void go2(int pos,u A,u B,uint32_t m){if(pos==N)return;u a=A,b=B;
  for(int p=pos+1;p<=N;p++){a=mu(a,y);b=mu(b,z);u a2=ad(mu(a,c),mu(b,s)),b2=ad(mu(a,s),ne(mu(b,c)));
    if(p==N){uint32_t r=0;for(int i=0;i<N;i++)if(m>>i&1)r|=1u<<(N-i);r|=1;uint32_t full=m|1u<<N;if(full<=r&&bsearch(&a2,want,nw,8,cmp))printf("%d %llu %u\n",N,(unsigned long long)a2,full);}
    else go2(p,a2,b2,m|1u<<p);}}
static void radix(u*a,long n){u*b=malloc(n*8);for(int sh=0;sh<61;sh+=11){static long k[2049];for(int i=0;i<2049;i++)k[i]=0;for(long i=0;i<n;i++)k[((a[i]>>sh)&2047)+1]++;for(int i=0;i<2048;i++)k[i+1]+=k[i];for(long i=0;i<n;i++)b[k[(a[i]>>sh)&2047]++]=a[i];u*t=a;a=b;b=t;}
  free(b);}
int main(int n,char**v){int lo=atoi(v[1]),hi=atoi(v[2]);u t=1234567890123457ULL,i=pw(ad(1,mu(t,t)),P-2);c=mu(ad(1,ne(mu(t,t))),i);s=mu(ad(t,t),i);z=987654321987654321ULL;y=pw(z,P-2);
 H=malloc(((1UL<<(hi-2))+(1UL<<(hi/2+1)))*8);
 for(N=lo;N<=hi;N++){nh=0;go(0,c,s,1);radix(H,nh);want=malloc(8*4000000);nw=0;for(long k=1;k<nh;k++)if(H[k]==H[k-1]&&(nw==0||want[nw-1]!=H[k]))want[nw++]=H[k];
  fprintf(stderr,"N=%d stacks %ld families with twins %ld\n",N,nh,nw);if(nw)go2(0,c,s,1);free(want);}}
