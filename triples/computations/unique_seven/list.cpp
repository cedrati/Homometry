// List of all configurations of m unmatched triples per side that satisfy the equality of the sides and the parity rule, m <= 7.
// Same method as ../independent_check/families/g6.cpp, with two changes:
// 1. a branch is dropped when two sides are equal in the whole cone and exchanging them gives a matching with a smaller invariant:
//    every point of the cone is then also found from that smaller matching. A point is never lost: start from its smallest matching.
// 2. the work can be cut in parts: part k of n takes one matching out of n.
// Step 1: matchings of the sides up to symmetry (bipartite graph with three edges at each vertex, and the choice of the longest side).
// Step 2: for each matching, the exact cone (extreme rays), then the parity rule. All rejections use integers; an overflow stops the program.
// usage: ./list m output [part parts]      reads graphs<m>.txt, or computes it (slow for m = 7)
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <functional>
#include <numeric>
#include <set>
#include <vector>
#if defined(__AVX2__) && !defined(PORTABLE)
#include <immintrin.h>
#define FAST 1
#endif
using namespace std; typedef long long ll; typedef unsigned u32;
int m,T,E,NF; u32 ALL;
const int MAXR=4096;
struct Cone{ int R,d; alignas(32) int x[21][MAXR]; u32 s[MAXR]; };
#define DIE(s) do{fprintf(stderr,"ABORT %s\n",s);exit(1);}while(0)
static inline ll g_(ll a,ll b){ while(b){ll t=a%b;a=b;b=t;} return a<0?-a:a; }
// cut C by f=0 ; returns false if no strictly positive point is left
bool cut(const Cone&C,const int*f,Cone&O){
  static int P[MAXR],N[MAXR]; int np=0,nn=0,R=C.R,k=0; 
  for(int r=0;r<R;r++){ if(f[r]>0)P[np++]=r; else if(f[r]<0)N[nn++]=r; else { for(int e=0;e<E;e++)O.x[e][k]=C.x[e][r]; O.s[k++]=C.s[r]; } }
  if(!np&&!nn){ O.R=k; O.d=C.d; return true; }
  if(!np||!nn){ O.R=k; O.d=2; u32 S=0; for(int i=0;i<k;i++)S|=O.s[i]; return S==ALL; } // face: d=2 is a safe lower bound
  for(int i=0;i<np;i++)for(int j=0;j<nn;j++){ int u=P[i],v=N[j]; u32 U=C.s[u]|C.s[v]; if(E-__builtin_popcount(U)<C.d-2)continue;
    bool ok=true; int c=0;
#ifdef FAST
    __m256i nu=_mm256_set1_epi32(~U),z=_mm256_setzero_si256(); 
    for(int w=0;w<R;w+=8){ __m256i q=_mm256_cmpeq_epi32(_mm256_and_si256(_mm256_loadu_si256((__m256i*)(C.s+w)),nu),z); int mk=_mm256_movemask_ps(_mm256_castsi256_ps(q)); if(R-w<8)mk&=(1<<(R-w))-1; c+=__builtin_popcount(mk); if(c>2){ok=false;break;} }
#else
    for(int w=0;w<R;w++)if(!(C.s[w]&~U)&&++c>2){ok=false;break;}
#endif
    if(!ok)continue; if(k>=MAXR-8)DIE("MAXR");
    ll a=f[u],b=-(ll)f[v]; ll t=g_(a,b);a/=t;b/=t; ll y[21],g=0; for(int e=0;e<E;e++){ y[e]=a*C.x[e][v]+b*C.x[e][u]; if(y[e]&&g!=1) g=g_(g,y[e]); }
    for(int e=0;e<E;e++){ ll q=y[e]/g; if(q>(1<<28))DIE("overflow"); O.x[e][k]=(int)q; } O.s[k++]=U; }
  O.R=k; O.d=max(2,C.d-1); u32 S=0; for(int i=0;i<k;i++)S|=O.s[i]; return S==ALL; }
