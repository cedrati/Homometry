// Test de la chaîne (P),(P′) ⇒ [réduction] ⇒ Problème D ⇒ C₀_U ⇒ C₀ sur TOUS les supports RET, n = 0.
// Pour chaque support RET : τ, U, arêtes choisies (première arête de chaque composante-arbre, ordre des indices),
// S = extrémités ; vérifie
//   (P)   ∀ arête e={Y,Z}, ∀ t ≠ q_e, Y(t) ≠ Z(t)            (au plus une droite de e par classe de valeur)
//   (P′)  à t = q_e, la classe de valeur de Y contient exactement {Y,Z} (aucun autre actif de A)
//   (R1)  toute direction non verticale de S hors {q_i} appartient à U      (cœur de la réduction)
//   (D)   #directions non verticales de S hors {q_i} ≥ τ − 1                  (Problème D)
//   (C0U) |U| ≥ τ − 1   et   (C0) |A| ≤ |T′| + 1.
// Option : export cas par cas (CSV) pour comparaison inter-moteurs.
// usage : ./chaine_C0 p kmax [fichier.csv]
#include <bits/stdc++.h>
using namespace std;
int P,INV[128]; int md(long long x){x%=P;return x<0?x+P:x;}
int main(int c,char**v){
 if(c<3||c>4){fprintf(stderr,"usage: %s p kmax [csv]\n",v[0]);return 2;}
 P=atoi(v[1]); int kmax=atoi(v[2]);
 bool prime=P>=2; for(int x=2;x*x<=P;x++) if(P%x==0) prime=false;
 if(!prime||P>61){fprintf(stderr,"p doit etre premier, 2 <= p <= 61\n");return 2;}
 if(kmax<1||kmax>P*(P-1)||kmax>12){fprintf(stderr,"kmax hors domaine (1..min(12,p(p-1)))\n");return 2;}
 FILE* csv = (c==4)? fopen(v[3],"w") : nullptr; if(csv) fprintf(csv,"p,k,support,X,tau,U,T,nDprime\n");
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 vector<pair<int,int>> L; for(int w=1;w<P;w++)for(int a=0;a<P;a++)L.push_back({w,a}); int N=L.size();
 auto M=[&](int i,int j)->int{ if(L[i].first==L[j].first) return -1; return md((long long)(L[j].second-L[i].second)*INV[md(L[i].first-L[j].first)]); };
 long long tot=0; map<string,long long> bad; map<int,long long> TH; map<pair<int,int>,long long> slack; // (τ, #D' − (τ−1))
 for(int k=1;k<=kmax;k++){ vector<int> id(k); iota(id.begin(),id.end(),0);
  while(true){
   uint64_t Tfull=0; vector<uint64_t> Tm(k,0);
   for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){int t=M(id[a],id[b]); if(t<0)continue; uint64_t bit=1ULL<<t; Tfull|=bit; for(int z=0;z<k;z++) if(z!=a&&z!=b) Tm[z]|=bit;}
   for(int X=0;X<N;X++){ bool in=false; for(int i:id) if(i==X){in=true;break;} if(in) continue;
     uint64_t H=0; vector<int> cx(k); for(int a=0;a<k;a++){cx[a]=M(X,id[a]); if(cx[a]>=0)H|=1ULL<<cx[a];}
     if(H&~Tfull) continue; bool ret=true;
     for(int z=0;z<k&&ret;z++){ uint64_t Hz=0; for(int a=0;a<k;a++) if(a!=z&&cx[a]>=0) Hz|=1ULL<<cx[a]; if(!(Hz&~Tm[z])) ret=false; }
     if(!ret) continue; tot++;
     // témoins et pins
     map<int,vector<pair<int,int>>> ev; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++){int t=M(id[a],id[b]); if(t>=0) ev[t].push_back({a,b});}
     vector<char> inA1(k,0); vector<array<int,3>> E; uint64_t Um=0;
     for(auto&e:ev){ vector<int> cnt(k,0); for(auto&pr:e.second){cnt[pr.first]++;cnt[pr.second]++;} int m=e.second.size(); vector<int> who; for(int y=0;y<k;y++) if(cnt[y]==m) who.push_back(y);
       if(who.empty()) Um|=1ULL<<e.first; else if(who.size()==1) inA1[who[0]]=1; else E.push_back({who[0],who[1],e.first}); }
     vector<int> par(k); iota(par.begin(),par.end(),0); function<int(int)> f=[&](int x){return par[x]==x?x:par[x]=f(par[x]);};
     for(auto&e:E) par[f(e[0])]=f(e[1]);
     map<int,vector<int>> comp; for(int y=0;y<k;y++) comp[f(y)].push_back(y);
     int tau=0; vector<array<int,3>> chosen;
     for(auto&cc:comp){ if(cc.second.size()<2) continue; int e=0; array<int,3> first{-1,-1,-1};
       for(auto&ed:E) if(f(ed[0])==cc.first){ e++; if(first[0]<0) first=ed; }
       bool a2=true; for(int y:cc.second) if(inA1[y]) a2=false;
       if(a2&&e==(int)cc.second.size()-1){ tau++; chosen.push_back(first); } }
     TH[tau]++;
     // (P) et (P′) pour TOUTES les arêtes
     for(auto&e:E){ int Y=id[e[0]],Z=id[e[1]],q=e[2];
       for(int t=0;t<P;t++){ int yv=md(L[Y].second+(long long)L[Y].first*t), zv=md(L[Z].second+(long long)L[Z].first*t); if(t!=q && yv==zv) bad["(P)"]++; }
       int yq=md(L[Y].second+(long long)L[Y].first*q); for(int a=0;a<k;a++){ if(a==e[0]||a==e[1]) continue; if(md(L[id[a]].second+(long long)L[id[a]].first*q)==yq) bad["(P')"]++; } }
     // S, directions
     vector<int> Sidx; set<int> qs; for(auto&e:chosen){ Sidx.push_back(e[0]); Sidx.push_back(e[1]); qs.insert(e[2]); }
     set<int> Dp; for(size_t a=0;a<Sidx.size();a++)for(size_t b=a+1;b<Sidx.size();b++){ int t=M(id[Sidx[a]],id[Sidx[b]]); if(t>=0 && !qs.count(t)) Dp.insert(t); }
     for(int t:Dp) if(!(Um>>t&1)) bad["(R1) direction hors U"]++;
     if((int)Dp.size()<tau-1) bad["(D) Probleme D"]++;
     int nU=__builtin_popcountll(Um), nT=__builtin_popcountll(Tfull);
     if(nU<tau-1) bad["C0_U"]++; if(k>nT+1) bad["C0"]++;
     slack[{tau,(int)Dp.size()-(tau-1)}]++;
     if(csv){ fprintf(csv,"%d,%d,",P,k); for(int a=0;a<k;a++) fprintf(csv,"%s(%d;%d)",a?" ":"",L[id[a]].first,L[id[a]].second); fprintf(csv,",(%d;%d),%d,%d,%d,%d\n",L[X].first,L[X].second,tau,nU,nT,(int)Dp.size()); }
   }
   int j=k-1; while(j>=0&&id[j]==N-k+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<k;t++)id[t]=id[t-1]+1;
  }
 }
 printf("p=%d, n=0, 1<=|A|<=%d : supports RET=%lld ; tau :",P,kmax,tot); for(auto&kv:TH)printf(" %d->%lld",kv.first,kv.second);
 printf("\n  violations :"); if(bad.empty()) printf(" aucune ((P), (P'), (R1), (D), C0_U, C0)"); for(auto&kv:bad) printf(" %s=%lld",kv.first.c_str(),kv.second);
 printf("\n  marge #D'(S) - (tau-1) par tau :"); for(auto&kv:slack) printf(" [tau=%d, marge=%d]->%lld",kv.first.first,kv.first.second,kv.second); printf("\n");
 if(csv) fclose(csv); return bad.empty()?0:1;
}
