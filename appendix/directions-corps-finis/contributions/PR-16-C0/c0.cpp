// C₀ (n = 0, τ quelconque), moteur indépendant de explore_C0_n0.cpp : supports RET de taille 2..kmax,
// toutes droites actives, tous X hors de A ; teste C₀ : |A| ≤ |T′|+1 et C₀_U : |U| ≥ τ−1. Distribution de τ.
// usage : ./c0 p kmax
#include <bits/stdc++.h>
using namespace std;
int P,INV[64]; int md(long long x){x%=P;return x<0?x+P:x;}
int main(int c,char**v){P=atoi(v[1]);int kmax=atoi(v[2]);
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 vector<pair<int,int>> L; for(int w=1;w<P;w++)for(int a=0;a<P;a++)L.push_back({w,a}); int N=L.size();
 vector<vector<int>> M(N,vector<int>(N,-1));
 for(int i=0;i<N;i++)for(int j=0;j<N;j++) if(L[i].first!=L[j].first) M[i][j]=md((long long)(L[j].second-L[i].second)*INV[md(L[i].first-L[j].first)]);
 long long tot=0,v0=0,vU=0; map<int,long long> TH;
 for(int k=2;k<=kmax;k++){ long long rk=0; vector<int> id(k); iota(id.begin(),id.end(),0);
  while(true){
   // T de A et de chaque A\{a}
   uint64_t Tfull=0; vector<uint64_t> Tm(k,0);
   for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){int t=M[id[a]][id[b]]; if(t<0)continue; uint64_t bit=1ULL<<t; Tfull|=bit; for(int z=0;z<k;z++) if(z!=a&&z!=b) Tm[z]|=bit;}
   for(int X=0;X<N;X++){ bool in=false; for(int i:id) if(i==X){in=true;break;} if(in) continue;
     uint64_t H=0; vector<int> cx(k); for(int a=0;a<k;a++){cx[a]=M[X][id[a]]; if(cx[a]>=0)H|=1ULL<<cx[a];}
     if(H&~Tfull) continue; bool ret=true;
     for(int z=0;z<k&&ret;z++){ uint64_t Hz=0; for(int a=0;a<k;a++) if(a!=z&&cx[a]>=0) Hz|=1ULL<<cx[a]; if(!(Hz&~Tm[z])) ret=false; }
     if(!ret) continue; rk++; tot++;
     map<int,vector<pair<int,int>>> ev; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){int t=M[id[a]][id[b]]; if(t>=0) ev[t].push_back({a,b});}
     vector<char> inA1(k,0); vector<pair<int,int>> E; int nU=0;
     for(auto&e:ev){ int cnt[64]={0}; for(auto&pr:e.second){cnt[pr.first]++;cnt[pr.second]++;} int m=e.second.size(); vector<int> who; for(int y=0;y<k;y++) if(cnt[y]==m) who.push_back(y);
       if(who.empty())nU++; else if(who.size()==1) inA1[who[0]]=1; else E.push_back({who[0],who[1]}); }
     vector<int> par(k); iota(par.begin(),par.end(),0); function<int(int)> f=[&](int x){return par[x]==x?x:par[x]=f(par[x]);};
     for(auto&e:E) par[f(e.first)]=f(e.second);
     map<int,vector<int>> comp; for(int y=0;y<k;y++) comp[f(y)].push_back(y); int tau=0;
     for(auto&cc:comp){ if(cc.second.size()<2) continue; int e=0; for(auto&ed:E) if(f(ed.first)==cc.first) e++; bool a2=true; for(int y:cc.second) if(inA1[y]) a2=false; if(a2&&e==(int)cc.second.size()-1) tau++; }
     TH[tau]++; if(k>(int)ev.size()+1) v0++; if(nU<tau-1) vU++;
   }
   int j=k-1; while(j>=0&&id[j]==N-k+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<k;t++)id[t]=id[t-1]+1;
  }
  printf("  k=%d : RET=%lld\n",k,rk); fflush(stdout);
 }
 printf("p=%d, n=0, 2<=|A|<=%d : RET=%lld ; violations C0=%lld ; violations C0_U=%lld ; tau :",P,kmax,tot,v0,vU); for(auto&kv:TH)printf(" %d->%lld",kv.first,kv.second); printf("\n");
}
