// For an isolated configuration of unmatched triples (primitive), list every pair (A,B) in [0,N], N = largest side,
// homometric, with exactly these unmatched triples. By the scale lemma this covers all multiples of the configuration.
// Search from the two ends inwards. Every slice identity whose terms are all known is checked; the full pair is checked at the end.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<pair<int,int>> V;
static int N; static int a[2][128]; static map<pair<int,int>,int> G; static ll nodes,sol; static map<int,int> bysize; static int F[128][256];
static bool known(int x,int j){ return x<0||x>N||x<=j||x>=N-j; }
static int at(int s,int x){ return x<0||x>N?0:a[s][x]; }
static int g(int p,int q){ if(p<=0||q<=0) return 0; if(p>q) swap(p,q); auto it=G.find({p,q}); int r=it==G.end()?0:it->second; return p==q?2*r:r; }
static int want(int u,int v){ if(v==0||v==u) return 0; if(v>0&&v<u) return g(v,u-v); if(v>u) return g(u,v-u); return g(-v,u); }
static bool check(int j){ // all slices u=N-i, i<=j, all v, when every term is known
  for(int i=0;i<=j;i++){ int u=N-i; if(u<=0) continue;
    for(int v=-N;v<=2*N;v++){ int s=0; bool ok=true;
      for(int c=0;c<=i&&ok;c++) for(int t=0;t<2&&ok;t++){ if(!at(t,c)||!at(t,c+u)) continue; if(!known(c+v,j)||!known(c+u-v,j)){ok=false;break;} s+=(t?-1:1)*(at(t,c+v)+at(t,c+u-v)); }
      if(ok&&s!=want(u,v)) return false; } }
  return true; }
static bool cong(){ bool e=true,m=true; for(int x=0;x<=N;x++){ e&=a[0][x]==a[1][x]; m&=a[0][x]==a[1][N-x]; } return e||m; }
static void rec(int j){ nodes++; if(2*j>=N+0){ // everything placed
    if(!check(N)) return; if(cong()) return; int n=0,k=0; for(int x=0;x<=N;x++){n+=a[0][x];k+=a[1][x];} if(n!=k) return; sol++; bysize[n]++;
    if(sol<=2||n>=10){ printf("    n=%d A=",n); for(int x=0;x<=N;x++) if(a[0][x]) printf("%d ",x); printf("B="); for(int x=0;x<=N;x++) if(a[1][x]) printf("%d ",x); puts(""); } return; }
  int k=j+1; bool mid=2*k==N; if(2*k>N){ rec(k); return; }
  for(int b=0;b<16;b++){ int p=b&1,q=b>>1&1,r=b>>2&1,s=b>>3&1; if(mid&&(p!=q||r!=s)) continue;
    a[0][k]=p;a[0][N-k]=q;a[1][k]=r;a[1][N-k]=s; if(check(k)) rec(k); }
  a[0][k]=a[0][N-k]=a[1][k]=a[1][N-k]=0; }
int main(){ string l; int id=0; while(getline(cin,l)){ G.clear(); int side=1; N=0; size_t i=0; int cnt=0;
    while(i<l.size()){ if(l[i]=='|') side=-1; if(l[i]=='('){ int p,q; sscanf(l.c_str()+i,"(%d,%d)",&p,&q); if(p>q) swap(p,q); G[{p,q}]+=side; N=max(N,p+q); cnt++; } i++; }
    memset(a,0,sizeof a); for(int t=0;t<2;t++) a[t][0]=a[t][N]=1; nodes=sol=0; bysize.clear();
    printf("%2d m=%d N=%d %s\n",++id,cnt/2,N,l.c_str()); if(check(0)) rec(0);
    printf("    nodes %lld pairs %lld sizes:",nodes,sol); for(auto&x:bysize) printf(" n=%d(x%d)",x.first,x.second); puts(""); fflush(stdout); } }
