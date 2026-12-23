// C⁺ restreinte : « τ ≥ 2 et |T′| ≤ p−2 ⇒ |A| ≤ ℓ′(A) ».  Moteur neuf (ni rang.cpp ni epinglage.py).
// Trois notions de minimalité d'un support A (X libre sur A) :
//   RET : X non libre sur A∖{Y} pour tout Y (minimalité par retrait — celle des preuves L1–L6, C, C₂) ;
//   INC : aucune partie propre de A n'est libre (minimalité pour l'inclusion au sens strict) ;
//   MIN : aucune partie de cardinal < |A| n'est libre (support de cardinal minimum : |A| = r(X,A)).
// MIN ⇒ INC ⇒ RET.  Domaine : V normalisé par une affinité des valeurs (0 ∈ V, et 1 ∈ V si n ≥ 2),
// A ∋ (1,0) par une affinité du temps (sans perte de généralité), |A| = k, X actif hors de A.
// usage : ./cplus p n k
#include <bits/stdc++.h>
using namespace std;
int P,INV[64]; int md(long long x){x%=P;return x<0?x+P:x;}
struct L{int w,a;};
int meet(const L&x,const L&y){ if(x.w==y.w) return -1; return md((long long)(y.a-x.a)*INV[md(x.w-y.w)]); }
int main(int c,char**v){P=atoi(v[1]);int n=atoi(v[2]),k=atoi(v[3]);
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 vector<vector<int>> Vs; if(n==1)Vs={{0}}; else { vector<int> idx(n-2); iota(idx.begin(),idx.end(),2);
   while(true){ vector<int> V={0,1}; for(int x:idx)V.push_back(x); Vs.push_back(V);
     if(n==2)break; int j=n-3; while(j>=0&&idx[j]==P-(n-2)+j)j--; if(j<0)break; idx[j]++; for(int t=j+1;t<n-2;t++)idx[t]=idx[t-1]+1; } }
 vector<L> ACT; for(int w=1;w<P;w++)for(int a=0;a<P;a++) ACT.push_back({w,a});
 vector<L> oth; for(auto&q:ACT) if(!(q.w==1&&q.a==0)) oth.push_back(q);
 map<string,long long> st; vector<string> ex;
 for(auto&V:Vs){
  int m=k-1,N=oth.size(); vector<int> id(m); iota(id.begin(),id.end(),0);
  while(true){
   vector<L> A={{1,0}}; for(int i:id)A.push_back(oth[i]);
   // T et témoins des parties de A
   int S=1<<k; vector<uint64_t> Tm(S,0);
   for(int s=0;s<S;s++){ uint64_t T=0;
     for(int i=0;i<k;i++) if(s>>i&1){ for(int vv:V){int t=meet({0,vv},A[i]); T|=1ULL<<t;}
       for(int j=i+1;j<k;j++) if(s>>j&1){int t=meet(A[i],A[j]); if(t>=0)T|=1ULL<<t;} }
     Tm[s]=T; }
   for(auto&X:ACT){ bool inA=false; for(auto&q:A) if(q.w==X.w&&q.a==X.a) inA=true; if(inA) continue;
     uint64_t DX=0; for(int vv:V) DX|=1ULL<<meet({0,vv},X);
     auto freeOn=[&](int s){ uint64_t H=DX; for(int i=0;i<k;i++) if(s>>i&1){int t=meet(A[i],X); if(t>=0)H|=1ULL<<t;} return (H&~Tm[s])==0; };
     int full=S-1; if(!freeOn(full)) continue;
     bool ret=true; for(int i=0;i<k;i++) if(freeOn(full^(1<<i))) {ret=false;break;}
     if(!ret) continue;
     int minfree=k; bool inc=true;
     for(int s=0;s<full;s++) if(freeOn(s)){ inc=false; minfree=min(minfree,__builtin_popcount(s)); }
     bool mn=(minfree==k);
     // pins sur A
     map<int,vector<pair<int,int>>> ev; // instants -> paires (indices ; -1-v pour passives)
     for(int i=0;i<k;i++){ for(int vv:V) ev[meet({0,vv},A[i])].push_back({i,-1});
       for(int j=i+1;j<k;j++){int t=meet(A[i],A[j]); if(t>=0) ev[t].push_back({i,j});} }
     int nU=0; vector<char> inA1(k,0); vector<pair<int,int>> E;
     for(auto&e:ev){ vector<int> who; for(int y=0;y<k;y++){ bool all=true; for(auto&pr:e.second) if(pr.first!=y&&pr.second!=y){all=false;break;} if(all) who.push_back(y);}
       if(who.empty()) nU++; else if(who.size()==1) inA1[who[0]]=1; else E.push_back({who[0],who[1]}); }
     vector<int> par(k); iota(par.begin(),par.end(),0); function<int(int)> f=[&](int x){return par[x]==x?x:par[x]=f(par[x]);};
     for(auto&e:E) par[f(e.first)]=f(e.second);
     int tau=0; map<int,vector<int>> comp; for(int y=0;y<k;y++) comp[f(y)].push_back(y);
     for(auto&cc:comp){ if(cc.second.size()<2) continue; int e=0; for(auto&ed:E) if(f(ed.first)==cc.first) e++; bool a2=true; for(int y:cc.second) if(inA1[y]) a2=false; if(a2&&e==(int)cc.second.size()-1) tau++; }
     int Tc=ev.size(), ell=Tc-n;
     string cls = mn? "MIN" : (inc? "INC" : "RET");
     st["supports "+cls]++;
     if(tau>=2){ st["tau>=2 "+cls]++;
       if(k==ell+1){ st[string(Tc<=P-2?"VIOLATION C+ (|T'|<=p-2) ":"egalite avec T'=F_p ou |T'|=p-1 ")+cls]++;
         if(Tc<=P-2 && ex.size()<6){ ostringstream o; o<<cls<<" V="; for(int x:V)o<<x<<" "; o<<"A="; for(auto&q:A)o<<"("<<q.w<<","<<q.a<<")"; o<<" X=("<<X.w<<","<<X.a<<") |T'|="<<Tc<<" r(X,A)="<<minfree; ex.push_back(o.str()); } } }
     if(k>ell+1) st["VIOLATION C2/conj generale "+cls]++;
   }
   if(m==0)break; int j=m-1; while(j>=0&&id[j]==N-m+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<m;t++)id[t]=id[t-1]+1;
  }
 }
 printf("p=%d n=%d |A|=%d :\n",P,n,k); for(auto&kv:st) printf("   %s : %lld\n",kv.first.c_str(),kv.second);
 for(auto&s:ex) printf("   exemple : %s\n",s.c_str());
}
