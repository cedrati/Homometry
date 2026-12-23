/* [Calc] k = 7 : toutes les paires homométriques non triviales de Z/p, p premier, à multiplicateur près.
   Normalisation (légitime car homométrie et relèvement sont invariants par x -> m x commun, et Δ est invariant
   par translation/réflexion de chaque ensemble séparément) : A et B contiennent {0,1}.
   On énumère S = {0,1,x,y,z,w}, 2 <= x < y < z < w <= p-1, avec S <= 1-S (réflexion), on hache la clé
   (21 distances min(d,p-d) triées ; v2 : regroupement par clé EXACTE), on trie par passes, et on sort chaque groupe de clés égales contenant
   au moins deux G-orbites distinctes (G = translations et réflexion).
   Sortie : "p forme1 ; forme2 ; ..." (formes G-canoniques). Claude, 18/12/2026.
   usage : ./balayage_k6 p passes */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define K 7
#define NP (K*(K-1)/2)
typedef struct { uint64_t h; uint64_t s; } En;
static int p;
static void key_of(const int *S, uint8_t *key){
  int m=0; for(int i=0;i<K;i++) for(int j=i+1;j<K;j++){ int d=S[j]-S[i]; if(d<0) d+=p; if(d>p-d) d=p-d; key[m++]=(uint8_t)d; }
  for(int i=1;i<NP;i++){ uint8_t v=key[i]; int j=i-1; while(j>=0 && key[j]>v){ key[j+1]=key[j]; j--; } key[j+1]=v; }
}
static uint64_t hash_key(const uint8_t *key){
  uint64_t h=0x9E3779B97F4A7C15ULL; for(int i=0;i<NP;i++){ h^=key[i]; h*=0xBF58476D1CE4E5B9ULL; h^=h>>31; } return h;
}
static int cmpi(const void*a,const void*b){ return *(int*)a-*(int*)b; }
static void canon(const int *S, int *best){ /* forme minimale lexicographique sous translations et réflexion */
  int first=1, C[K], T[K];
  for(int s=0;s<2;s++) for(int t=0;t<K;t++){
    for(int i=0;i<K;i++){ int v = s? (p - S[i]) % p : S[i]; T[i]=v; }
    int base=T[t]; for(int i=0;i<K;i++) C[i]=((T[i]-base)%p+p)%p;
    qsort(C,K,sizeof(int),cmpi);
    if(first || memcmp(C,best,sizeof C)<0){ memcpy(best,C,sizeof C); first=0; }
  }
}
static int cmpe(const void*a,const void*b){ const En*x=a,*y=b; return x->h<y->h?-1:x->h>y->h?1:(x->s<y->s?-1:x->s>y->s); }
static void unpack(uint64_t s, int *S){ S[0]=0; S[1]=1; for(int i=0;i<K-2;i++) S[2+i]=(s>>(9*i))&511; }
int main(int argc,char**argv){
  p=atoi(argv[1]); int P=atoi(argv[2]);
  size_t cap = 1<<20; En *T = malloc(cap*sizeof(En)); long ngroups=0, nsets=0;
  for(int pass=0; pass<P; pass++){
    size_t n=0; int S[K]; S[0]=0; S[1]=1; uint8_t key[NP]; int x[K-2];
    for(int i=0;i<K-2;i++) x[i]=2+i;
    while(1){
      for(int i=0;i<K-2;i++) S[2+i]=x[i];
      int R[K]; R[0]=0; R[1]=1; for(int i=0;i<K-2;i++) R[2+i]=(1-x[K-3-i]+p)%p;
      int cmp=0; for(int i=2;i<K && !cmp;i++) cmp=(S[i]<R[i])?-1:(S[i]>R[i])?1:0;
      int skip = (cmp>0);
      if(!skip){
      key_of(S,key); uint64_t h=hash_key(key);
      if(pass==0) nsets++;
      if((int)(h % (uint64_t)P) == pass){
        if(n==cap){ cap*=2; T=realloc(T,cap*sizeof(En)); if(!T){fprintf(stderr,"mem\n"); return 1;} }
        uint64_t pk=0; for(int i=0;i<K-2;i++) pk |= ((uint64_t)x[i])<<(9*i);
        T[n].h=h; T[n].s=pk; n++;
      }
      }
      /* combinaison suivante de K-2 éléments dans [2, p-1] */
      int i=K-3; while(i>=0 && x[i]==p-1-(K-3-i)) i--;
      if(i<0) break;
      x[i]++; for(int j=i+1;j<K-2;j++) x[j]=x[j-1]+1;
    }
    qsort(T,n,sizeof(En),cmpe);
    for(size_t i=0;i<n;){
      size_t j=i+1; while(j<n && T[j].h==T[i].h) j++;
      if(j-i>=2){
        /* v2 : regroupement par clé exacte à l'intérieur du groupe de même hachage (aucun faux négatif possible) */
        size_t m=j-i; uint8_t (*KK)[NP]=malloc(m*sizeof *KK); int (*FF)[K]=malloc(m*sizeof *FF); int *used=calloc(m,sizeof(int));
        for(size_t t=0;t<m;t++){ int S1[K]; unpack(T[i+t].s,S1); key_of(S1,KK[t]); canon(S1,FF[t]); }
        for(size_t a=0;a<m;a++){ if(used[a]) continue;
          int (*F)[K]=malloc(m*sizeof *F); int nf=0;
          for(size_t b2=a;b2<m;b2++){ if(used[b2] || memcmp(KK[a],KK[b2],NP)) continue; used[b2]=1;
            int seen=0; for(int q=0;q<nf;q++) if(!memcmp(F[q],FF[b2],sizeof(int)*K)) seen=1;
            if(!seen){ memcpy(F[nf],FF[b2],sizeof(int)*K); nf++; } }
          if(nf>=2){ ngroups++; printf("%d",p); for(int u=0;u<nf;u++){ printf(u?" ;":""); for(int v=0;v<K;v++) printf(" %d",F[u][v]); } printf("\n"); }
          free(F); }
        free(KK); free(FF); free(used);
      }
      i=j;
    }
  }
  fprintf(stderr,"p=%d : ensembles normalisés = %ld ; groupes non triviaux = %ld\n",p,nsets,ngroups);
  return 0;
}