int ps[14],qs[14],hs[14]; // edges at each vertex
int EA[21],EB[21]; // ends of each edge (A vertex, B vertex)
typedef unsigned long long U; static inline U mx_(U x){ x^=x>>30; x*=0xbf58476d1ce4e5b9ULL; x^=x>>27; x*=0x94d049bb133111ebULL; return x^(x>>31); }
// isomorphism invariant of a matching: colours refined along the edges. Edge e joins A slot (EA[e]) and B slot of edge pb[e].
static U invariant(const int*pb){ // pb[e]: which edge index gives the B end of A slot e
  static thread_local int role[21]; int inv[21]; for(int e=0;e<E;e++)inv[pb[e]]=e;
  // role at A end: hs of EA; role at B end: hs of EB
  U c[14],d[14]; for(int v=0;v<T;v++)c[v]=1;
  for(int it=0;it<5;it++){ for(int v=0;v<T;v++){ int es[3]={hs[v],ps[v],qs[v]}; U h[3]; for(int k=0;k<3;k++){ int e=es[k]; int w,sl; if(v<m){ sl=pb[e]; w=EB[sl]; } else { sl=inv[e]; w=EA[sl]; } h[k]=mx_(c[w]*2+(hs[w]==sl)); } 
      d[v]=mx_(c[v]*3+mx_(h[0]+0x9e37)+ (h[1]+h[2])*0x9e3779b97f4a7c15ULL + mx_(h[1])*mx_(h[2])); } memcpy(c,d,sizeof c); }
  U a=0,b=0; for(int v=0;v<m;v++)a+=mx_(c[v]); for(int v=m;v<T;v++)b+=mx_(c[v]); return mx_(a+b)^mx_(a*b+1); }
U I0; U IC[21][21]; bool IK[21][21]; ll dupk=0; int NODUP=0;
static bool dup(const Cone&C){ int R=C.R; for(int e=0;e<E;e++)for(int f=e+1;f<E;f++){ if(EA[e]==EA[f]||EB[e]==EB[f])continue; if(IK[e][f]&&IC[e][f]>=I0)continue; if(memcmp(C.x[e],C.x[f],4*R))continue;
    if(!IK[e][f]){ int pb[21]; for(int g=0;g<E;g++)pb[g]=g; pb[e]=f; pb[f]=e; IC[e][f]=invariant(pb); IK[e][f]=true; } if(IC[e][f]<I0)return true; } return false; }
bool common(const Cone&C){ for(int i=0;i<m;i++)for(int j=m;j<T;j++){ int a=ps[i],b=qs[i],c=ps[j],d=qs[j]; bool x=true,y=true;
    for(int r=0;r<C.R&&(x||y);r++){ int A=C.x[a][r],B=C.x[b][r],c1=C.x[c][r],d1=C.x[d][r]; if(A!=c1||B!=d1)x=false; if(A!=d1||B!=c1)y=false; } if(x||y)return true; } return false; }
