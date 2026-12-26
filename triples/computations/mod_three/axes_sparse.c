/* Note 30. A second, separately written search for products with empty axes and m <= 6 (or 7),
   among sparse polynomials and quotients of sparse polynomials by 1 - y^k. A = P Q, B = P Q*.
   usage: ./axes_sparse mode seconds part     (part 0 or 1: each does half of the P)
   mode 14: P with at most 4 terms, degree <= 12; Q with at most 5 terms, degree 8 to 24; coefficients +-1
   mode 4: P of degree <= 5, Q of degree <= 40;  mode 6: P of degree 3 to 6, Q of degree <= 26; coefficients of P: -1, 0, 1
   mode 1: coefficients -2 to 2, any ends: finds the counterexamples to the first form of the conjecture */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define L 72
typedef struct{int d;signed char c[L];}P;
typedef struct{P*a;long n,cap;}V;
static int EQ=0;
static void push(V*v,const int*c,int d){ // canonical: up to sign and mirror; reject +-sym
  int s=1,a=1;for(int i=0;i<=d;i++){s&=c[i]==c[d-i];a&=c[i]==-c[d-i];}
  if(s||a||!c[0]||!c[d])return; if(EQ&&c[0]!=c[d])return;
  int best=0; // compare 4 variants
  for(int k=1;k<4;k++){int sg=k&1?-1:1,mi=k>>1;for(int i=0;i<=d;i++){int x=sg*(mi?c[d-i]:c[i]);if(x!=c[i]){if(x>c[i])best=1;break;}}}
  if(best)return;
  if(v->n==v->cap){v->cap=v->cap?2*v->cap:1024;v->a=realloc(v->a,v->cap*sizeof(P));}
  P*p=v->a+v->n++;memset(p,0,sizeof*p);p->d=d;for(int i=0;i<=d;i++)p->c[i]=c[i];}
static void dense(V*v,int dmin,int dmax,int lo,int hi,int endmax){int c[L];
  for(int d=dmin;d<=dmax;d++){memset(c,0,sizeof c);for(int i=0;i<=d;i++)c[i]=lo;
    for(;;){if(abs(c[0])<=endmax&&abs(c[d])<=endmax)push(v,c,d);int i=0;while(i<=d&&c[i]==hi)c[i++]=lo;if(i>d)break;c[i]++;}}}
static void sprec(V*v,int*c,int pos,int d,int left,int mx){ // choose interior terms
  push(v,c,d);if(!left)return;
  for(int i=pos;i<d;i++)for(int x=-mx;x<=mx;x++)if(x){c[i]=x;sprec(v,c,i+1,d,left-1,mx);c[i]=0;}}
static void sparse(V*v,int dmin,int dmax,int inner,int mx,int endmax){int c[L];
  for(int d=dmin;d<=dmax;d++)for(int a=1;a<=endmax;a++)for(int b=-endmax;b<=endmax;b++)if(b){memset(c,0,sizeof c);c[0]=a;c[d]=b;sprec(v,c,1,d,inner,mx);}}
static void quot(V*v,int dmax,int inner,int mx,int kmax){ // N/(1-y^k), N sparse
  V n={0};sparse(&n,4,dmax,inner,mx,1);
  for(long t=0;t<n.n;t++)for(int k=1;k<=kmax;k++){P*p=n.a+t;int c[L]={0},ok=1;
    for(int i=0;i<=p->d;i++){c[i]=p->c[i]+(i>=k?c[i-k]:0);if(abs(c[i])>100)ok=0;}
    for(int i=p->d-k+1;i<=p->d;i++)if(i>=0&&c[i])ok=0;
    if(ok&&p->d-k>=2)push(v,c,p->d-k);}
  free(n.a);}
static int G[2*L][2*L];
static long normF(const int*A,const int*B,int R){
  for(int i=0;i<=2*R;i++)memset(G[i],0,sizeof(int)*(2*R+1));
  for(int s=0;s<2;s++){const int*X=s?B:A;int sg=s?-1:1;
   for(int i=0;i<=R;i++)if(X[i])for(int j=0;j<=R;j++)if(X[j]){int u=sg*X[i]*X[j];for(int k=0;k<=R;k++)if(X[k]){int w=u*X[k];G[i-k+R][j-k+R]+=w;G[k-i+R][k-j+R]+=w;}}}
  long N=0;for(int i=0;i<=2*R;i++)for(int j=0;j<=2*R;j++)N+=abs(G[i][j]);
  for(int i=-R;i<=R;i++)if(G[R][i+R]||G[i+R][R]||G[i+R][i+R]){puts("AXIS BUG");exit(1);}
  return N;}
