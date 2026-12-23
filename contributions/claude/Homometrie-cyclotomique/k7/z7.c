/* paires homométriques de 7 points dans Z, diamètre D <= DMAX : 0 et D dans l'ensemble, A <= miroir. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { uint8_t k[21]; uint8_t s[7]; } E;
static int cmpE(const void*a,const void*b){ return memcmp(a,b,21+7); }
int main(int c,char**v){ int DMAX=atoi(v[1]); size_t cap=1<<22,n=0; E*T=malloc(cap*sizeof(E));
 for(int D=6;D<=DMAX;D++){ int x[5];
  for(x[0]=1;x[0]<D;x[0]++)for(x[1]=x[0]+1;x[1]<D;x[1]++)for(x[2]=x[1]+1;x[2]<D;x[2]++)for(x[3]=x[2]+1;x[3]<D;x[3]++)for(x[4]=x[3]+1;x[4]<D;x[4]++){
   int S[7]={0,x[0],x[1],x[2],x[3],x[4],D}, R[7]; for(int i=0;i<7;i++) R[i]=D-S[6-i];
   if(memcmp(S,R,sizeof S)>0) continue;
   E e; int m=0; for(int i=0;i<7;i++)for(int j=i+1;j<7;j++) e.k[m++]=S[j]-S[i];
   for(int i=1;i<21;i++){uint8_t t=e.k[i];int j=i-1;while(j>=0&&e.k[j]>t){e.k[j+1]=e.k[j];j--;}e.k[j+1]=t;}
   for(int i=0;i<7;i++) e.s[i]=S[i];
   if(n==cap){cap*=2;T=realloc(T,cap*sizeof(E));} T[n++]=e; }}
 qsort(T,n,sizeof(E),cmpE);
 for(size_t i=0;i<n;){ size_t j=i+1; while(j<n&&!memcmp(T[j].k,T[i].k,21)) j++;
  if(j-i>=2){ for(size_t t=i;t<j;t++){ printf(t==i?"":" ; "); for(int q=0;q<7;q++) printf("%d ",T[t].s[q]); } printf("\n"); }
  i=j; }
 fprintf(stderr,"ensembles=%zu\n",n); }
