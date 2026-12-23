
#include <bits/stdc++.h>
using namespace std;
const int p=13;
struct Line {int w,a;};
int mod(int x){x%=p; if(x<0)x+=p; return x;}
int invp(int x){for(int i=1;i<p;i++) if(mod(x*i)==1) return i; return 0;}
int meet(Line A, Line B){ if(A.w==B.w) return -1; return mod((B.a-A.a)*invp(A.w-B.w));}
int visit(Line A){return mod(-A.a*invp(A.w));}
int main(){
 vector<Line> all;
 for(int w=1;w<p;w++) for(int a=0;a<p;a++) if(!(w==1&&a==0)) all.push_back({w,a});
 // normalized M contains Y0=(1,0), choose 3 others.
 Line Y0{1,0};
 long long configs=0, xchecks=0, freecnt=0, mincnt=0, tauhist[5]={}, gap_hist[10]={}, tau2gap[10]={};
 int mingap_tau[5]={99,99,99,99,99}, maxgap_tau[5]={-99,-99,-99,-99,-99};
 long long free_by_T[2]={}, minimal_by_T[2]={};
 int maxgap=-99; vector<int> witness;
 for(int i=0;i<(int)all.size();i++) for(int j=i+1;j<(int)all.size();j++) for(int k=j+1;k<(int)all.size();k++){
   Line M[4]={Y0,all[i],all[j],all[k]};
   bool distinct=true;
   for(int a=0;a<4;a++) for(int b=0;b<a;b++) if(M[a].w==M[b].w&&M[a].a==M[b].a) distinct=false;
   if(!distinct) continue;
   configs++;
   int Tsub[16]={};
   for(int s=1;s<16;s++){
     int bit=__builtin_ctz((unsigned)s), prev=s&(s-1);
     Tsub[s]=Tsub[prev] | (1<<visit(M[bit]));
     for(int q=0;q<4;q++) if(prev>>q&1){int t=meet(M[bit],M[q]); if(t>=0) Tsub[s] |= 1<<t;}
   }
   int Tmask=Tsub[15];
   for(int w=1;w<p;w++) for(int a=0;a<p;a++){
     Line X{w,a}; bool inM=false;
     for(int q=0;q<4;q++) if(X.w==M[q].w&&X.a==M[q].a) inM=true;
     if(inM) continue;
     xchecks++;
     int hx=1<<visit(X);
     for(int q=0;q<4;q++){int t=meet(X,M[q]); if(t>=0) hx |= 1<<t;}
     if((hx & ~Tmask)!=0) continue;
     freecnt++; free_by_T[__builtin_popcount((unsigned)Tmask)<=p-2?0:1]++;
     bool minimal=true;
     int Hsub[16]={};
     Hsub[0]=1<<visit(X);
     for(int s=1;s<16;s++){
       int bit=__builtin_ctz((unsigned)s), prev=s&(s-1);
       Hsub[s]=Hsub[prev];
       int t=meet(X,M[bit]); if(t>=0) Hsub[s] |= 1<<t;
     }
     for(int s=0;s<15;s++) if((Hsub[s] & ~Tsub[s])==0){minimal=false;break;}
     if(!minimal) continue;
     mincnt++; minimal_by_T[__builtin_popcount((unsigned)Tmask)<=p-2?0:1]++;
     // pin structure from witness pairs in 5-line arrangement: passive + four actives
     int common[31]; bool seen[31]={};
     for(int t=0;t<p;t++) common[t]=31; // 5 bits
     auto addpair=[&](int t,int mask){common[t]&=mask;seen[t]=true;};
     for(int q=0;q<4;q++) addpair(visit(M[q]), 1 | (1<<(q+1)));
     for(int u=0;u<4;u++) for(int v=0;v<u;v++){
       int t=meet(M[u],M[v]); if(t>=0) addpair(t,(1<<(u+1))|(1<<(v+1)));
     }
     int pin[31]={}; bool A1[4]={};
     for(int t=0;t<p;t++) if(seen[t]){
       int active=common[t] & 30; // remove passive bit
       pin[t]=active;
       if(__builtin_popcount((unsigned)active)==1){
         int q=__builtin_ctz((unsigned)active)-1; if(q>=0&&q<4) A1[q]=true;
       }
     }
     bool A2[4]; for(int q=0;q<4;q++) A2[q]=!A1[q];
     int parent[4]={0,1,2,3}, deg[4]={};
     auto root=[&](int x){while(parent[x]!=x){parent[x]=parent[parent[x]];x=parent[x];}return x;};
     int edges=0;
     for(int t=0;t<p;t++) if(__builtin_popcount((unsigned)pin[t])==2){
       int u=__builtin_ctz((unsigned)pin[t])-1;
       int v=31-__builtin_clz((unsigned)pin[t])-1;
       if(u>=0&&u<4&&v>=0&&v<4){int ru=root(u),rv=root(v); if(ru!=rv)parent[ru]=rv; deg[u]++;deg[v]++;edges++;}
     }
     int tau=0;
     for(int q=0;q<4;q++) if(root(q)==q){
       int nodes=0, e=0; bool allA2=true;
       for(int z=0;z<4;z++) if(root(z)==q){nodes++;if(!A2[z])allA2=false;e+=deg[z];}
       e/=2;
       if(nodes>=2&&allA2&&e==nodes-1) tau++;
     }
     if(tau<5) tauhist[tau]++;
     if(tau==2) cout<<"TAU2 "<<M[0].w<<","<<M[0].a<<" "<<M[1].w<<","<<M[1].a<<" "<<M[2].w<<","<<M[2].a<<" "<<M[3].w<<","<<M[3].a<<" X "<<X.w<<","<<X.a<<"\n";
     int ell=__builtin_popcount((unsigned)Tmask)-1;
     int gap=4-(ell+1);
     if(tau<5){mingap_tau[tau]=min(mingap_tau[tau],gap);maxgap_tau[tau]=max(maxgap_tau[tau],gap);}
     if(gap>=-9&&gap<=0) gap_hist[-gap]++;
     if(tau==2&&gap>=-9&&gap<=0) tau2gap[-gap]++;
     if(gap>maxgap){maxgap=gap; witness.clear(); witness={M[0].w,M[0].a,M[1].w,M[1].a,M[2].w,M[2].a,M[3].w,M[3].a,X.w,X.a,tau,__builtin_popcount((unsigned)Tmask)};}
   }
 }
 cout<<"normalized_M="<<configs<<" X_checks="<<xchecks<<" free="<<freecnt<<" minimal_r4="<<mincnt<<"\n";
 cout<<"free_Tsize_le_"<<p-2<<"="<<free_by_T[0]<<" free_Tsize_"<<p-1<<"="<<free_by_T[1]<<"\n";
 cout<<"minimal_Tsize_le_"<<p-2<<"="<<minimal_by_T[0]<<" minimal_Tsize_"<<p-1<<"="<<minimal_by_T[1]<<"\n";
 cout<<"tau_hist";for(int i=0;i<5;i++)cout<<" "<<i<<":"<<tauhist[i];cout<<"\n";
 cout<<"gap_hist (index d means gap=-d):";for(int i=0;i<10;i++)cout<<" "<<i<<":"<<gap_hist[i];cout<<"\n";
 cout<<"tau2 gap_hist:";for(int i=0;i<10;i++)cout<<" "<<i<<":"<<tau2gap[i];cout<<"\n";
 cout<<"gap ranges by tau:";for(int i=0;i<5;i++)cout<<" tau"<<i<<"=["<<mingap_tau[i]<<","<<maxgap_tau[i]<<"]";cout<<"\n";
 cout<<"max r-(ell+1)="<<maxgap<<" witness";for(int z:witness)cout<<" "<<z;cout<<"\n";
}