struct NG{int i,j,s;}; NG ng[4000]; int nng=0;
ll nodes=0,leaves=0,dead=0,ngk=0,comk=0,dcount[40]; FILE*fo; Cone*st; int EST=0;
void leaf(const Cone&C){ leaves++; fprintf(fo,"%d",C.R); for(int r=0;r<C.R;r++){ for(int t=0;t<T;t++)fprintf(fo," %d %d",C.x[ps[t]][r],C.x[qs[t]][r]); fprintf(fo," |"); } fprintf(fo,"\n"); fflush(fo); }
struct alignas(32) Rows{ int f[42][MAXR]; }; Rows*rw;
// sign summary of f_i - s f_j over rays: 1 pos,2 neg
static inline int feas(const Cone&C,const int*a,const int*b,int s){ int R=C.R; int hp=0,hn=0; u32 zs=0;
#ifdef FAST
  for(int w=0;w<R;w+=8){ __m256i x=_mm256_load_si256((__m256i*)(a+w)),y= b?_mm256_load_si256((__m256i*)(b+w)):_mm256_setzero_si256(); if(s<0)y=_mm256_sub_epi32(_mm256_setzero_si256(),y);
    int mk=R-w<8?(1<<(R-w))-1:255; int p=_mm256_movemask_ps(_mm256_castsi256_ps(_mm256_cmpgt_epi32(x,y)))&mk, n=_mm256_movemask_ps(_mm256_castsi256_ps(_mm256_cmpgt_epi32(y,x)))&mk;
    hp|=p; hn|=n; if(hp&&hn) return 1; int zz=mk&~(p|n); while(zz){int q=__builtin_ctz(zz);zz&=zz-1;zs|=C.s[w+q];} }
#else
  for(int w=0;w<R;w++){ int y=b?s*b[w]:0; if(a[w]>y)hp=1; else if(a[w]<y)hn=1; else zs|=C.s[w]; if(hp&&hn)return 1; }
#endif
  return zs==ALL; }
void dfs(int dep){ Cone&C=st[dep]; nodes++; dcount[dep]++; int R=C.R; auto&F=rw[dep].f; int R8=(R+7)&~7;
  if(common(C)){comk++;return;} if(!NODUP&&dup(C)){dupk++;return;}
  int flip[42]; bool zero[42]; unsigned h[42];
  for(int t=0;t<T;t++){ const int*p=C.x[ps[t]],*q=C.x[qs[t]]; int*a=F[3*t],*b=F[3*t+1],*c=F[3*t+2]; for(int r=0;r<R8;r++){ a[r]=2*p[r]+q[r]; b[r]=p[r]+2*q[r]; c[r]=p[r]-q[r]; } }
  for(int k=0;k<nng;k++){ const int*a=F[ng[k].i]; bool id=true; if(ng[k].j<0){ for(int r=0;r<R;r++)if(a[r]){id=false;break;} } else { const int*b=F[ng[k].j]; int s=ng[k].s; for(int r=0;r<R;r++)if(a[r]!=s*b[r]){id=false;break;} } if(id){ngk++;return;} }
  for(int i=0;i<NF;i++){ flip[i]=1; zero[i]=false; if(i%3==2){ int r=0; while(r<R&&!F[i][r])r++; if(r==R)zero[i]=true; else if(F[i][r]<0){ flip[i]=-1; for(int k=0;k<R8;k++)F[i][k]=-F[i][k]; } } unsigned z=0; for(int r=0;r<R;r++)z=z*1000003u+F[i][r]; h[i]=z; }
  int cls[42],rep[42],sz[42]; bool allD[42]; int nc=0;
  for(int i=0;i<NF;i++){ if(zero[i]){cls[i]=-1;continue;} int c=0; for(;c<nc;c++) if(h[rep[c]]==h[i]&&!memcmp(F[rep[c]],F[i],4*R))break; if(c==nc){rep[nc]=i;sz[nc]=0;allD[nc]=true;nc++;} cls[i]=c; sz[c]++; if(i%3!=2)allD[c]=false; }
  int od[42],no=0; for(int c=0;c<nc;c++)if(sz[c]&1)od[no++]=c;
  if(!no){ leaf(C); return; }
  if(R==1){dead++;return;}
  static thread_local unsigned char bad[42][42]; static unsigned char zb[42]; for(int a=0;a<nc;a++){memset(bad[a],0,nc);zb[a]=0;}
  for(int k=0;k<nng;k++){ int a=cls[ng[k].i]; if(ng[k].j<0){ if(a>=0)zb[a]=1; continue; } int b=cls[ng[k].j]; if(a<0||b<0)continue; int s=ng[k].s*flip[ng[k].i]*flip[ng[k].j]; int bt=s>0?1:2; bad[a][b]|=bt; bad[b][a]|=bt; }
  bool mx[42]; for(int i=0;i<no;i++){ int c=od[i]; mx[i]=false; if(allD[c]) for(int r=0;r<R;r++)if(F[rep[c]][r]<0){mx[i]=true;break;} }
  unsigned char ed[42][42]; int dg[42]; unsigned char zf[42];
  for(int i=0;i<no;i++){ dg[i]=0; zf[i]=0; }
  for(int i=0;i<no;i++){ int a=od[i]; if(allD[a]&&!zb[a]&&feas(C,F[rep[a]],0,1)){zf[i]=1;dg[i]++;}
    ed[i][i]=0; for(int j=i+1;j<no;j++){ int b=od[j]; int v=0; if(!(bad[a][b]&1)&&feas(C,F[rep[a]],F[rep[b]],1))v|=1; if((mx[i]||mx[j])&&!(bad[a][b]&2)&&feas(C,F[rep[a]],F[rep[b]],-1))v|=2; ed[i][j]=ed[j][i]=v; int c=(v&1)+(v>>1); dg[i]+=c; dg[j]+=c; }
    if(!dg[i]){dead++;return;} }
  int b=0; ll bv=-1; for(int i=0;i<no;i++) if(dg[i]<=dg[b]){ ll v=0; for(int r=0;r<R;r++)v+=F[rep[od[i]]][r]; if(dg[i]<dg[b]||v>bv){b=i;bv=v;} }
  int x=rep[od[b]]; int save=nng; alignas(32) int f[MAXR];
  int oj[80],os[80],nop=0; if(zf[b]){oj[nop]=-1;os[nop++]=1;} for(int j=0;j<no;j++){ if(ed[b][j]&1){oj[nop]=j;os[nop++]=1;} if(ed[b][j]&2){oj[nop]=j;os[nop++]=-1;} }
  for(int o=0;o<nop;o++){ const int*a=F[x]; int y=oj[o]<0?-1:rep[od[oj[o]]]; for(int r=0;r<R;r++)f[r]=a[r]-(y<0?0:os[o]*F[y][r]);
    if(cut(C,f,st[dep+1])) dfs(dep+1); else DIE("feas/cut mismatch");
    if(nng>=3990)DIE("ng"); ng[nng++]={x,y,y<0?1:os[o]*flip[x]*flip[y]}; }
  nng=save; }
