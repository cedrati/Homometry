// Cas n = 0 (V = ∅), moteur indépendant de audit_n0_C2.py : supports RET de taille 1..kmax, non normalisés,
// tous les X actifs hors de A ; pins, A1, graphe H, τ, U ; test de r ≤ ℓ′+1 (ℓ′ = |T′|) et du lemme |U| ≥ 1 si τ = 2.
// usage : ./n0 p kmax
#include <bits/stdc++.h>
using namespace std;
int P,INV[64]; int md(long long x){x%=P;return x<0?x+P:x;}
int main(int c,char**v){P=atoi(v[1]);int kmax=atoi(v[2]);
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 vector<pair<int,int>> L; for(int w=1;w<P;w++)for(int a=0;a<P;a++)L.push_back({w,a}); int N=L.size();
 auto meet=[&](int i,int j)->int{ if(L[i].first==L[j].first) return -1; return md((long long)(L[j].second-L[i].second)*INV[md(L[i].first-L[j].first)]); };
 printf("p=%d, V vide\n",P);
 for(int k=1;k<=kmax;k++){ long long ret=0,le2=0,viol=0; map<int,long long> tauH; long long t2U0=0;
  vector<int> id(k); iota(id.begin(),id.end(),0);
  while(true){
   int S=1<<k; vector<uint64_t> Tm(S,0);
   for(int s=0;s<S;s++){uint64_t T=0; for(int a=0;a<k;a++) if(s>>a&1) for(int b=a+1;b<k;b++) if(s>>b&1){int t=meet(id[a],id[b]); if(t>=0)T|=1ULL<<t;} Tm[s]=T;}
   for(int X=0;X<N;X++){ bool in=false; for(int i:id) if(i==X) in=true; if(in) continue;
     auto fr=[&](int s){uint64_t H=0; for(int a=0;a<k;a++) if(s>>a&1){int t=meet(id[a],X); if(t>=0)H|=1ULL<<t;} return (H&~Tm[s])==0;};
     int full=S-1; if(!fr(full)) continue; bool r=true; for(int a=0;a<k;a++) if(fr(full^(1<<a))){r=false;break;} if(!r) continue;
     ret++;
     map<int,vector<pair<int,int>>> ev; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){int t=meet(id[a],id[b]); if(t>=0) ev[t].push_back({a,b});}
     vector<char> inA1(k,0); vector<pair<int,int>> E; int nU=0;
     for(auto&e:ev){ vector<int> who; for(int y=0;y<k;y++){bool all=true; for(auto&pr:e.second) if(pr.first!=y&&pr.second!=y){all=false;break;} if(all)who.push_back(y);}
       if(who.empty())nU++; else if(who.size()==1) inA1[who[0]]=1; else E.push_back({who[0],who[1]}); }
     vector<int> par(k); iota(par.begin(),par.end(),0); function<int(int)> f=[&](int x){return par[x]==x?x:par[x]=f(par[x]);};
     for(auto&e:E) par[f(e.first)]=f(e.second);
     map<int,vector<int>> comp; for(int y=0;y<k;y++) comp[f(y)].push_back(y); int tau=0;
     for(auto&cc:comp){ if(cc.second.size()<2) continue; int e=0; for(auto&ed:E) if(f(ed.first)==cc.first) e++; bool a2=true; for(int y:cc.second) if(inA1[y]) a2=false; if(a2&&e==(int)cc.second.size()-1) tau++; }
     tauH[tau]++;
     if(tau<=2){ le2++; if(k>(int)ev.size()+1) viol++; }
     if(tau==2 && nU==0) t2U0++;
   }
   int j=k-1; while(j>=0&&id[j]==N-k+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<k;t++)id[t]=id[t-1]+1;
  }
  printf("  k=%d : RET=%lld, tau<=2=%lld, violations=%lld ; distribution tau :",k,ret,le2,viol); for(auto&kv:tauH)printf(" %d->%lld",kv.first,kv.second);
  printf(" ; cas tau=2 avec U vide : %lld\n",t2U0);
 }
}
