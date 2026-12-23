// Expérience E2 (Claude, 17/12/2026) : « défaut ↔ structure » pour les directions.
// Pour U ⊂ AG(2,q), m(U) = nombre maximal de points de U sur une droite, et l'on teste l'inégalité
// candidate  |D(U)| ≥ |U| − m(U) + 2  (U non aligné). Moteur exhaustif, (0,0) ∈ U par translation.
// usage : ./kneser_dir p nmin nmax    (p premier)
#include <bits/stdc++.h>
using namespace std; int P,INV[64];
int main(int c,char**v){P=atoi(v[1]);int nmin=atoi(v[2]),nmax=atoi(v[3]);for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 vector<pair<int,int>> pts; for(int a=0;a<P;a++)for(int b=0;b<P;b++) pts.push_back({a,b});
 for(int n=nmin;n<=nmax;n++){ long long cnt=0,viol=0; map<int,long long> slack; vector<int> id(n-1); iota(id.begin(),id.end(),1); int N=pts.size(); string ex;
  while(true){ vector<pair<int,int>> U={{0,0}}; for(int i:id)U.push_back(pts[i]);
   // directions et lignes
   set<int> D; map<pair<int,int>,int> lines; // (dir, valeur projetée) -> nb
   for(int d=0; d<=P; d++){ map<int,int> m; for(auto&u:U){ int key = d==P? u.first : ((u.second - d*u.first)%P+P)%P; m[key]++; }
     int mx=0; for(auto&kv:m) mx=max(mx,kv.second); if(mx>=2) D.insert(d); lines[{d,0}]=mx; }
   int mcol=0; for(auto&kv:lines) mcol=max(mcol,kv.second);
   if((int)D.size()>=2){ cnt++; int s=(int)D.size()-(n-mcol+2); slack[s]++; if(s<0){viol++; if(ex.empty()){ostringstream o; for(auto&u:U)o<<"("<<u.first<<","<<u.second<<")"; o<<" |D|="<<D.size()<<" m="<<mcol; ex=o.str();}} }
   int j=n-2; while(j>=0&&id[j]==N-(n-1)+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<n-1;t++)id[t]=id[t-1]+1; }
  printf("p=%d |U|=%d : ensembles non alignés=%lld violations de |D| ≥ |U|−m+2 : %lld ; marge min=%d%s%s\n",P,n,cnt,viol,slack.begin()->first, ex.empty()?"":" ; ex. ",ex.c_str()); fflush(stdout);}
}