// ---- step 1 ----
typedef vector<int> Mat; // m*m
Mat canon(const Mat&M){ Mat best; for(int tr=0;tr<2;tr++){ vector<int> pc(m); iota(pc.begin(),pc.end(),0); do{ vector<vector<int>> rows(m,vector<int>(m)); for(int i=0;i<m;i++)for(int j=0;j<m;j++)rows[i][j]=tr?M[pc[j]*m+i]:M[i*m+pc[j]]; sort(rows.rbegin(),rows.rend()); Mat K; for(auto&r:rows)K.insert(K.end(),r.begin(),r.end()); if(K>best)best=K; }while(next_permutation(pc.begin(),pc.end())); } return best; }
set<Mat> graphs; set<Mat> seen;
void gen(int i,Mat&M,vector<int>&cs,const vector<vector<int>>&rows,int from){ if(i==m){ graphs.insert(canon(M)); return; }
  for(int k=from;k<(int)rows.size();k++){ bool ok=true; for(int j=0;j<m;j++)if(cs[j]+rows[k][j]>3)ok=false; if(!ok)continue; 
    // light symmetry: a new column may only be opened after all the columns to its left are opened, with nonincreasing entries
    bool sy=true; for(int j=1;j<m;j++) if(cs[j]==0&&cs[j-1]==0&&rows[k][j]>rows[k][j-1])sy=false; if(!sy)continue;
    for(int j=0;j<m;j++){cs[j]+=rows[k][j];M[i*m+j]=rows[k][j];} gen(i+1,M,cs,rows,0); for(int j=0;j<m;j++)cs[j]-=rows[k][j]; } }
