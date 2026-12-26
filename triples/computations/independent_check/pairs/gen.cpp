// enumerate all homometric non-congruent pairs (A,B), min 0, diameter N<=NMAX
// output: N n m | A elems | B elems | A types | B types
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
  int NMAX=atoi(argv[1]);
  for(int N=2;N<=NMAX;N++){
    map<vector<int>,vector<uint32_t>> grp;
    for(uint32_t mid=0;mid<(1u<<(N-1));mid++){
      uint32_t S=1u|(mid<<1)|(1u<<N);
      uint32_t R=0; for(int i=0;i<=N;i++) if(S>>i&1) R|=1u<<(N-i);
      if(R<S) continue;
      vector<int> e; for(int i=0;i<=N;i++) if(S>>i&1) e.push_back(i);
      vector<int> d(N+1,0);
      for(size_t a=0;a<e.size();a++)for(size_t b=a+1;b<e.size();b++) d[e[b]-e[a]]++;
      d[0]=e.size();
      grp[d].push_back(S);
    }
    for(auto&kv:grp){ auto&v=kv.second; if(v.size()<2) continue;
      for(size_t x=0;x<v.size();x++)for(size_t y=x+1;y<v.size();y++){
        uint32_t SA=v[x],SB=v[y];
        auto el=[&](uint32_t S){vector<int> e; for(int i=0;i<=N;i++) if(S>>i&1) e.push_back(i); return e;};
        auto A=el(SA),B=el(SB);
        map<pair<int,int>,int> c;
        auto tri=[&](vector<int>&e,int sg){ for(size_t i=0;i<e.size();i++)for(size_t j=i+1;j<e.size();j++)for(size_t k=j+1;k<e.size();k++){int p=e[j]-e[i],q=e[k]-e[j]; if(p>q) swap(p,q); c[{p,q}]+=sg;}};
        tri(A,1);tri(B,-1);
        vector<pair<int,int>> ta,tb; for(auto&t:c){ for(int r=0;r<t.second;r++) ta.push_back(t.first); for(int r=0;r<-t.second;r++) tb.push_back(t.first);}
        printf("%d %zu %zu |",N,A.size(),ta.size());
        for(int a:A)printf(" %d",a); printf(" |"); for(int b:B)printf(" %d",b); printf(" |");
        for(auto&t:ta)printf(" %d %d",t.first,t.second); printf(" |"); for(auto&t:tb)printf(" %d %d",t.first,t.second); printf("\n");
      }}
  }
}
