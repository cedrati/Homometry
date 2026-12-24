// All subsets of Z_N up to rotation: smallest n where two non congruent subsets (rotations, reflections) share the k-deck
// (multiset of shapes of their k-point subsets, up to rotation and reflection), k = 3, 4, 5...
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef unsigned long long ull; static int N; static U M;
static inline U rot(U s,int a){a%=N;return a?((s>>a)|(s<<(N-a)))&M:s;}
static U rev(U s){U r=0;for(int i=0;i<N;i++)if(s>>i&1)r|=1u<<((N-i)%N);return r;}
static U canon(U s){U b=~0u,t=rev(s);for(int i=0;i<N;i++){b=min(b,rot(s,i));b=min(b,rot(t,i));}return b;}
struct Shape{U s;int sym;}; // canonical k-subsets
static vector<vector<U>> types; // for each shape: the distinct sets containing 0 in its orbit under rotation+reflection, first elt 0
static map<int,vector<vector<U>>> T;
static void build(int k){ // orbit representatives; count of occurrences = #{rotations i, orientations : pattern in s}/stabiliser
 set<U> seen;vector<vector<U>> r;vector<int> c(k-1);
 function<void(int,int,U)> go=[&](int i,int from,U s){if(i==k){U q=canon(s);if(seen.insert(q).second){U t=rev(q);bool same=false;for(int j=0;j<N;j++)if(rot(t,j)==q)same=true;r.push_back(same?vector<U>{q}:vector<U>{q,t});}return;}for(int j=from;j<N;j++)go(i+1,j+1,s|1u<<j);};
 go(1,1,1);T[k]=r;}
static int occ(U s,U p){U x=M;for(U q=p;q;q&=q-1)x&=rot(s,__builtin_ctz(q));return __builtin_popcount(x);} // every stabiliser is the same for both sets
static ull mix(ull h,ull v){h^=v+0x9e3779b97f4a7c15ull+(h<<6)+(h>>2);h*=0xff51afd7ed558ccdull;return h^h>>33;}
static vector<int> deck(U s,int k){vector<int> v;for(auto&t:T[k]){int c=0;for(U p:t)c+=occ(s,p);v.push_back(c);}return v;}
static ull h3(U s){ull h=1;for(auto&t:T[3]){int c=0;for(U p:t)c+=occ(s,p);h=mix(h,c);}return h;}
static vector<vector<U>> by; static int a[64];
static void gen(int t,int p){if(t>N){if(N%p==0){U s=0;int n=0;for(int i=1;i<=N;i++)if(a[i]){s|=1u<<(i-1);n++;}if(n>=3&&2*n<=N)by[n].push_back(s);}return;}a[t]=a[t-p];gen(t+1,p);for(int j=a[t-p]+1;j<=1;j++){a[t]=j;gen(t+1,t);}}
int main(int c,char**v){for(N=atoi(v[1]);N<=atoi(v[2]);N++){M=N==32?~0u:(1u<<N)-1;T.clear();for(int k=3;k<=4;k++)build(k);by.assign(N+1,{});a[0]=0;gen(1,1);
  printf("N=%d:",N);bool any=false;for(int n=3;2*n<=N;n++){vector<pair<ull,U>> H;for(U s:by[n])H.push_back({h3(s),s});by[n].clear();by[n].shrink_to_fit();sort(H.begin(),H.end());long p3=0,p4=0;int hi=0;pair<U,U> e4;
   for(size_t i=0;i<H.size();){size_t j=i;while(j<H.size()&&H[j].first==H[i].first)j++;if(j-i>1){set<U> R;for(size_t q=i;q<j;q++)R.insert(canon(H[q].second));vector<U> L(R.begin(),R.end());for(size_t x=0;x<L.size();x++)for(size_t y=x+1;y<L.size();y++)if(deck(L[x],3)==deck(L[y],3)){p3++;if(n>4&&deck(L[x],4)==deck(L[y],4)){p4++;e4={L[x],L[y]};}}}i=j;}
   if(p3){any=true;printf(" n%d:%ld",n,p3);}if(p4){printf("[same 4-deck:%ld A=",p4);for(int w=0;w<2;w++){U s=w?e4.second:e4.first;for(int i=0;i<N;i++)if(s>>i&1)printf("%d ",i);if(!w)printf("B=");}printf("]");}fflush(stdout);}
  puts(any?"":" none");fflush(stdout);}}