int main(int c,char**v){ if(c<3){puts("usage: ./list m output [part parts]");return 1;} m=atoi(v[1]); NODUP=getenv("NODUP")?1:0; T=2*m;E=3*m;NF=6*m;ALL=(1u<<E)-1; int g0=0,g1=1<<30; ll samp=c>4?atoll(v[4]):1; // number of parts
  ll seed=c>3?atoll(v[3]):0; fo=fopen(v[2],"w"); st=(Cone*)aligned_alloc(32,sizeof(Cone)*40); rw=(Rows*)aligned_alloc(32,sizeof(Rows)*40);
  vector<vector<int>> rows; { vector<int> r(m); function<void(int,int)> go=[&](int j,int l){ if(j==m){ if(!l)rows.push_back(r); return;} for(int a=min(l,2);a>=0;a--){r[j]=a;go(j+1,l-a);} }; go(0,3);} 
  { char fn[99]; sprintf(fn,"graphs%d.txt",m); FILE*f=fopen(fn,"r"); if(f){ int a; Mat M; while(fscanf(f,"%d",&a)==1){M.push_back(a); if((int)M.size()==m*m){graphs.insert(M);M.clear();}} fclose(f);} else { Mat M(m*m); vector<int> cs(m,0); 
      // rows sorted only up to isomorphism: canon() handles the rest
      gen(0,M,cs,rows,0); f=fopen(fn,"w"); for(auto&K:graphs){for(int a:K)fprintf(f,"%d ",a);fprintf(f,"\n");} fclose(f);} }
  fprintf(stderr,"graphs %zu\n",graphs.size()); int gi=-1; ll totrep=0,totpos=0; int NS=1; for(int i=0;i<T;i++)NS*=3; vector<int> pw(T); pw[0]=1; for(int i=1;i<T;i++)pw[i]=pw[i-1]*3; double burn=0;
  for(auto&M:graphs){ gi++; if(gi<g0||gi>=g1)continue; clock_t t0=clock(); ll n0=nodes,l0=leaves; // edges
    vector<int> ea,eb; vector<vector<int>> id(m,vector<int>(m,-1)); for(int i=0;i<m;i++)for(int j=0;j<m;j++)for(int k=0;k<M[i*m+j];k++){ if(!k)id[i][j]=ea.size(); ea.push_back(i);eb.push_back(m+j);} 
    vector<vector<int>> inc(T); for(int e=0;e<E;e++){inc[ea[e]].push_back(e);inc[eb[e]].push_back(e);} auto pos=[&](int w,int e){for(int k=0;k<3;k++)if(inc[w][k]==e)return k;DIE("pos");return -1;};
    // automorphisms -> action on (vertex,choice)
    vector<array<int,42>> G; vector<int> dbl; for(int e=0;e+1<E;e++)if(ea[e]==ea[e+1]&&eb[e]==eb[e+1])dbl.push_back(e);
    for(int tr=0;tr<2;tr++){ vector<int> pr(m); iota(pr.begin(),pr.end(),0); do{ // row i -> image vertex index pr[i] (on side tr)
        vector<int> pc(m,-1); vector<char> us(m,0); function<void(int)> rec=[&](int j){ if(j==m){ for(int sw=0;sw<(1<<dbl.size());sw++){ array<int,42> a; vector<int> im(E); for(int e=0;e<E;e++){ int i=ea[e],jj=eb[e]-m; int k=e-id[i][jj]; int bi=tr?id[pc[jj]][pr[i]]:id[pr[i]][pc[jj]]; im[e]=bi+k; }
                for(size_t q=0;q<dbl.size();q++)if(sw>>q&1)swap(im[dbl[q]],im[dbl[q]+1]);
                for(int w=0;w<T;w++){ int iw= w<m? (tr?m+pr[w]:pr[w]) : (tr?pc[w-m]:m+pc[w-m]); for(int k=0;k<3;k++)a[3*w+k]=pw[T-1-iw]*pos(iw,im[inc[w][k]]); } G.push_back(a);} return; }
            for(int y=0;y<m;y++)if(!us[y]){ bool ok=true; for(int i=0;i<m&&ok;i++) if(M[i*m+j]!=(tr?M[y*m+pr[i]]:M[pr[i]*m+y]))ok=false; if(!ok)continue; us[y]=1;pc[j]=y;rec(j+1);us[y]=0; } };
        rec(0); }while(next_permutation(pr.begin(),pr.end())); }
    vector<char> vis(NS,0); vector<Cone> S(T+1); S[0].R=E;S[0].d=E; for(int r=0;r<E;r++){for(int e=0;e<E;e++)S[0].x[e][r]=e==r;S[0].s[r]=1u<<r;} vector<int> last(T,-1); int okd=0; ll reps=0,posi=0,orbs=0; 
    int bad=T+1; // prefix length known infeasible
    for(int code=0;code<NS;code++){ if(vis[code])continue; int dg[14]; int q=code; for(int w=T-1;w>=0;w--){dg[w]=q%3;q/=3;} ll os=0; for(auto&a:G){ int im=0; for(int w=0;w<T;w++)im+=a[3*w+dg[w]]; if(!vis[im]){vis[im]=1;os++;} } if(!vis[code])DIE("group"); orbs+=os; reps++;
      int k=0; while(k<T&&last[k]==dg[k])k++; if(bad<=k)continue; bad=T+1; k=min(k,okd); for(int w=0;w<T;w++)last[w]=dg[w];
      alignas(32) int f[MAXR]; for(int w=0;w<T;w++){ hs[w]=inc[w][dg[w]]; ps[w]=inc[w][(dg[w]+1)%3]; qs[w]=inc[w][(dg[w]+2)%3]; }
      for(okd=k;okd<T;okd++){ Cone&A=S[okd]; for(int r=0;r<A.R;r++)f[r]=A.x[hs[okd]][r]-A.x[ps[okd]][r]-A.x[qs[okd]][r]; if(!cut(A,f,S[okd+1])){bad=okd+1;break;} }
      if(bad<=T)continue; if(common(S[T]))continue; posi++; if((totpos+posi)%samp!=seed)continue; 
      { for(int e=0;e<E;e++){EA[e]=ea[e];EB[e]=eb[e];} int pb[21]; for(int g=0;g<E;g++)pb[g]=g; I0=invariant(pb); memset(IK,0,sizeof IK); } const Cone&A=S[T]; st[0].R=A.R;st[0].d=A.d; for(int e=0;e<E;e++)memcpy(st[0].x[e],A.x[e],4*A.R); memcpy(st[0].s,A.s,4*A.R); nng=0; dfs(0); }
    if(orbs!=NS)DIE("orbits"); totrep+=reps; totpos+=posi; double dt=(clock()-t0)/(double)CLOCKS_PER_SEC; burn+=dt;
    fprintf(stderr,"graph %d done aut %zu reps %lld positive %lld nodes %lld leaves %lld t %.1f cum %.1f\n",gi,G.size(),reps,posi,nodes-n0,leaves-l0,dt,burn); }
  fprintf(stderr,"dup %lld ",dupk); fprintf(stderr,"DONE m=%d graphs[%d,%d) reps %lld positive %lld nodes %lld leaves %lld dead %lld ng %lld common %lld time %.1f samp %lld depth:",m,g0,g1,totrep,totpos,nodes,leaves,dead,ngk,comk,burn,samp); for(int i=0;i<20;i++)fprintf(stderr," %lld",dcount[i]); fprintf(stderr,"\n"); }
