// Lemme R (cas résiduel de τ=3) : pour V (n points) et W (n+1 instants), L_W = {droites Y : D_Y ⊆ W}.
// Arête = paire non parallèle croisée hors de W. Cherche un couplage induit de 3 arêtes à instants distincts.
// Normalisation : une classe de L_W non vide a D = W\{w0} ; un changement affine du temps l'envoie sur V lui-même,
// donc W = V ∪ {w} sans perte de généralité (si L_W ≠ ∅).  V normalisé : 0,1 ∈ V.
// usage : ./lemmeR p n
#include <bits/stdc++.h>
using namespace std;
int P,INV[64];
int md(long long x){x%=P;return x<0?x+P:x;}
int main(int c,char**v){P=atoi(v[1]);int n=atoi(v[2]);
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 long long nW=0,found=0,maxL=0; map<int,long long> m2; // couplage induit max (≤3 testé)
 vector<int> idx(n-2); iota(idx.begin(),idx.end(),2);
 while(true){
  vector<int> V={0,1}; for(int x:idx)V.push_back(x); vector<char> inV(P,0); for(int x:V)inV[x]=1;
  for(int w=0;w<P;w++){ if(inV[w])continue; nW++;
   vector<char> inW=inV; inW[w]=1;
   vector<pair<int,int>> L;
   for(int s=1;s<P;s++)for(int a=0;a<P;a++){bool ok=true;for(int x:V){int t=md((long long)(x-a)*INV[s]);if(!inW[t]){ok=false;break;}} if(ok)L.push_back({s,a});}
   int k=L.size(); maxL=max(maxL,(long long)k);
   vector<vector<int>> bt(k,vector<int>(k,-1));
   vector<array<int,3>> E;
   for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if(L[i].first!=L[j].first){int t=md((long long)(L[j].second-L[i].second)*INV[md(L[i].first-L[j].first)]); if(!inW[t]){bt[i][j]=bt[j][i]=t;E.push_back({i,j,t});}}
   int best=E.empty()?0:1;
   auto indep=[&](array<int,3>&a,array<int,3>&b){ if(a[0]==b[0]||a[0]==b[1]||a[1]==b[0]||a[1]==b[1]||a[2]==b[2])return false;
     int x[2]={a[0],a[1]},y[2]={b[0],b[1]}; for(int u:x)for(int z:y) if(bt[u][z]>=0) return false; return true;};
   for(size_t a=0;a<E.size()&&best<3;a++)for(size_t b=a+1;b<E.size()&&best<3;b++) if(indep(E[a],E[b])){ best=max(best,2);
     for(size_t d=b+1;d<E.size();d++) if(indep(E[a],E[d])&&indep(E[b],E[d])){best=3; found++;
       if(found<=3){printf("TEMOIN p=%d V=",P);for(int x:V)printf("%d ",x);printf("w=%d\n",w);} break;} }
   m2[best]++;
  }
  int j=n-3; while(j>=0&&idx[j]==P-(n-2)+j)j--; if(j<0)break; idx[j]++; for(int t=j+1;t<n-2;t++)idx[t]=idx[t-1]+1;
 }
 printf("p=%d n=%d : %lld couples (V,W) ; |L_W| max=%lld ; couplage induit max :",P,n,nW,maxL); for(auto&kv:m2)printf(" %d->%lld",kv.first,kv.second); printf(" ; obstructions=%lld\n",found);
}
