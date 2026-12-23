#include <bits/stdc++.h>
using namespace std;
#ifndef P
#define P 17
#endif
const int p=P, N=p*(p-1);
struct Line{int w,a;};
int main(){
 vector<Line> L; L.reserve(N);
 for(int w=1;w<p;w++) for(int a=0;a<p;a++) L.push_back({w,a});
 vector<int> inv(p,0), vid(N);
 for(int a=1;a<p;a++) for(int b=1;b<p;b++) if((a*b)%p==1){inv[a]=b;break;}
 vector<unsigned char> mt((size_t)N*N,255);
 for(int i=0;i<N;i++){
   vid[i]=(-L[i].a*inv[L[i].w])%p; if(vid[i]<0)vid[i]+=p;
   for(int j=0;j<N;j++){
     if(L[i].w==L[j].w) continue;
     int den=(L[i].w-L[j].w)%p; if(den<0)den+=p;
     int num=(L[j].a-L[i].a)%p; if(num<0)num+=p;
     mt[(size_t)i*N+j]=(unsigned char)((num*inv[den])%p);
   }
 }
 const int base=0; // (w,a)=(1,0)
 long long supports=0,tau2supports=0,xchecks=0,freecnt=0,mincnt=0;
 for(int i=1;i<N;i++)for(int j=i+1;j<N;j++)for(int k=j+1;k<N;k++){
   supports++;
   int ids[4]={base,i,j,k};
   uint64_t Tsub[16]={};
   for(int s=1;s<16;s++){
     int bit=__builtin_ctz((unsigned)s),prev=s&(s-1),q=ids[bit];
     Tsub[s]=Tsub[prev]|(1ULL<<vid[q]);
     for(int b=0;b<4;b++)if(prev>>b&1){int t=mt[(size_t)q*N+ids[b]];if(t!=255)Tsub[s]|=1ULL<<t;}
   }
   uint64_t Tmask=Tsub[15];
   // Intersect all witness-pair masks at each event time.
   int common[64]; bool seen[64]={}; for(int t=0;t<p;t++)common[t]=31;
   auto add=[&](int t,int mask){common[t]&=mask;seen[t]=true;};
   for(int q=0;q<4;q++)add(vid[ids[q]],1|(1<<(q+1)));
   for(int a=0;a<4;a++)for(int b=0;b<a;b++){
     int t=mt[(size_t)ids[a]*N+ids[b]];
     if(t!=255)add(t,(1<<(a+1))|(1<<(b+1)));
   }
   // For a minimal 4-support, tau=2 iff there are no singleton pins and
   // exactly two disjoint double-pin edges covering all four active vertices.
   int edges=0,used=0; bool good=true;
   for(int t=0;t<p;t++)if(seen[t]){
     int active=common[t]&30,pc=__builtin_popcount((unsigned)active);
     if(pc==1||pc>2){good=false;break;}
     if(pc==2){if(used&active){good=false;break;}used|=active;edges++;}
   }
   if(!good||edges!=2||used!=30)continue;
   tau2supports++;
   for(int xi=0;xi<N;xi++){
     if(xi==base||xi==i||xi==j||xi==k)continue;
     xchecks++;
     uint64_t hx=1ULL<<vid[xi],hparts[4];
     for(int q=0;q<4;q++){
       int t=mt[(size_t)xi*N+ids[q]];
       hparts[q]=(t==255?0:(1ULL<<t)); hx|=hparts[q];
     }
     if(hx&~Tmask)continue;
     freecnt++;
     uint64_t Hsub[16]={}; Hsub[0]=1ULL<<vid[xi];
     for(int s=1;s<16;s++){
       int bit=__builtin_ctz((unsigned)s),prev=s&(s-1);
       Hsub[s]=Hsub[prev]|hparts[bit];
     }
     bool minimal=true;
     for(int s=0;s<15;s++)if((Hsub[s]&~Tsub[s])==0){minimal=false;break;}
     if(!minimal)continue;
     mincnt++;
#ifdef PRINT_CASES
     cout<<"TAU2 ";
     for(int q=0;q<4;q++)cout<<L[ids[q]].w<<","<<L[ids[q]].a<<(q==3?" ":" ");
     cout<<"X "<<L[xi].w<<","<<L[xi].a<<" Tsize "<<__builtin_popcountll(Tmask)<<"\n";
#endif
   }
 }
 cout<<"p="<<p<<" supports="<<supports<<" tau2_supports="<<tau2supports
     <<" tau2_X_checks="<<xchecks<<" free="<<freecnt<<" minimal_r4_tau2="<<mincnt<<"\n";
}