// E2 bis : test aléatoire de |D(U)| ≥ |U| − m(U) + 2 sur F_p (p premier), graine 20261217.
// On cible les ensembles « étalés » (m petit), seul régime où l'inégalité n'est pas déjà donnée par Szőnyi.
// usage : ./kneser_rand p nmin nmax essais
#include <bits/stdc++.h>
using namespace std; int P;
int main(int c,char**v){P=atoi(v[1]);int nmin=atoi(v[2]),nmax=atoi(v[3]);long long E=atoll(v[4]); mt19937_64 rng(20261217);
 vector<pair<int,int>> pts; for(int a=0;a<P;a++)for(int b=0;b<P;b++) pts.push_back({a,b});
 map<int,long long> cntm, violm; map<int,int> minslack; string ex;
 for(long long e=0;e<E;e++){ int n=nmin+rng()%(nmax-nmin+1); shuffle(pts.begin(),pts.end(),rng); vector<pair<int,int>> U(pts.begin(),pts.begin()+n);
  int D=0,mcol=0; for(int d=0;d<=P;d++){ vector<int> cnt(P,0); int mx=0; for(auto&u:U){int key=d==P?u.first:((u.second-d*u.first)%P+P)%P; mx=max(mx,++cnt[key]);} if(mx>=2)D++; mcol=max(mcol,mx);}
  if(D<2) continue; int s=D-(n-mcol+2); cntm[mcol]++; if(!minslack.count(mcol)||s<minslack[mcol]) minslack[mcol]=s; if(s<0){violm[mcol]++; if(ex.empty()){ostringstream o; for(auto&u:U)o<<"("<<u.first<<","<<u.second<<")"; o<<" |D|="<<D<<" m="<<mcol; ex=o.str();}} }
 printf("p=%d |U|=%d..%d essais=%lld\n",P,nmin,nmax,E); for(auto&kv:cntm) printf("  m=%d : %lld ensembles, violations %lld, marge min %d\n",kv.first,kv.second,violm[kv.first],minslack[kv.first]);
 if(!ex.empty()) printf("  exemple de violation : %s\n",ex.c_str());
}
