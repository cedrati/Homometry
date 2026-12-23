// Variante « Ungar sur F_p » : |D(S)| (verticale comprise) ≥ 2τ ? Tous les points de AG(2,p), premier point fixé en (0,0) par translation.
// Problème D (dual de C₀_U) : S ⊂ {(w,a) : w ≠ 0} ⊂ AG(2,p), |S| = 2τ, partitionné en τ paires P_i dont les
// directions q_i (non verticales) sont distinctes et PRIVÉES (aucune autre paire de S ne détermine q_i).
// Question : nombre de directions non verticales déterminées par S, hors {q_i}, est-il ≥ τ − 1 ?
// Normalisation sans perte de généralité : le groupe (w,a) ↦ (c w, c a + d w + e), c ≠ 0, préserve w ≠ 0 et la verticalité ;
// on fixe le premier point à (1,0).  Direction d'une paire = instant de croisement t = (a2−a1)/(w1−w2) ; verticale si w1 = w2.
// usage : ./probD p tau
#include <bits/stdc++.h>
using namespace std;
int P,INV[128]; int md(long long x){x%=P;return x<0?x+P:x;}
int main(int c,char**v){
 if(c!=3){fprintf(stderr,"usage: %s p tau\n",v[0]);return 2;}
 P=atoi(v[1]); int tau=atoi(v[2]);
 if(P<2||P>113){fprintf(stderr,"p hors domaine\n");return 2;}
 for(int x=2;x*x<=P;x++) if(P%x==0){fprintf(stderr,"p non premier\n");return 2;}
 if(tau<1||2*tau>12){fprintf(stderr,"tau hors domaine (1..6)\n");return 2;}
 for(int x=1;x<P;x++)for(int y=1;y<P;y++)if(x*y%P==1)INV[x]=y;
 vector<pair<int,int>> pts; for(int w=0;w<P;w++)for(int a=0;a<P;a++) if(!(w==0&&a==0)) pts.push_back({w,a});
 int k=2*tau, m=k-1, N=pts.size();
 long long sets=0, configs=0, viol=0; map<int,long long> hist; string ex;
 vector<int> id(m); iota(id.begin(),id.end(),0);
 vector<pair<int,int>> S(k); int dir[12][12];
 while(true){
  S[0]={0,0}; for(int i=0;i<m;i++) S[i+1]=pts[id[i]]; sets++;
  for(int i=0;i<k;i++)for(int j=0;j<k;j++) dir[i][j]= (i==j||S[i].first==S[j].first)? -1 : md((long long)(S[j].second-S[i].second)*INV[md(S[i].first-S[j].first)]);
  int cnt[128]={0}; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++) if(dir[i][j]>=0) cnt[dir[i][j]]++;
  int ndir=0; for(int t=0;t<P;t++) if(cnt[t]) ndir++; bool vert=false; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++) if(S[i].first==S[j].first) vert=true; ndir+=vert;
  // appariements parfaits
  vector<int> mate(k,-1);
  function<void()> rec=[&](){
    int i=0; while(i<k&&mate[i]>=0) i++;
    if(i==k){ // vérifier privauté et distinction
      set<int> q; for(int a=0;a<k;a++) if(a<mate[a]){ int t=dir[a][mate[a]]; if(t<0||cnt[t]!=1) return; q.insert(t);} 
      if((int)q.size()!=tau) return;
      configs++; int rest=ndir; hist[rest]++;
      if(rest<2*tau){ viol++; if(ex.empty()){ ostringstream o; for(int a=0;a<k;a++) if(a<mate[a]) o<<"{("<<S[a].first<<","<<S[a].second<<"),("<<S[mate[a]].first<<","<<S[mate[a]].second<<")} "; ex=o.str(); } }
      return; }
    for(int j=i+1;j<k;j++) if(mate[j]<0){ mate[i]=j; mate[j]=i; rec(); mate[i]=mate[j]=-1; }
  };
  rec();
  int j=m-1; while(j>=0&&id[j]==N-m+j)j--; if(j<0)break; id[j]++; for(int t=j+1;t<m;t++)id[t]=id[t-1]+1;
 }
 printf("p=%d tau=%d : ensembles normalisés=%lld, configurations (S, appariement privé)=%lld, violations=%lld ; histogramme de |D(S)| (verticale comprise) :",P,tau,sets,configs,viol);
 for(auto&kv:hist) printf(" %d->%lld",kv.first,kv.second); printf("\n"); if(!ex.empty()) printf("  exemple de violation : %s\n",ex.c_str());
 return viol?1:0;
}