static void show(P*p){putchar('(');for(int i=0;i<=p->d;i++)printf("%d ",p->c[i]);putchar(')');}
int main(int ac,char**av){int mode=atoi(av[1]);if(mode>10)EQ=1;double lim=ac>2?atof(av[2]):100;int part=ac>3?atoi(av[3]):0;V p={0},q={0};int same=0;
 switch(mode){
 case 1:dense(&p,2,6,-2,2,2);q=p;same=1;break;
 case 2:dense(&p,2,4,-2,2,2);dense(&q,7,11,-1,1,1);break;
 case 3:sparse(&p,2,14,2,1,2);sparse(&q,2,20,2,1,2);break;
 case 4:dense(&p,2,5,-1,1,1);quot(&q,40,2,1,8);break;
 case 5:sparse(&p,2,12,1,3,3);sparse(&q,2,30,1,3,3);break;
 case 6:dense(&p,3,6,-1,1,1);quot(&q,26,4,1,6);break;
 case 7:dense(&p,2,4,-4,4,4);q=p;same=1;break;
 case 11:dense(&p,2,8,-2,2,1);q=p;same=1;break;
 case 12:dense(&p,2,6,-3,3,1);q=p;same=1;break;
 case 13:dense(&p,3,6,-1,1,1);dense(&q,8,13,-1,1,1);break;
 case 14:sparse(&p,2,12,2,1,1);sparse(&q,8,24,3,1,1);break;
 case 16:dense(&p,2,4,-9,9,1);q=p;same=1;break;
 case 17:dense(&p,3,7,-1,1,1);dense(&q,12,17,0,1,1);break;
 case 8:dense(&p,2,3,-3,3,3);dense(&q,12,15,0,1,1);break;
 }
 printf("mode %d: %ld x %ld\n",mode,p.n,q.n);fflush(stdout);
 clock_t t0=clock();long tot=0,cub=0,emp=0,w9=0,bad=0,uni=0,seven=0,min=1<<30;long done=0,big=0;
 for(long a=part;a<p.n;a+=2){ if((double)(clock()-t0)/CLOCKS_PER_SEC>lim)break; done++;
  P*x=p.a+a;for(long b=same?a:0;b<q.n;b++){P*y=q.a+b;int R=x->d+y->d;int A[2*L]={0},B[2*L]={0};tot++;
   for(int i=0;i<=x->d;i++){int c=x->c[i];if(c)for(int j=0;j<=y->d;j++){A[i+j]+=c*y->c[j];B[i+j]+=c*y->c[y->d-j];}}
   long s=0;for(int i=0;i<=R;i++)s+=(long)A[i]*A[i]*A[i]-(long)B[i]*B[i]*B[i];if(s)continue;cub++;
   int ok=1;for(int d=1;d<=R&&ok;d++){long g=0;for(int i=0;i+d<=R;i++)g+=(long)A[i]*A[i+d]*(A[i]+A[i+d])-(long)B[i]*B[i+d]*(B[i]+B[i+d]);if(g)ok=0;}
   if(!ok)continue;emp++;
   long mx=0;for(int i=0;i<=R;i++){if(labs(A[i])>mx)mx=labs(A[i]);}if(mx>=2)big++;
   long N=normF(A,B,R);int wa=0,wb=0;for(int i=0;i<=x->d;i++)wa+=x->c[i];for(int i=0;i<=y->d;i++)wb+=y->c[i];int w=abs(wa*wb);
   if(N%24){puts("not mult 24");}
   if(N<=144){if(w==9)w9++;else{int e=abs(x->c[0])==1&&x->c[0]==x->c[x->d]&&abs(y->c[0])==1&&y->c[0]==y->c[y->d];int f=abs(x->c[0]*x->c[x->d]*y->c[0]*y->c[y->d])==1;bad++;if(f)uni++;if(e||(f&&uni<=5)||bad<=1)printf(e?"*** EQUAL UNIT ENDS ":f?"unit ends, opposite signs ":"non-unit ends ");if(e||(f&&uni<=5)||bad<=1)printf("COUNTEREXAMPLE m=%ld w=%d ",N/24,w);if(e||(f&&uni<=5)||bad<=1){show(x);show(y);puts("");}fflush(stdout);}}
   else if(N==168){seven++;if(seven<=2){printf(" m=7 w=%d ",w);show(x);show(y);puts("");}}
   if(w!=9&&N<min)min=N;
  }}
 printf("mode %d part %d: P done %ld/%ld products %ld cubes-ok %ld empty axes %ld (of which |coef|>=2: %ld) m<=6 weight9 %ld, bad %ld (unit ends %ld), m=7 %ld, min m (w!=9) %.2f, %.0fs\n",mode,part,done,(p.n+1-part)/2,tot,cub,emp,big,w9,bad,uni,seven,min/24.,(double)(clock()-t0)/CLOCKS_PER_SEC);}
