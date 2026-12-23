#include <bits/stdc++.h>
#include <boost/multiprecision/cpp_int.hpp>
using namespace std; using boost::multiprecision::cpp_int;
int ps[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
const int P=24, Q=25;
int qs[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
using U128=unsigned __int128; int pc(U128 x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}
int fac[98][Q];
void initfac(){for(int x=1;x<98;x++){int y=x;for(int j=0;j<Q;j++)while(y%qs[j]==0){fac[x][j]++;y/=qs[j];}}}
cpp_int ipow(int b,int e){cpp_int r=1, a=b;while(e){if(e&1)r*=a;a*=a;e>>=1;}return r;}
int compare_best(const array<int,Q>& E,const array<int,Q>& B){cpp_int n=1,d=1;for(int j=0;j<Q;j++){int z=E[j]-B[j];if(z>0)n*=ipow(qs[j],z);else if(z<0)d*=ipow(qs[j],-z);}return n>d?1:(n<d?-1:0);}
array<int,Q> bestE{}; vector<int> bestH={0,2,30,72,132,140,182};
long long nodes=0, leaves=0, admprune=0, boundprune=0, ties=0, better=0;
void dfs(int start,int k, vector<int>& H, const U128 masks[], const int nus[], array<int,Q>& E){
 nodes++; if(k==7){leaves++;int cmp=compare_best(E,bestE);if(cmp>0){better++;bestE=E;bestH=H;cerr<<"NEW:";for(int x:H)cerr<<" "<<x;cerr<<"\n";}else if(cmp==0){ties++; cerr<<"TIE:";for(int x:H)cerr<<" "<<x;cerr<<"\n";}return;}
 int need=7-k;
 for(int h=start;h<=200-2*(need-1);h+=2){
  U128 nm[P];int nn[P];bool bad=false;array<int,Q> EE=E;
  for(int i=0;i<P;i++){
   U128 b=((U128)1)<<(h%ps[i]);nm[i]=masks[i]|b;nn[i]=pc(nm[i]);
   if(ps[i]<=7&&nn[i]==ps[i]){bad=true;break;}
   if(nn[i]!=nus[i])for(int j=0;j<Q;j++)EE[j]+=fac[ps[i]-nn[i]][j]-fac[ps[i]-nus[i]][j];
  }
  if(bad){admprune++;continue;}
  if(compare_best(EE,bestE)<0){boundprune++;continue;}
  H.push_back(h);dfs(h+2,k+1,H,nm,nn,EE);H.pop_back();
 }
}
int main(){initfac();
 // exact exponent vector for H0 score 221/600
 cpp_int num=221,den=600; for(int j=0;j<Q;j++){while(num%qs[j]==0){bestE[j]++;num/=qs[j];}while(den%qs[j]==0){bestE[j]--;den/=qs[j];}}
 if(num!=1||den!=1){cerr<<"bad factorization\n";return 2;}
 U128 masks[P];int nus[P];array<int,Q>E{};
 for(int i=0;i<P;i++){masks[i]=1;nus[i]=1;int d=ps[i]<=7?ps[i]:ps[i]-7;for(int j=0;j<Q;j++)E[j]+=fac[ps[i]-1][j]-fac[d][j];}
 vector<int> H={0};dfs(2,1,H,masks,nus,E);
 cout<<"best H";for(int x:bestH)cout<<" "<<x;cout<<"\nnodes "<<nodes<<" leaves "<<leaves<<" ties "<<ties<<" better "<<better<<" admprune "<<admprune<<" boundprune "<<boundprune<<"\n";
}