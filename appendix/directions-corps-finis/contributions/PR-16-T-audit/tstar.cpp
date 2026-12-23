// Tests indépendants (code neuf) de T et de T* sur GF(q), q premier OU puissance de premier (q ∈ {4,8,9} via tables).
//   T  : |U| ≥ 3, U a une direction ordinaire  ⇒ |D(U)| ≥ |U|.
//   T* : U non aligné, y direction déterminée, N_y = nombre de droites de direction y rencontrant U ⇒ |D(U)| ≥ N_y + 1.
// Directions projectives : pente m ∈ GF(q) ou verticale. Énumération exhaustive (petits q) ou aléatoire (graine fixe).
// usage : ./tstar q mode(exh|rand) nmin nmax [essais]
#include <bits/stdc++.h>
using namespace std;
int Q, ADD[16][16], MUL[16][16], NEG[16], INV[16];
void build(int q){ Q=q; int p=0,k=0; for(int pr:{2,3,5,7,11,13}){ int t=q,e=0; while(t%pr==0){t/=pr;e++;} if(t==1&&e>0){p=pr;k=e;} }
  if(k==1){ for(int a=0;a<q;a++)for(int b=0;b<q;b++){ADD[a][b]=(a+b)%q;MUL[a][b]=(a*b)%q;} }
  else { // GF(p^k) = GF(p)[x]/(f), f irréductible fixé
    vector<int> f; if(q==4) f={1,1,1}; else if(q==8) f={1,1,0,1}; else if(q==9) f={1,0,1}; else {fprintf(stderr,"q non pris en charge\n");exit(2);}
    auto dec=[&](int a){vector<int> v(k);for(int i=0;i<k;i++){v[i]=a%p;a/=p;}return v;};
    auto enc=[&](vector<int>v){int a=0;for(int i=k-1;i>=0;i--)a=a*p+v[i];return a;};
    for(int a=0;a<q;a++)for(int b=0;b<q;b++){ auto x=dec(a),y=dec(b); vector<int> s(k); for(int i=0;i<k;i++)s[i]=(x[i]+y[i])%p; ADD[a][b]=enc(s);
      vector<int> pr(2*k-1,0); for(int i=0;i<k;i++)for(int j=0;j<k;j++)pr[i+j]=(pr[i+j]+x[i]*y[j])%p;
      for(int d=2*k-2;d>=k;d--){int c=pr[d]; if(!c)continue; for(int i=0;i<=k;i++) pr[d-k+i]=((pr[d-k+i]-c*f[i])%p+p)%p;} pr.resize(k); MUL[a][b]=enc(pr);} }
  for(int a=0;a<q;a++){ for(int b=0;b<q;b++){ if(ADD[a][b]==0)NEG[a]=b; if(MUL[a][b]==1)INV[a]=b; } }
}
int dir(pair<int,int>P1,pair<int,int>P2){ if(P1.first==P2.first) return Q; return MUL[ADD[P2.second][NEG[P1.second]]][INV[ADD[P2.first][NEG[P1.first]]]]; }
long long nT=0,vT=0,nS=0,vS=0; map<int,long long> slackT;
void check(const vector<pair<int,int>>& U){
  int n=U.size(); vector<int> cnt(Q+1,0); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) cnt[dir(U[i],U[j])]++;
  int D=0; bool ord=false; for(int d=0;d<=Q;d++){ if(cnt[d])D++; if(cnt[d]==1) ord=true; }
  if(D<=1) return; // aligné
  if(ord){ nT++; if(D<n) vT++; slackT[D-n]++; }
  for(int d=0;d<=Q;d++) if(cnt[d]){ // T* pour chaque direction déterminée
    set<int> cls; for(auto&u:U){ int key = (d==Q)? u.first : ADD[u.second][NEG[MUL[d][u.first]]]; cls.insert(key);} // projection b − m a, ou a si verticale
    nS++; if(D < (int)cls.size()+1) vS++; }
}
int main(int c,char**v){ if(c<5){fprintf(stderr,"usage\n");return 2;} build(atoi(v[1])); string mode=v[2]; int nmin=atoi(v[3]),nmax=atoi(v[4]); long long trials=c>5?atoll(v[5]):0;
  vector<pair<int,int>> pts; for(int a=0;a<Q;a++)for(int b=0;b<Q;b++) pts.push_back({a,b});
  if(mode=="exh"){ for(int n=nmin;n<=nmax;n++){ vector<int> id(n-1); iota(id.begin(),id.end(),1); // premier point (0,0) par translation
      while(true){ vector<pair<int,int>> U={{0,0}}; for(int i:id)U.push_back(pts[i]); check(U);
        int j=n-2; while(j>=0&&id[j]==(int)pts.size()-(n-1)+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<n-1;t++)id[t]=id[t-1]+1; } } }
  else { mt19937_64 rng(20261217); for(long long t=0;t<trials;t++){ int n=nmin+rng()%(nmax-nmin+1); vector<int> perm(pts.size()); iota(perm.begin(),perm.end(),0); shuffle(perm.begin(),perm.end(),rng); vector<pair<int,int>> U; for(int i=0;i<n;i++)U.push_back(pts[perm[i]]); check(U);} }
  printf("q=%d %s n=%d..%d : T [ensembles=%lld violations=%lld ; |D|-n :",Q,mode.c_str(),nmin,nmax,nT,vT); for(auto&kv:slackT)printf(" %d->%lld",kv.first,kv.second);
  printf("] ; T* [couples (U,y)=%lld violations=%lld]\n",nS,vS); return (vT||vS)?1:0; }
