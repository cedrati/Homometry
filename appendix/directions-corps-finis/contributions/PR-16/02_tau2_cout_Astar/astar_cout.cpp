// A* : coût (evaluate() inchangé, inclus tel quel) versus actifs libres, et géométrie des classes à |T| minimal.
// Vérifie aussi : X libre => retirer X (remplacer ses coordonnées par une copie d'une autre coordonnée) laisse coût ET spectre inchangés.
// usage : ./astar_cout p s
#include <bits/stdc++.h>
using namespace std;
#include "evaluate_ref.inc"
int P; int INV[64];
static inline int md(long long x){ x%=P; return x<0?x+P:x; }
struct L{int w,a;};
static uint64_t Tmask(const vector<L>& ls){ uint64_t T=0;
  for(size_t i=0;i<ls.size();i++) for(size_t j=i+1;j<ls.size();j++) if(ls[i].w!=ls[j].w)
    T|=1ULL<<md((long long)(ls[j].a-ls[i].a)*INV[md(ls[i].w-ls[j].w)]); return T; }
int main(int argc,char**argv){
  P=atoi(argv[1]); int s=atoi(argv[2]);
  for(int x=1;x<P;x++) for(int y=1;y<P;y++) if(x*y%P==1) INV[x]=y;
  const long long AS[7]={0,1,15,36,66,70,91}; array<long long,7> A; for(int i=0;i<7;i++) A[i]=AS[i];
  long long ncl=0, nlib=0, chk=0, chkbad=0; double cl=0,cs=0;
  long long cmax=-1; long long nmax=0, nmaxlib=0; int Tmin=99; vector<string> minlist; long long cmaxlib=-1;
  map<int,pair<long long,long long>> parT; // |T| -> (classes, avec libre)
  for(int mask=1;mask<128;mask++){ if(__builtin_popcount(mask)!=s) continue;
    vector<int> idx; for(int i=0;i<7;i++) if(mask>>i&1) idx.push_back(i);
    vector<int> cnt(s,1); bool done=false;
    while(!done){
      array<long long,7> w{}; for(int j=0;j<s;j++) w[idx[j]]=cnt[j];
      vector<L> lines; for(int i=0;i<7;i++) lines.push_back({(int)w[i],(int)(AS[i]%P)});
      // points distincts
      vector<L> pts; for(auto&l:lines){ bool in=false; for(auto&q:pts) if(q.w==l.w&&q.a==l.a) in=true; if(!in) pts.push_back(l);}
      uint64_t T=Tmask(pts); int Tc=__builtin_popcountll(T);
      Result R=evaluate(A,w,P,4*P);
      int nfree=0;
      for(size_t x=0;x<pts.size();x++){ if(pts[x].w==0) continue;
        vector<L> rest; for(size_t y=0;y<pts.size();y++) if(y!=x) rest.push_back(pts[y]);
        if(Tmask(rest)!=T) continue; nfree++;
        // retrait de X dans l'observation : ses coordonnées deviennent une copie d'une coordonnée hors X
        int other=-1; for(int i=0;i<7;i++) if(!(w[i]==pts[x].w && AS[i]%P==pts[x].a)){other=i;break;}
        array<long long,7> A2=A, w2=w; for(int i=0;i<7;i++) if(w[i]==pts[x].w && AS[i]%P==pts[x].a){A2[i]=AS[other]; w2[i]=w[other];}
        Result R2=evaluate(A2,w2,P,4*P); chk++; if(R2.cost!=R.cost || R2.spectrum!=R.spectrum) chkbad++;
      }
      ncl++; if(nfree){nlib++; cl+=R.cost;} else cs+=R.cost;
      parT[Tc].first++; if(nfree) parT[Tc].second++;
      if(R.cost>cmax){cmax=R.cost;nmax=0;nmaxlib=0;} if(R.cost==cmax){nmax++; if(nfree) nmaxlib++;}
      if(nfree) cmaxlib=max(cmaxlib,R.cost);
      if(Tc<Tmin){Tmin=Tc; minlist.clear();}
      if(Tc==Tmin){ ostringstream o; o<<"w=("; for(int i=0;i<7;i++) o<<w[i]<<(i<6?" ":""); o<<") T={";
        for(int t=0;t<P;t++) if(T>>t&1) o<<t<<" "; o<<"} cout="<<R.cost<<" libres="<<nfree;
        // concurrence : un instant où tous les actifs sont au même point
        int conc=-1; for(int t=0;t<P&&conc<0;t++){ set<int> v; for(auto&q:pts) if(q.w) v.insert(md(q.a+(long long)q.w*t)); if(v.size()==1) conc=t; }
        if(conc>=0){ int v=-1; for(auto&q:pts) if(q.w){v=md(q.a+(long long)q.w*conc);break;} bool onV=false; for(auto&q:pts) if(!q.w&&q.a==v) onV=true;
          o<<" concourants t="<<conc<<" x="<<v<<(onV?" (sur V)":" (hors V)"); } else o<<" non concourants";
        minlist.push_back(o.str()); }
      int j=1; while(j<s && cnt[j]==P-1){cnt[j]=1;j++;} if(j>=s) done=true; else cnt[j]++;
    }
  }
  printf("p=%d s=%d classes=%lld avec_libre=%lld cout_moyen_avec=%.1f sans=%.1f\n",P,s,ncl,nlib,nlib?cl/nlib:0.0,cs/(ncl-nlib));
  printf("  verif retrait X libre : %lld cas, %lld ecarts (cout ou spectre)\n",chk,chkbad);
  printf("  cout max=%lld (%lld classes, dont %lld avec libre) ; cout max parmi classes avec libre=%lld\n",cmax,nmax,nmaxlib,cmaxlib);
  printf("  |T| min=%d (%zu classes)\n",Tmin,minlist.size()); for(size_t i=0;i<minlist.size();i++) printf("    %s\n",minlist[i].c_str());
}
