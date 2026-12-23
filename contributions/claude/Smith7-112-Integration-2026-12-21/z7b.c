/* Paires homométriques de 7 points dans Z, par diamètre D (les paires homométriques ont le même diamètre :
   c'est la plus grande distance). Traitement D par D : mémoire O(C(D-1,5)). Clé exacte (21 octets), tri complet.
   usage : ./z7b DMIN DMAX   (D <= 255)   Claude, 19/12/2026 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { uint8_t k[21]; uint8_t s[7]; } E;
static int cmpE(const void*a,const void*b){ return memcmp(a,b,21+7); }
int main(int c,char**v){ int DMIN=atoi(v[1]), DMAX=atoi(v[2]); size_t cap=1<<20; E*T=malloc(cap*sizeof(E));
 for(int D=DMIN;D<=DMAX;D++){ size_t n=0; int x[5];
  for(x[0]=1;x[0]<D;x[0]++)for(x[1]=x[0]+1;x[1]<D;x[1]++)for(x[2]=x[1]+1;x[2]<D;x[2]++)for(x[3]=x[2]+1;x[3]<D;x[3]++)for(x[4]=x[3]+1;x[4]<D;x[4]++){
   int S[7]={0,x[0],x[1],x[2],x[3],x[4],D}, R[7]; for(int i=0;i<7;i++) R[i]=D-S[6-i];
   if(memcmp(S,R,sizeof S)>0) continue;
   E e; int m=0; for(int i=0;i<7;i++)for(int j=i+1;j<7;j++) e.k[m++]=S[j]-S[i];
   for(int i=1;i<21;i++){uint8_t t=e.k[i];int j=i-1;while(j>=0&&e.k[j]>t){e.k[j+1]=e.k[j];j--;}e.k[j+1]=t;}
   for(int i=0;i<7;i++) e.s[i]=S[i];
   if(n==cap){cap*=2;T=realloc(T,cap*sizeof(E));} T[n++]=e; }
  qsort(T,n,sizeof(E),cmpE); long np=0;
  for(size_t i=0;i<n;){ size_t j=i+1; while(j<n&&!memcmp(T[j].k,T[i].k,21)) j++;
   if(j-i>=2){ np++; for(size_t t=i;t<j;t++){ printf(t==i?"":" ; "); for(int q=0;q<7;q++) printf("%d ",T[t].s[q]); } printf("\n"); }
   i=j; }
  fprintf(stderr,"D=%d ensembles=%zu groupes=%ld\n",D,n,np); fflush(stdout); }
}
