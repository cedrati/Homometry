/* [Calc] k = 5 : paires homométriques non triviales dans Z/p, p premier, 7 <= p <= PMAX.
   Orbites sous translations et réflexion codées par les 5 écarts cycliques (forme minimale parmi 10 rotations/retournements).
   Clé = multiensemble trié des 10 distances min(d, p-d). Table de hachage ouverte. Claude, 18/12/2026. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct { uint8_t key[10]; uint8_t g[5]; uint8_t used; } E;
static int isprime(int n){ if(n<2) return 0; for(int d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
static int lexless(const int *a, const int *b){ for(int i=0;i<5;i++){ if(a[i]<b[i]) return 1; if(a[i]>b[i]) return 0;} return 0; }
int main(int argc, char **argv){
  int PMIN = atoi(argv[1]), PMAX = atoi(argv[2]);
  for(int p=PMIN;p<=PMAX;p++){ if(!isprime(p)) continue;
    size_t cap = 1; double est = 1; for(int i=0;i<4;i++) est *= (double)(p-1-i)/(i+1); est = est/5/2*1.3 + 1024;
    while(cap < 2*est) cap <<= 1;
    E *T = calloc(cap, sizeof(E)); long norb = 0, ncoll = 0; int printed = 0;
    int g[5];
    for(g[0]=1; g[0]<=p; g[0]++) for(g[1]=g[0]; g[1]<=p; g[1]++) for(g[2]=g[0]; g[0]+g[1]+g[2]<=p; g[2]++)
    for(g[3]=g[0]; g[0]+g[1]+g[2]+g[3]<p; g[3]++){
      g[4] = p - g[0]-g[1]-g[2]-g[3]; if(g[4] < g[0]) continue;
      /* minimalité parmi rotations et retournements */
      int ok = 1, h[5];
      for(int r=0;r<5 && ok;r++){ for(int i=0;i<5;i++) h[i]=g[(i+r)%5]; if(r && lexless(h,g)) ok=0;
        for(int i=0;i<5;i++) h[i]=g[(r-i+10)%5]; if(lexless(h,g)) ok=0; }
      if(!ok) continue;
      norb++;
      int x[5]; x[0]=0; for(int i=1;i<5;i++) x[i]=x[i-1]+g[i-1];
      uint8_t key[10]; int m=0;
      for(int i=0;i<5;i++) for(int j=i+1;j<5;j++){ int d=x[j]-x[i]; if(d>p-d) d=p-d; key[m++]=(uint8_t)d; }
      for(int i=1;i<10;i++){ uint8_t v=key[i]; int j=i-1; while(j>=0 && key[j]>v){ key[j+1]=key[j]; j--; } key[j+1]=v; }
      uint64_t hsh = 1469598103934665603ULL; for(int i=0;i<10;i++){ hsh ^= key[i]; hsh *= 1099511628211ULL; }
      size_t pos = hsh & (cap-1);
      while(T[pos].used){ if(!memcmp(T[pos].key,key,10)){ ncoll++;
            if(printed<3){ printed++; printf("  p=%d collision : écarts (%d %d %d %d %d) et (%d %d %d %d %d)\n", p,
              T[pos].g[0],T[pos].g[1],T[pos].g[2],T[pos].g[3],T[pos].g[4], g[0],g[1],g[2],g[3],g[4]); }
            break; }
          pos = (pos+1) & (cap-1); }
      if(!T[pos].used){ T[pos].used=1; memcpy(T[pos].key,key,10); for(int i=0;i<5;i++) T[pos].g[i]=(uint8_t)g[i]; }
    }
    printf("p=%d : orbites = %ld ; collisions de Delta entre orbites distinctes = %ld\n", p, norb, ncoll); fflush(stdout);
    free(T);
  }
}
