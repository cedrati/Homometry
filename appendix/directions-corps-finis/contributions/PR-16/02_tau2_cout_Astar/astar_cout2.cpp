// Correction : le coût n'est PAS invariant dans une classe projective (T(λw) = λ⁻¹T(w) : T est dilaté, ses arcs changent).
// Pour chaque classe [w] : statut libre (invariant de classe), coût des p−1 directions λw par la formule fermée
// (profil d'arcs, démontré : gaps g_i, N_k = Σ max(g_i − k, 0), coût = Σ_k C(N_k, 2)),
// contrôlée contre evaluate() (inchangé) sur le représentant de chaque classe.
// usage : ./astar_cout2 p s
#include <bits/stdc++.h>
using namespace std;
#include "evaluate_ref.inc"
int P; int INV[64];
static inline int md(long long x){ x%=P; return x<0?x+P:x; }
struct L{int w,a;};
static uint64_t Tmask(const vector<L>& ls){ uint64_t T=0;
  for(size_t i=0;i<ls.size();i++) for(size_t j=i+1;j<ls.size();j++) if(ls[i].w!=ls[j].w)
    T|=1ULL<<md((long long)(ls[j].a-ls[i].a)*INV[md(ls[i].w-ls[j].w)]); return T; }
static long long costT(uint64_t T){ // T non vide
  vector<int> g; int first=-1; for(int t=0;t<P;t++) if(T>>t&1){first=t;break;}
  int run=0; for(int k=1;k<=P;k++){ int t=(first+k)%P; if(T>>t&1){ g.push_back(run); run=0; } else run++; }
  long long c=0; for(int k=0;;k++){ long long N=0; for(int x:g) N+=max(x-k,0); if(N<=1) break; c+=N*(N-1)/2; } return c; }
static uint64_t dil(uint64_t T,int mu){ uint64_t R=0; for(int t=0;t<P;t++) if(T>>t&1) R|=1ULL<<md((long long)mu*t); return R; }
int main(int argc,char**argv){
  P=atoi(argv[1]); int s=atoi(argv[2]);
  for(int x=1;x<P;x++) for(int y=1;y<P;y++) if(x*y%P==1) INV[x]=y;
  const long long AS[7]={0,1,15,36,66,70,91}; array<long long,7> A; for(int i=0;i<7;i++) A[i]=AS[i];
  long long bad=0, ncl=0, nlib=0; double sumL=0,sumS=0; long long dirL=0,dirS=0;
  long long cmax=-1,nmax=0,nmaxL=0; double bestL=0,bestS=0; // moyenne du meilleur coût de classe
  map<long long,pair<long long,long long>> top; // coût -> (directions, dont libres) pour les 3 meilleurs
  for(int mask=1;mask<128;mask++){ if(__builtin_popcount(mask)!=s) continue;
    vector<int> idx; for(int i=0;i<7;i++) if(mask>>i&1) idx.push_back(i);
    vector<int> cnt(s,1); bool done=false;
    while(!done){
      array<long long,7> w{}; for(int j=0;j<s;j++) w[idx[j]]=cnt[j];
      vector<L> pts; for(int i=0;i<7;i++){ L l{(int)w[i],(int)(AS[i]%P)}; bool in=false; for(auto&q:pts) if(q.w==l.w&&q.a==l.a) in=true; if(!in) pts.push_back(l);}
      uint64_t T=Tmask(pts);
      if(evaluate(A,w,P,4*P).cost!=costT(T)) bad++;
      int nfree=0;
      for(size_t x=0;x<pts.size();x++){ if(!pts[x].w) continue; vector<L> r; for(size_t y=0;y<pts.size();y++) if(y!=x) r.push_back(pts[y]); if(Tmask(r)==T) nfree++; }
      ncl++; if(nfree) nlib++;
      long long best=0;
      for(int mu=1;mu<P;mu++){ long long c=costT(dil(T,mu)); best=max(best,c);
        if(nfree){sumL+=c;dirL++;} else {sumS+=c;dirS++;}
        if(c>cmax){cmax=c;nmax=0;nmaxL=0;} if(c==cmax){nmax++; if(nfree) nmaxL++;}
        auto&e=top[c]; e.first++; if(nfree) e.second++; if(top.size()>3) top.erase(top.begin()); }
      if(nfree) bestL+=best; else bestS+=best;
      int j=1; while(j<s && cnt[j]==P-1){cnt[j]=1;j++;} if(j>=s) done=true; else cnt[j]++;
    }
  }
  printf("p=%d s=%d classes=%lld (avec libre %lld) | controle formule/evaluate : %lld ecarts sur %lld representants\n",P,s,ncl,nlib,bad,ncl);
  printf("  directions : cout moyen avec libre %.1f / sans %.1f ; meilleur cout de classe moyen avec %.1f / sans %.1f\n",sumL/max(dirL,1LL),sumS/dirS,bestL/max(nlib,1LL),bestS/(ncl-nlib));
  printf("  cout max %lld : %lld directions dont %lld avec libre ; top3 :",cmax,nmax,nmaxL);
  for(auto it=top.rbegin();it!=top.rend();++it) printf(" %lld(%lld dir, %lld libres)",it->first,it->second.first,it->second.second); printf("\n");
}
