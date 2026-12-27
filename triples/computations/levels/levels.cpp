// Note 22, section 6. All pairs of twins up to a diameter (at most 27): number of pairs for each number of points n and level m
// (m = number of unmatched triples). A 64-bit hash groups the sets, then the distances are compared exactly.
// usage: ./levels 27
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
int main(int c,char**a){int DM=atoi(a[1]);map<int,map<int,int>> H;map<pair<int,int>,vector<string>> ex;long pairs=0;map<int,map<int,int>> big;
for(int D=3;D<=DM;D++){vector<pair<u,unsigned>>v;v.reserve((1ull<<(D-2))+(1ull<<(D/2+1)));for(u b=0;b<(1ull<<(D-1));b++){unsigned s=1u|(unsigned)(b<<1)|(1u<<D);unsigned r=0;for(unsigned t=s,i=0;i<=(unsigned)D;i++,t>>=1)r=r<<1|(t&1);if(s>r)continue;
 u k=0;for(int d=1;d<=D;d++)k=(k^__builtin_popcount(s&(s>>d)))*0x9E3779B97F4A7C15ull,k^=k>>29;v.push_back({k,s});}
 sort(v.begin(),v.end());
 for(size_t i=0;i+1<v.size();i++)for(size_t j=i+1;j<v.size()&&v[j].first==v[i].first;j++){unsigned x=v[i].second,y=v[j].second;bool ok=true;for(int d=1;d<=D;d++)ok&=__builtin_popcount(x&(x>>d))==__builtin_popcount(y&(y>>d));if(!ok)continue;
  int T[32][32]={};auto add=[&](unsigned s,int g){for(int p=1;p<=D;p++)for(int q=1;p+q<=D;q++)T[min(p,q)][max(p,q)]+=g*__builtin_popcount(s&(s>>p)&(s>>(p+q)));};add(x,1);add(y,-1);int m=0;for(auto&r:T)for(int z:r)if(z>0)m+=z;
  int n=__builtin_popcount(x);H[n][m]++;pairs++;if(n>=10&&m<=11){string s="D="+to_string(D)+" ";for(unsigned w:{x,y}){s+="{";for(int t=0;t<=D;t++)if(w>>t&1)s+=to_string(t)+" ";s+="} ";}ex[{m,n}].push_back(s);}}}
printf("%ld pairs, diameter <= %d\n",pairs,DM);
for(auto&h:H){printf("n=%d total %d :",h.first,[&]{int t=0;for(auto&p:h.second)t+=p.second;return t;}());int k=0;for(auto&p:h.second)if(k++<16)printf(" %d(%d)",p.first,p.second);puts("");}
map<int,int>A;for(auto&h:H)if(h.first>=10)for(auto&p:h.second)A[p.first]+=p.second;printf("n>=10, all sizes:");for(auto&p:A)if(p.first<=45)printf(" %d(%d)",p.first,p.second);puts("");
for(auto&e:ex){printf("m=%d n=%d : %zu\n",e.first.first,e.first.second,e.second.size());for(size_t i=0;i<e.second.size();i++)puts(("   "+e.second[i]).c_str());}}
