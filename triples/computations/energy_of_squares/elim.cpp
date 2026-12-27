// Sparse elimination modulo p = 2^61-1, then the coefficients as fractions.
// Input: nv neq, then lines "k c v c v ..". The largest index is eliminated first.
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;typedef __uint128_t U;const u P=(1ULL<<61)-1;
u mul(u a,u b){U z=(U)a*b;u r=(u)(z&P)+(u)(z>>61);return r>=P?r-P:r;}u pw(u a,u e){u r=1;for(;e;e>>=1,a=mul(a,a))if(e&1)r=mul(r,a);return r;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");int nv,ne;if(fscanf(f,"%d %d",&nv,&ne)!=2)return 1;
 vector<vector<pair<int,long>>>R(ne);for(auto&r:R){int k;if(fscanf(f,"%d",&k)!=1)return 1;r.resize(k);for(auto&x:r)if(fscanf(f,"%d %ld",&x.first,&x.second)!=2)return 1;sort(r.rbegin(),r.rend());}
 sort(R.begin(),R.end(),[](auto&a,auto&b){return make_pair(a[0].first,a.size())<make_pair(b[0].first,b.size());});
 vector<vector<pair<int,u>>>pv(nv);vector<u>a(nv,0);long fill=0;int rk=0;double t0=clock();
 auto red=[&](int top,int skip){vector<pair<int,u>>o;for(int j=top;j>=0;j--)if(a[j]){if(j!=skip&&pv[j].size()){u q=P-a[j];for(auto&x:pv[j]){u z=a[x.first]+mul(q,x.second);a[x.first]=z>=P?z-P:z;}a[j]=0;}else{o.push_back({j,a[j]});a[j]=0;}}return o;};
 for(auto&r:R){for(auto&x:r)a[x.first]=x.second<0?P+x.second:x.second;auto o=red(r[0].first,-1);if(o.empty())continue;u i=pw(o[0].second,P-2);for(auto&x:o)x.second=mul(x.second,i);fill+=o.size();pv[o[0].first]=o;rk++;}
 // full reduction, from the bottom up
 for(int j=0;j<nv;j++)if(pv[j].size()){for(auto&x:pv[j])a[x.first]=x.second;pv[j]=red(j,j);}
 vector<int>fr;for(int j=0;j<nv;j++)if(pv[j].empty())fr.push_back(j);
 fprintf(stderr,"nv %d eq %d rank %d free %zu fill %ld %.0fs\n",nv,ne,rk,fr.size(),fill,(clock()-t0)/CLOCKS_PER_SEC);
 // fractions
 long bad=0,mx=0;FILE*g=fopen(v[2],"w");fprintf(g,"%zu\n",fr.size());for(int x:fr)fprintf(g,"%d ",x);fprintf(g,"\n");
 for(int j=0;j<nv;j++)if(pv[j].size()){fprintf(g,"%d %zu",j,pv[j].size()-1);for(size_t i=1;i<pv[j].size();i++){u q=P-pv[j][i].second;
   __int128 r0=P,r1=q,s0=0,s1=1;while(r1>(1LL<<30)){__int128 k=r0/r1,t=r0-k*r1;r0=r1;r1=t;t=s0-k*s1;s0=s1;s1=t;}
   long nu=r1,de=s1;if(de<0){nu=-nu;de=-de;}if(de>(1L<<29))bad++;mx=max({mx,labs(nu),de});fprintf(g," %d %.17g",pv[j][i].first,(double)nu/de);}fprintf(g,"\n");}
 fprintf(stderr,"doubtful fractions %ld (must be 0), largest numerator or denominator %ld\n",bad,mx);}
