// Quasi-symétries d'un ensemble W de m = n+1 instants : σ(x) = λx + β, λ ≠ 0,1, avec |σ(W) ∩ W| ≥ m−1,
// de centre f = β/(1−λ) ∉ W.  Nombre maximal de centres distincts, sur tous les W (normalisés 0,1 ∈ W).
// usage : ./centres p m
#include <bits/stdc++.h>
using namespace std;
int P,INV[64]; int md(long long x){x%=P;return x<0?x+P:x;}
int main(int c,char**v){P=atoi(v[1]);int m=atoi(v[2]);
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 map<int,long long> H; vector<int> idx(m-2); iota(idx.begin(),idx.end(),2); long long shown=0;
 while(true){ vector<int> W={0,1}; for(int x:idx)W.push_back(x); vector<char> in(P,0); for(int x:W)in[x]=1;
  set<int> C; map<int,set<int>> lam;
  for(int l=2;l<P;l++)for(int b=0;b<P;b++){ int cnt=0; for(int x:W) cnt+=in[md((long long)l*x+b)]; if(cnt>=m-1){ int f=md((long long)b*INV[md(1-l)]); if(!in[f]){C.insert(f);lam[f].insert(l);} } }
  H[C.size()]++;
  if(C.size()>=3 && shown<4){ shown++; printf("  W="); for(int x:W)printf("%d ",x); printf(" centres:"); for(int f:C){printf(" %d(λ:",f); for(int l:lam[f])printf("%d,",l); printf(")");} printf("\n"); }
  int j=m-3; while(j>=0&&idx[j]==P-(m-2)+j)j--; if(j<0)break; idx[j]++; for(int t=j+1;t<m-2;t++)idx[t]=idx[t-1]+1; }
 printf("p=%d |W|=%d : nb de centres -> nb de W :",P,m); for(auto&kv:H)printf(" %d->%lld",kv.first,kv.second); printf("\n");
}
