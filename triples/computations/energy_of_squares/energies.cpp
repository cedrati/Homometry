// Energy of squares of all pairs of twins up to a given diameter (at most 31).
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long u;
map<int,map<int,int>> EE;map<pair<int,int>,pair<int,int>> EM;map<int,int> MXC;int main(int c,char**a){int DM=atoi(a[1]);map<int,map<int,int>> H;map<pair<int,int>,vector<string>> ex;long pairs=0;map<int,map<int,int>> big;
for(int D=3;D<=DM;D++){vector<pair<u,unsigned>>v;v.reserve((1ull<<(D-2))+(1ull<<(D/2+1)));for(u b=0;b<(1ull<<(D-1));b++){unsigned s=1u|(unsigned)(b<<1)|(1u<<D);unsigned r=0;for(unsigned t=s,i=0;i<=(unsigned)D;i++,t>>=1)r=r<<1|(t&1);if(s>r)continue;
 u k=0;for(int d=1;d<=D;d++)k=(k^__builtin_popcount(s&(s>>d)))*0x9E3779B97F4A7C15ull,k^=k>>29;v.push_back({k,s});}
 sort(v.begin(),v.end());
 for(size_t i=0;i+1<v.size();i++)for(size_t j=i+1;j<v.size()&&v[j].first==v[i].first;j++){unsigned x=v[i].second,y=v[j].second;bool ok=true;for(int d=1;d<=D;d++)ok&=__builtin_popcount(x&(x>>d))==__builtin_popcount(y&(y>>d));if(!ok)continue;
  int T[32][32]={};auto add=[&](unsigned s,int g){for(int p=1;p<=D;p++)for(int q=1;p+q<=D;q++)T[min(p,q)][max(p,q)]+=g*__builtin_popcount(s&(s>>p)&(s>>(p+q)));};add(x,1);add(y,-1);int m=0;for(auto&r:T)for(int z:r)if(z>0)m+=z;
  int n=__builtin_popcount(x);int e=0,mx=0;for(auto&r:T)for(int z:r){e+=z*z;mx=max(mx,abs(z));}H[n][m]++;pairs++;{auto&q=EE[n];q[e]++;if(m<=12){auto&w=EM[{n,m}];if(!w.first||e<w.first)w.first=e;w.second=max(w.second,e);}MXC[mx]++;if(n>=10&&e<16){printf("n=%d D=%d m=%d energy=%d max=%d\n",n,D,m,e,mx);}}if(n>=10&&m<=11){string s="D="+to_string(D)+" ";for(unsigned w:{x,y}){s+="{";for(int t=0;t<=D;t++)if(w>>t&1)s+=to_string(t)+" ";s+="} ";}ex[{m,n}].push_back(s);}}}
for(auto&h:EE){printf("n=%d energies:",h.first);int k=0;for(auto&p:h.second)if(k++<7)printf(" %d(%d)",p.first,p.second);puts("");}printf("largest coefficient:");for(auto&p:MXC)if(p.first<9)printf(" %d(%d)",p.first,p.second);puts("");}