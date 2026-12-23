// Attempt for 6 unmatched triples: pairs (A,B) in [0,N] built from the two ends, dropped as soon as more than M triples are certain.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; static int N,M; static char a[2][256]; static ll nodes,sol; static map<pair<int,int>,ll> H; static ll lev[256];
struct Info{int plus,minus;}; static int sideCnt[256];
static bool sumpos(int j){ for(int t=0;t<2;t++) for(int i=1;i<j;i++) if(a[t][i]&&a[t][N-(j-i)]) return true; return false; }
static void fin(){ // full check
  static int T[256][256]; int n=0,k=0; for(int x=0;x<=N;x++){n+=a[0][x];k+=a[1][x];} if(n!=k) return;
  for(int u=1;u<=N;u++){int d=0;for(int x=0;x+u<=N;x++)d+=a[0][x]*a[0][x+u]-a[1][x]*a[1][x+u];if(d)return;}
  int p=0,q=0; for(int u=2;u<=N;u++)for(int v=1;2*v<=u;v++){int e=0;for(int t=0;t<2;t++)for(int x=0;x+u<=N;x++)if(a[t][x]&&a[t][x+u])e+=(t?-1:1)*(a[t][x+v]+(2*v<u?a[t][x+u-v]:0));if(e>0)p+=e;else q-=e;if(p>M||q>M)return;}
  if(!p) return; sol++; H[{n,p}]++; if(n>=10&&p<=6&&H[{n,p}]<=2){printf("N=%d n=%d m=%d A=",N,n,p);for(int x=0;x<=N;x++)if(a[0][x])printf("%d ",x);printf("B=");for(int x=0;x<=N;x++)if(a[1][x])printf("%d ",x);puts("");fflush(stdout);} }
static void rec(int K,int p,int q,int unexp,bool sA,bool sB,bool eq){ nodes++; lev[K]++;
  if(2*K>=N-0||2*(K+1)>N){ fin(); return; }
  int k=K+1; bool mid=2*k==N; bool can=sumpos(k);
  for(int w=0;w<16;w++){ int A0=w&1,A1=w>>1&1,B0=w>>2&1,B1=w>>3&1; if(mid&&(A0!=A1||B0!=B1)) continue;
    if(A0+A1!=B0+B1&&0) continue; if(sA&&A0<A1) continue; if(sB&&B0<B1) continue; // mirror images
    int wa=A0*2+A1,wb=B0*2+B1; if(eq&&wa<wb) continue; // exchange of A and B
    a[0][k]=A0;a[0][N-k]=A1;a[1][k]=B0;a[1][N-k]=B1;
    // distance N-k
    int d=0; for(int c=0;c<=k;c++) d+=a[0][c]*a[0][c+N-k]-a[1][c]*a[1][c+N-k]; if(d) continue;
    int P=p,Q=q; for(int v=1;v<=k;v++){int i=k-v,u=N-i; if(2*v>u) break; int e=0; for(int t=0;t<2;t++)for(int c=0;c<=i;c++)if(a[t][c]&&a[t][c+u])e+=(t?-1:1)*(a[t][c+v]+(2*v<u?a[t][c+u-v]:0)); if(e>0)P+=e;else Q-=e;}
    if(P>M||Q>M) continue; int U=unexp; if((A0|A1|B0|B1)&&!can){ U++; if(U>3*M) continue; }
    rec(k,P,Q,U,sA&&A0==A1,sB&&B0==B1,eq&&wa==wb); }
  a[0][k]=a[0][N-k]=a[1][k]=a[1][N-k]=0; }
int main(int c,char**v){M=atoi(v[1]);for(N=atoi(v[2]);N<=atoi(v[3]);N++){memset(a,0,sizeof a);a[0][0]=a[0][N]=a[1][0]=a[1][N]=1;nodes=sol=0;H.clear();auto t=clock();rec(0,0,0,0,true,true,true);
  printf("N=%d nodes %lld %.1fs :",N,nodes,(clock()-t)/1e6);for(auto&x:H)printf(" n%d,m%d:%lld",x.first.first,x.first.second,x.second);puts("");fflush(stdout);}}
