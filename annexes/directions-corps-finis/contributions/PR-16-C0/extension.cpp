// Lemme d'extension (candidat pour une récurrence sur τ dans le Problème D) :
//  (E∀) pour TOUTE paire privée P_i, une direction non verticale d'une paire croisée {x ∈ P_i, y ∉ P_i}
//       n'est déterminée par aucune paire de S ∖ P_i ;
//  (E∃) il EXISTE une telle paire P_i.
// Mêmes configurations que probD (S ⊂ {w ≠ 0}, premier point (1,0), appariements à directions privées distinctes).
// usage : ./extension p tau
#include <bits/stdc++.h>
using namespace std;
int P,INV[128]; int md(long long x){x%=P;return x<0?x+P:x;}
int main(int c,char**v){
 if(c!=3){fprintf(stderr,"usage: %s p tau\n",v[0]);return 2;}
 P=atoi(v[1]); int tau=atoi(v[2]); bool pr=P>=2; for(int x=2;x*x<=P;x++) if(P%x==0) pr=false;
 if(!pr||P>113||tau<2||tau>6){fprintf(stderr,"arguments hors domaine\n");return 2;}
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 vector<pair<int,int>> pts; for(int w=1;w<P;w++)for(int a=0;a<P;a++) if(!(w==1&&a==0)) pts.push_back({w,a});
 int k=2*tau,m=k-1,N=pts.size(); long long configs=0,failAll=0,failEx=0; string ex;
 vector<int> id(m); iota(id.begin(),id.end(),0); vector<pair<int,int>> S(k); int dir[12][12];
 while(true){
  S[0]={1,0}; for(int i=0;i<m;i++) S[i+1]=pts[id[i]];
  for(int i=0;i<k;i++)for(int j=0;j<k;j++) dir[i][j]=(i==j||S[i].first==S[j].first)?-1:md((long long)(S[j].second-S[i].second)*INV[md(S[i].first-S[j].first)]);
  int cnt[128]={0}; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++) if(dir[i][j]>=0) cnt[dir[i][j]]++;
  vector<int> mate(k,-1);
  function<void()> rec=[&](){
   int i=0; while(i<k&&mate[i]>=0) i++;
   if(i==k){ set<int> q; for(int a=0;a<k;a++) if(a<mate[a]){int t=dir[a][mate[a]]; if(t<0||cnt[t]!=1) return; q.insert(t);} if((int)q.size()!=tau) return;
     configs++; int good=0;
     for(int a=0;a<k;a++) if(a<mate[a]){ int b=mate[a];
       // directions déterminées par S \ {a,b}
       vector<char> inRest(P,0); for(int x=0;x<k;x++) for(int y=x+1;y<k;y++) if(x!=a&&x!=b&&y!=a&&y!=b&&dir[x][y]>=0) inRest[dir[x][y]]=1;
       bool nw=false; for(int x:{a,b}) for(int y=0;y<k;y++) if(y!=a&&y!=b&&dir[x][y]>=0&&!inRest[dir[x][y]]) nw=true;
       if(nw) good++; }
     if(good<tau) failAll++; if(good==0){ failEx++; if(ex.empty()){ ostringstream o; for(int a=0;a<k;a++) if(a<mate[a]) o<<"{("<<S[a].first<<","<<S[a].second<<"),("<<S[mate[a]].first<<","<<S[mate[a]].second<<")} "; ex=o.str(); } }
     return; }
   for(int j=i+1;j<k;j++) if(mate[j]<0){ mate[i]=j; mate[j]=i; rec(); mate[i]=mate[j]=-1; }
  };
  rec();
  int j=m-1; while(j>=0&&id[j]==N-m+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<m;t++)id[t]=id[t-1]+1;
 }
 printf("p=%d tau=%d : configurations=%lld ; echecs de (E-pour-tout)=%lld ; echecs de (E-il-existe)=%lld\n",P,tau,configs,failAll,failEx);
 if(!ex.empty()) printf("  exemple d'echec de (E-il-existe) : %s\n",ex.c_str());
}
