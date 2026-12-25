// Note 24. Same program as three_point_factors/long_middle.cpp, but it also writes every pair with a full middle (period 1) on the error output: m, then the two sets.
// Sets = left end (w cells) + full or periodic middle + right end (w cells). Homometric pairs, by number m of unmatched triples (note 20). Usage: ./long_middle w max_period [cells of the middle, 22]
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long ull;
static ull rnd(ull x){x+=0x9e3779b97f4a7c15ull;x=(x^x>>30)*0xbf58476d1ce4e5b9ull;x=(x^x>>27)*0x94d049bb133111ebull;return x^x>>31;}
static ull rev(ull s,int N){ull r=0;for(int i=0;i<=N;i++)if(s>>i&1)r|=1ull<<(N-i);return r;}
static int mm(ull A,ull B,int N){static int T[64][64];memset(T,0,sizeof T);for(int s=0;s<2;s++){ull X=s?B:A;vector<int>p;for(int i=0;i<=N;i++)if(X>>i&1)p.push_back(i);int n=p.size();for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){int a=p[j]-p[i],b=p[k]-p[j];if(a>b)swap(a,b);T[a][b]+=s?-1:1;}}int m=0;for(auto&r:T)for(int v:r)if(v>0)m+=v;return m;}
int main(int c,char**v){int w=atoi(v[1]),pmax=atoi(v[2]),L0=c>3?atoi(v[3]):22;map<string,map<int,int>> res;ull Z[64];for(int i=0;i<64;i++)Z[i]=rnd(i+77);
 for(int p=1;p<=pmax;p++){int L=L0;int N=2*w+L-1;set<ull> all;for(int pat=1;pat<1<<p;pat++){bool prim=true;for(int d=1;d<p;d++)if(p%d==0){bool e=true;for(int i=0;i<p;i++)e&=(pat>>i&1)==(pat>>((i+d)%p)&1);if(e)prim=false;}if(!prim)continue;ull mid=0;for(int i=0;i<L;i++)if(pat>>(i%p)&1)mid|=1ull<<(w+i);
   for(ull a=0;a<1ull<<(w-1);a++)for(ull b=0;b<1ull<<(w-1);b++){ull s=1|a<<1|mid|b<<(w+L)|1ull<<N;all.insert(min(s,rev(s,N)));}}
  vector<pair<ull,ull>> H;for(ull s:all){ull h=0;for(int d=1;d<=N;d++)h+=Z[d]*__builtin_popcountll(s&s>>d);H.push_back({h,s});}sort(H.begin(),H.end());map<int,int> cnt;map<int,pair<ull,ull>> ex;
  for(size_t i=0;i<H.size();){size_t j=i;while(j<H.size()&&H[j].first==H[i].first)j++;for(size_t x=i;x<j;x++)for(size_t y=x+1;y<j;y++){int m=mm(H[x].second,H[y].second,N);cnt[m]++;ex[m]={H[x].second,H[y].second};if(p==1){fprintf(stderr,"%d ",m);for(ull t:{H[x].second,H[y].second}){for(int i=0;i<=N;i++)fputc(t>>i&1?'1':'0',stderr);fputc(' ',stderr);}fputc('\n',stderr);}}i=j;}
  printf("period %d, sets %zu, pairs by m (smallest):",p,H.size());int k=0;for(auto&x:cnt){if(k++<9)printf(" %d:%d",x.first,x.second);}puts("");k=0;for(auto&x:ex){if(k++>=3)break;printf("   m=%d",x.first);for(ull s:{x.second.first,x.second.second}){printf("  ");for(int i=0;i<=N;i++)putchar(s>>i&1?'#':'.');}puts("");}fflush(stdout);}}
