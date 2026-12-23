// Exhaustive search: all homometric, non-congruent pairs of integer sets of diameter N.
// Usage: ./extend N [passes]      Build: g++ -O3 -march=native -pthread extend.cpp -o extend
// Homometric sets always share the same hash, so no pair can be missed.
// Every candidate pair is then checked exactly (all distance counts), and the triples are compared exactly.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <thread>
#include <mutex>
typedef uint64_t U;
static int N; static U Z[64]; static std::mutex mu;
static long scaleT,scaleBad; static long Hi[64][65], pairsT, falseT, setsT; static int best[64]; static long cnt[64]; static U bs[64][2];
static inline U rev(U s){ s=__builtin_bswap64(s); s=(s>>4&0x0f0f0f0f0f0f0f0fULL)|(s&0x0f0f0f0f0f0f0f0fULL)<<4;
  s=(s>>2&0x3333333333333333ULL)|(s&0x3333333333333333ULL)<<2; s=(s>>1&0x5555555555555555ULL)|(s&0x5555555555555555ULL)<<1; return s>>(63-N);}
static inline U hashf(U s){ U h=0; for(int d=1;d<N;d++) h+=Z[d]*(U)__builtin_popcountll(s&(s>>d)); return h*0x9E3779B97F4A7C15ULL; }
static bool same(U a,U b){ for(int d=1;d<=N;d++) if(__builtin_popcountll(a&(a>>d))!=__builtin_popcountll(b&(b>>d))) return false; return true; }
static void tri(U s,int g,short T[64][64]){ int e[64],m=0; for(int i=0;i<=N;i++) if(s>>i&1) e[m++]=i;
  for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++){int p=e[j]-e[i],q=e[k]-e[j]; if(p>q) std::swap(p,q); T[p][q]+=g;} }
static void work(int id,int nt,int passes){
  const U total=1ULL<<(N-1); const int sb=N-1, kb=64-sb;              // key: kb hash bits, then the set
  std::vector<U> a,b; a.reserve(total/2/passes*21/20+1000000);
  for(int P=id;P<passes;P+=nt){
    a.clear();
    for(U t=0;t<total;t++){ U s=1|t<<1|1ULL<<N; if(rev(s)<s) continue; U h=hashf(s);
      if((int)(((unsigned __int128)h*passes)>>64)!=P) continue; U k=h*0xD6E8FEB86659FD93ULL; a.push_back((k>>sb)<<sb|t); }
    size_t n=a.size(); b.resize(n); const int B=12; std::vector<size_t> c((1<<B)+1,0);
    for(U x:a) c[(x>>(64-B))+1]++; for(int i=0;i<1<<B;i++) c[i+1]+=c[i]; { auto p=c; for(U x:a) b[p[x>>(64-B)]++]=x; }
    long pr=0,fa=0; static thread_local short T[64][64];
    for(int i=0;i<1<<B;i++){ auto lo=b.begin()+c[i],hi=b.begin()+c[i+1]; std::sort(lo,hi);
      for(auto x=lo;x<hi;){ auto y=x+1; while(y<hi&&(*y>>sb)==(*x>>sb)) y++;
        if(y-x>1) for(auto p=x;p<y;p++)for(auto q=p+1;q<y;q++){ U M=total-1,A=1|(*p&M)<<1|1ULL<<N,C=1|(*q&M)<<1|1ULL<<N;
          if(!same(A,C)){fa++;continue;} pr++; memset(T,0,sizeof T); tri(A,1,T); tri(C,-1,T); int m=0;
          for(int u=0;u<=N;u++)for(int w=u;w<=N;w++) if(T[u][w]>0) m+=T[u][w];
          int gs=0; for(int u=0;u<=N;u++)for(int w=u;w<=N;w++) if(T[u][w]) { gs=std::__gcd(gs,u); gs=std::__gcd(gs,w); }
          int gA=0; for(int i=1;i<=N;i++) if(A>>i&1) gA=std::__gcd(gA,i);
          int k=__builtin_popcountll(A); std::lock_guard<std::mutex> g(mu);
          if(gs>1){ scaleT++; if(gA%gs) { scaleBad++; if(scaleBad<4){ printf("  SCALE COUNTEREXAMPLE g=%d ",gs); for(int i=0;i<=N;i++) putchar(A>>i&1?'1':'0'); putchar(' '); for(int i=0;i<=N;i++) putchar(C>>i&1?'1':'0'); puts(""); } } } Hi[k][m>64?64:m]++;
          if(m<best[k]){best[k]=m;cnt[k]=0;bs[k][0]=A;bs[k][1]=C;} if(m==best[k])cnt[k]++; }
        x=y; } }
    std::lock_guard<std::mutex> g(mu); pairsT+=pr; falseT+=fa; setsT+=n;
  } }
int main(int c,char**v){ N=atoi(v[1]); int passes=c>2?atoi(v[2]):2; U x=0x2545F4914F6CDD1DULL; for(int i=0;i<64;i++){x^=x<<13;x^=x>>7;x^=x<<17;Z[i]=x|1;best[i]=1<<30;}
  std::vector<std::thread> t; for(int i=0;i<2;i++) t.emplace_back(work,i,2,passes); for(auto&z:t) z.join();
  printf("N=%d sets %ld pairs %ld hash collisions discarded %ld | scale: pairs with g>1 %ld, counterexamples %ld\n",N,setsT,pairsT,falseT,scaleT,scaleBad);
  printf("  smallest m by size:"); for(int k=0;k<64;k++) if(best[k]<1<<30) printf(" n%d:%d(x%ld)",k,best[k],cnt[k]); puts("");
  for(int g=0;g<2;g++){ printf("  n%s10:",g?">=":"<"); for(int m=0;m<13;m++){ long z=0; for(int k=g?10:0;k<(g?64:10);k++) z+=Hi[k][m]; printf(" m%d:%ld",m,z);} puts(""); }
  for(int k=10;k<64;k++) if(best[k]<=7){ printf("  n%d m%d ",k,best[k]); for(int z=0;z<2;z++){ for(int i=0;i<=N;i++) putchar(bs[k][z]>>i&1?'1':'0'); putchar(' ');} puts(""); }
}
