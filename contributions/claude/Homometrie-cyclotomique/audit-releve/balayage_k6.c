/* [Calc] k = 6 : toutes les paires homométriques non triviales de Z/p, p premier, à multiplicateur près.
   Normalisation (légitime car homométrie et relèvement sont invariants par x -> m x commun, et Δ est invariant
   par translation/réflexion de chaque ensemble séparément) : A et B contiennent {0,1}.
   On énumère S = {0,1,x,y,z,w}, 2 <= x < y < z < w <= p-1, avec S <= 1-S (réflexion), on hache la clé
   (15 distances min(d,p-d) triées), on trie par passes, et on sort chaque groupe de clés égales contenant
   au moins deux G-orbites distinctes (G = translations et réflexion).
   Sortie : "p forme1 ; forme2 ; ..." (formes G-canoniques). Claude, 18/12/2026.
   usage : ./balayage_k6 p passes */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { uint64_t h; uint64_t s; } En;
static int p;
static void key_of(const int *S, uint8_t *key){
  int m=0; for(int i=0;i<6;i++) for(int j=i+1;j<6;j++){ int d=S[j]-S[i]; if(d<0) d+=p; if(d>p-d) d=p-d; key[m++]=(uint8_t)d; }
  for(int i=1;i<15;i++){ uint8_t v=key[i]; int j=i-1; while(j>=0 && key[j]>v){ key[j+1]=key[j]; j--; } key[j+1]=v; }
}
static uint64_t hash_key(const uint8_t *key){
  uint64_t h=0x9E3779B97F4A7C15ULL; for(int i=0;i<15;i++){ h^=key[i]; h*=0xBF58476D1CE4E5B9ULL; h^=h>>31; } return h;
}
static int cmpi(const void*a,const void*b){ return *(int*)a-*(int*)b; }
static void canon(const int *S, int *best){ /* forme minimale lexicographique sous translations et réflexion */
  int first=1, C[6], T[6];
  for(int s=0;s<2;s++) for(int t=0;t<6;t++){
    for(int i=0;i<6;i++){ int v = s? (p - S[i]) % p : S[i]; T[i]=v; }
    int base=T[t]; for(int i=0;i<6;i++) C[i]=((T[i]-base)%p+p)%p;
    qsort(C,6,sizeof(int),cmpi);
    if(first || memcmp(C,best,sizeof C)<0){ memcpy(best,C,sizeof C); first=0; }
  }
}
static int cmpe(const void*a,const void*b){ const En*x=a,*y=b; return x->h<y->h?-1:x->h>y->h?1:(x->s<y->s?-1:x->s>y->s); }
static void unpack(uint64_t s, int *S){ S[0]=0; S[1]=1; S[2]=s&511; S[3]=(s>>9)&511; S[4]=(s>>18)&511; S[5]=(s>>27)&511; }
int main(int argc,char**argv){
  p=atoi(argv[1]); int P=atoi(argv[2]);
  size_t cap = 1<<20; En *T = malloc(cap*sizeof(En)); long ngroups=0, nsets=0;
  for(int pass=0; pass<P; pass++){
    size_t n=0; int S[6]={0,1,0,0,0,0}; uint8_t key[15];
    for(int x=2;x<p;x++) for(int y=x+1;y<p;y++) for(int z=y+1;z<p;z++) for(int w=z+1;w<p;w++){
      S[2]=x;S[3]=y;S[4]=z;S[5]=w;
      /* réflexion 1-S triée : {1,0,1-w,1-z,1-y,1-x} mod p ; garder S <= 1-S */
      int R[6]={0,1,(1-w+p)%p,(1-z+p)%p,(1-y+p)%p,(1-x+p)%p};
      int cmp = 0; for(int i=2;i<6 && !cmp;i++) cmp = (S[i]<R[i])?-1:(S[i]>R[i])?1:0;
      if(cmp>0) continue;
      key_of(S,key); uint64_t h=hash_key(key);
      if(pass==0) nsets++;
      if((int)(h % (uint64_t)P) != pass) continue;
      if(n==cap){ cap*=2; T=realloc(T,cap*sizeof(En)); if(!T){fprintf(stderr,"mem\n"); return 1;} }
      T[n].h=h; T[n].s=(uint64_t)x | ((uint64_t)y<<9) | ((uint64_t)z<<18) | ((uint64_t)w<<27); n++;
    }
    qsort(T,n,sizeof(En),cmpe);
    for(size_t i=0;i<n;){
      size_t j=i+1; while(j<n && T[j].h==T[i].h) j++;
      if(j-i>=2){
        /* vérifier les clés et collecter les formes canoniques distinctes */
        int (*F)[6] = malloc((j-i)*sizeof *F); int nf=0; uint8_t k0[15], k1[15]; int S0[6], S1[6];
        unpack(T[i].s,S0); key_of(S0,k0);
        for(size_t t=i;t<j;t++){ unpack(T[t].s,S1); key_of(S1,k1);
          if(memcmp(k0,k1,15)){ fprintf(stderr,"collision de hachage p=%d\n",p); continue; }
          int c[6]; canon(S1,c); int seen=0; for(int u=0;u<nf;u++) if(!memcmp(F[u],c,sizeof c)) seen=1;
          if(!seen){ memcpy(F[nf],c,sizeof c); nf++; } }
        if(nf>=2){ ngroups++; printf("%d",p); for(int u=0;u<nf;u++){ printf(u?" ;":""); for(int v=0;v<6;v++) printf(" %d",F[u][v]); } printf("\n"); }
        free(F);
      }
      i=j;
    }
  }
  fprintf(stderr,"p=%d : ensembles normalisés = %ld ; groupes non triviaux = %ld\n",p,nsets,ngroups);
  return 0;
}
