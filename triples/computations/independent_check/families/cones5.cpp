// cones5: exact enumeration of the F1/F2 configuration cones (written from scratch).
//
// Variables: 2m types t (A: t<m, B: t>=m), coordinates a_t=x[2t], b_t=x[2t+1].
// Chamber (pure symmetry breaking, every configuration has an image inside):
//   a_t >= b_t >= 0                      (order p/q inside a type)
//   h_A0>=h_A1>=...>=h_A(m-1), same for B (order of the types), h=a+b
//   a_A0 >= a_B0                         (exchange A/B; see report)
//   sum_A h = sum_B h                    (a consequence of F1, valid everywhere)
// Search state: the current cone C, kept exactly as its extreme rays.  Items are the
// 6m sides (a,b,h of each type) and the 6m parity forms (2a+b,a+2b,a-b).  Items that
// are identically equal on C form classes.  F1 holds on C iff every side class has as
// many A items as B items; F2 holds iff every non-zero parity class has even size.
// Branching (MRV): an unbalanced class K must, in the final cone, be merged with
// some class of opposite excess (sides) / some other odd class or zero (parity, zero
// only if K has only a-b forms).  Option i of K carries the no-goods "K never becomes
// identical to option j" for j<i (search follows the first option satisfied by a
// generic point of the target cone, so nothing is lost and no cone is found twice).
// Feasibility of a merge f=0: exists x in C with f(x)=0 and all coordinates >0 —
// decided exactly from the signs of f on the rays.
#include <bits/stdc++.h>
#include <x86intrin.h>
using namespace std;
typedef long long ll; typedef __int128 LL; typedef unsigned long long u64;

int m, n, T, NI; unsigned ALL;
struct Ray { ll x[24]; u64 tight; unsigned supp; };
struct Cone { vector<Ray> R; int d; };

static ll gcdll(ll a, ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ll t=a%b;a=b;b=t;} return a; }
static inline void normRay(Ray&r){ ll g=0; for(int i=0;i<n;i++) g=gcdll(g,r.x[i]); if(g>1) for(int i=0;i<n;i++) r.x[i]/=g;
  r.supp=0; for(int i=0;i<n;i++) if(r.x[i]) r.supp|=(1u<<i); }

int rankRays(const vector<Ray>&C, const vector<int>&idx){ // rank mod p  (<= rank over Q)
  const ll P=2147483629LL; int R=idx.size(); vector<vector<ll>> M(R, vector<ll>(n));
  for(int i=0;i<R;i++) for(int j=0;j<n;j++){ ll v=C[idx[i]].x[j]%P; if(v<0)v+=P; M[i][j]=v; }
  int rk=0; for(int c=0;c<n&&rk<R;c++){ int piv=-1; for(int i=rk;i<R;i++) if(M[i][c]){piv=i;break;} if(piv<0)continue; swap(M[piv],M[rk]);
    ll inv=1,b=M[rk][c],e=P-2; while(e){ if(e&1) inv=inv*b%P; b=b*b%P; e>>=1; }
    for(int i=0;i<R;i++) if(i!=rk && M[i][c]){ ll f=M[i][c]*inv%P; for(int j=c;j<n;j++){ M[i][j]=(M[i][j]-f*M[rk][j])%P; if(M[i][j]<0)M[i][j]+=P; } }
    rk++; }
  return rk; }

long long ddSteps=0;
// cut by f=0 (isEq) or f>=0 (bit = index of the new inequality); fv = values of f on rays
unsigned long long ddCyc=0, rayHist[8];
struct TScope{ unsigned long long t; TScope(){t=__rdtsc();} ~TScope(){ ddCyc+=__rdtsc()-t; } };
Cone ddstep(const Cone&C, const vector<ll>&fv, bool isEq, int bit){
  ddSteps++; TScope ts_;
  int R=C.R.size(); vector<int> P,N,Z;
  for(int i=0;i<R;i++){ if(fv[i]>0)P.push_back(i); else if(fv[i]<0)N.push_back(i); else Z.push_back(i); }
  Cone out;
  if(isEq){ if(P.empty()&&N.empty()) return C;
    if(P.empty()||N.empty()){ for(int i:Z) out.R.push_back(C.R[i]); out.d = Z.empty()?0:rankRays(C.R,Z); return out; } }
  else { if(N.empty()) return C; }
  u64 nb = (bit>=0)? (1ULL<<bit) : 0;
  for(int i:Z){ out.R.push_back(C.R[i]); out.R.back().tight|=nb; }
  if(!isEq) for(int i:P) out.R.push_back(C.R[i]);
  int d=C.d;
  if(!P.empty() && !N.empty()){
    for(int u:P) for(int v:N){ u64 Zm=C.R[u].tight&C.R[v].tight; if(__builtin_popcountll(Zm)<d-2) continue;
      bool adj=true; for(int w=0;w<R;w++){ if(w==u||w==v) continue; if((Zm & ~C.R[w].tight)==0){adj=false;break;} }
      if(!adj) continue; Ray r; ll a=fv[u], b=-fv[v];
      for(int i=0;i<n;i++){ LL s=(LL)a*C.R[v].x[i]+(LL)b*C.R[u].x[i]; if(s>(LL)(LLONG_MAX/4)||s<-(LL)(LLONG_MAX/4)){fprintf(stderr,"overflow\n");exit(1);} r.x[i]=(ll)s; }
      normRay(r); r.tight=Zm|nb; out.R.push_back(r); }
  }
  out.d = isEq ? d-1 : d;
  return out; }

// ---------- items ----------
// item it: type itype, value = ca*a + cb*b
vector<int> itype, ica, icb, iside;   // iside: +1 A side, -1 B side, 0 parity
inline ll ival(const Ray&r,int it){ int t=itype[it]; return ica[it]*r.x[2*t]+icb[it]*r.x[2*t+1]; }
vector<ll> dense(int it){ vector<ll> f(n,0); int t=itype[it]; f[2*t]+=ica[it]; f[2*t+1]+=icb[it]; return f; }

Cone baseW(u64 &dummy){ Cone C; for(int t=0;t<T;t++){ Ray r; memset(r.x,0,sizeof r.x); r.x[2*t]=1; Ray s; memset(s.x,0,sizeof s.x); s.x[2*t]=1; s.x[2*t+1]=1;
    // inequality bits: t -> b_t>=0 ; T+t -> a_t-b_t>=0
    r.tight=0; s.tight=0; for(int u=0;u<T;u++){ if(u!=t){ r.tight|=(1ULL<<u)|(1ULL<<(T+u)); s.tight|=(1ULL<<u)|(1ULL<<(T+u)); } }
    r.tight|=(1ULL<<t); s.tight|=(1ULL<<(T+t)); normRay(r); normRay(s); C.R.push_back(r); C.R.push_back(s); }
  C.d=2*T; (void)dummy; return C; }

bool positive(const Cone&C){ unsigned S=0; for(auto&r:C.R) S|=r.supp; return S==ALL; }
bool commonType(const Cone&C){ for(int i=0;i<m;i++) for(int j=m;j<T;j++){ bool all=true; for(auto&r:C.R) if(r.x[2*i]!=r.x[2*j]||r.x[2*i+1]!=r.x[2*j+1]){all=false;break;} if(all) return true; } return false; }

long long prunedLazy=0; long long nodes=0, leaves=0, prunedCommon=0, prunedNogood=0, deadEnds=0, prunedMatch=0, prunedFlow=0, propKill=0;
set<vector<ll>> leafSet; FILE* fout; double t0; long long NODELIM=0;
long long statD[64][2][10]; unsigned long long tsc0;

// ---------- Edmonds blossom maximum matching ----------
struct Blossom { int V; vector<vector<int>> g; vector<int> match,p,base,q; vector<char> used,bl;
  Blossom(int v):V(v),g(v),match(v,-1),p(v),base(v),used(v),bl(v){}
  int lca(int a,int b){ vector<char> u(V,0); while(true){ a=base[a]; u[a]=1; if(match[a]==-1) break; a=p[match[a]]; } while(true){ b=base[b]; if(u[b]) return b; b=p[match[b]]; } }
  void markPath(int v,int b,int child){ while(base[v]!=b){ bl[base[v]]=bl[base[match[v]]]=1; p[v]=child; child=match[v]; v=p[match[v]]; } }
  int findPath(int root){ fill(used.begin(),used.end(),0); fill(p.begin(),p.end(),-1); for(int i=0;i<V;i++) base[i]=i;
    used[root]=1; size_t qh=0; q.clear(); q.push_back(root);
    while(qh<q.size()){ int v=q[qh++]; for(int to:g[v]){ if(base[v]==base[to]||match[v]==to) continue;
        if(to==root || (match[to]!=-1 && p[match[to]]!=-1)){ int cb=lca(v,to); fill(bl.begin(),bl.end(),0); markPath(v,cb,to); markPath(to,cb,v);
          for(int i=0;i<V;i++) if(bl[base[i]]){ base[i]=cb; if(!used[i]){ used[i]=1; q.push_back(i);} } }
        else if(p[to]==-1){ p[to]=v; if(match[to]==-1) return to; to=match[to]; used[to]=1; q.push_back(to); } } }
    return -1; }
  int run(){ int res=0;
    for(int v=0;v<V;v++) if(match[v]==-1) for(int to:g[v]) if(match[to]==-1){ match[to]=v; match[v]=to; res++; break; }
    for(int v=0;v<V;v++) if(match[v]==-1){ int w=findPath(v); if(w!=-1){ res++; while(w!=-1){ int pv=p[w], ppv=match[pv]; match[w]=pv; match[pv]=w; w=ppv; } } }
    return res; } };
// a matching of G covering every vertex outside zab exists <=> doubled graph has a perfect matching
bool coverMatch(int k, const vector<u64>&adj, u64 zab){
  Blossom B(2*k);
  for(int i=0;i<k;i++){ for(int j=0;j<k;j++) if(adj[i]>>j&1){ B.g[i].push_back(j); B.g[k+i].push_back(k+j); } if(zab>>i&1){ B.g[i].push_back(k+i); B.g[k+i].push_back(i);} }
  return B.run()==k; }
// side transport: supplies (positive excess) to demands along feasible edges
bool flowOK(const vector<int>&sup, const vector<int>&dem, const vector<unsigned>&adj){
  int P=sup.size(), Nn=dem.size(); vector<int> cap=dem; vector<vector<int>> f(P, vector<int>(Nn,0));
  for(int i=0;i<P;i++){ int need=sup[i];
    while(need>0){ vector<int> prevP(P,-2), prevJ(Nn,-2); vector<int> q; q.push_back(i); prevP[i]=-1; int found=-1;
      for(size_t h=0;h<q.size()&&found<0;h++){ int u=q[h];
        for(int j=0;j<Nn;j++) if(adj[u]>>j&1){ if(prevJ[j]!=-2) continue; prevJ[j]=u; if(cap[j]>0){found=j;break;}
          for(int w=0;w<P;w++) if(f[w][j]>0 && prevP[w]==-2){ prevP[w]=j; q.push_back(w);} } }
      if(found<0) return false;
      int j=found; cap[j]--; while(true){ int u=prevJ[j]; f[u][j]++; if(u==i) break; int j2=prevP[u]; f[u][j2]--; j=j2; }
      need--; } }
  return true; }

struct Cls { vector<int> mem; int ex; bool zero; bool allD; };

void leafOut(const vector<Cls>&side, const vector<Cls>&par){
  // the family = class equalities intersected with W (without the chamber inequalities)
  u64 dmy; Cone P=baseW(dmy);
  auto cut=[&](int x,int y){ vector<ll> fv(P.R.size()); for(size_t r=0;r<P.R.size();r++) fv[r]=ival(P.R[r],x)-(y>=0?ival(P.R[r],y):0); P=ddstep(P,fv,true,-1); };
  for(auto&c:side) for(size_t k=1;k<c.mem.size();k++) cut(c.mem[0],c.mem[k]);
  for(auto&c:par){ if(c.zero){ for(int x:c.mem) cut(x,-1);} else for(size_t k=1;k<c.mem.size();k++) cut(c.mem[0],c.mem[k]); }
  if(!positive(P)){fprintf(stderr,"BUG positivity leaf\n"); exit(1);}
  if(commonType(P)){fprintf(stderr,"BUG common leaf\n"); exit(1);}
  leaves++;
  vector<vector<ll>> rows; for(auto&r:P.R) rows.push_back(vector<ll>(r.x,r.x+n)); sort(rows.begin(),rows.end());
  vector<ll> key; for(auto&rw:rows) for(ll v:rw) key.push_back(v);
  if(leafSet.insert(key).second){ fprintf(fout,"%d",(int)P.R.size()); for(auto&rw:rows){ for(ll v:rw) fprintf(fout," %lld",v); fprintf(fout," |"); } fprintf(fout,"\n"); fflush(fout); }
}

struct NG { int x,y; };
struct Pend { vector<ll> g; bool isEq; int bit; };
vector<Pend> pend; long long LAZYLIM=4000; long long lazyApplied=0;
int LOOK=1, PROP=1; int TIE=0; int SPLITD=-1, NPART=1, PART=0; long long splitCnt=0; int EST=0; double estW=1, estSum=0; mt19937_64 rng(12345);

void dfs(const Cone&C0, vector<NG>&ng, int depth, unsigned pmask){
  if(depth==SPLITD && NPART>1){ long long k=splitCnt++; if(k%NPART!=PART) return; }
  nodes++; if(NODELIM && nodes>NODELIM) return;
  if(nodes%100000==0){ fprintf(stderr,"nodes %lld leaves %lld uniq %zu rays %zu dd %lld t=%.0f dead %lld flow %lld match %lld common %lld ng %lld\n",nodes,leaves,leafSet.size(),C0.R.size(),ddSteps,(clock()-t0)/CLOCKS_PER_SEC,deadEnds,prunedFlow,prunedMatch,prunedCommon,prunedNogood); }
  // lazy chamber constraints: apply those that are implied or cheap
  Cone Cl; const Cone* Cp=&C0;
  for(size_t k=0;k<pend.size();k++) if(pmask>>k&1){ const Cone&Cc=*Cp; long long np=0,nn=0; vector<ll> fv(Cc.R.size());
      for(size_t r=0;r<Cc.R.size();r++){ ll s=0; for(int i=0;i<n;i++) s+=pend[k].g[i]*Cc.R[r].x[i]; fv[r]=s; if(s>0)np++; else if(s<0) nn++; }
      if(!pend[k].isEq && nn==0){ pmask&=~(1u<<k); continue; }
      if(pend[k].isEq && nn==0 && np==0){ pmask&=~(1u<<k); continue; }
      if(np*nn<=LAZYLIM){ Cl=ddstep(Cc,fv,pend[k].isEq,pend[k].isEq?-1:pend[k].bit); Cp=&Cl; pmask&=~(1u<<k); lazyApplied++;
        if(!positive(Cl)){ prunedLazy++; return; } } }
  const Cone&C=*Cp;
  if(Cp==&Cl){ if(commonType(C)){ prunedCommon++; return; } }
  int R=C.R.size(); { int b=0; int q=R; while(q>1&&b<7){q/=4;b++;} rayHist[b]++; }
  // item values
  vector<ll> V((size_t)NI*R);
  for(int r=0;r<R;r++){ const ll*x=C.R[r].x; for(int t=0;t<T;t++){ ll a=x[2*t], b=x[2*t+1];
      ll*s=&V[0]; s[(size_t)(3*t)*R+r]=a; s[(size_t)(3*t+1)*R+r]=b; s[(size_t)(3*t+2)*R+r]=a+b;
      size_t p=6*m+3*t; s[p*R+r]=2*a+b; s[(p+1)*R+r]=a+2*b; s[(p+2)*R+r]=a-b; } }
  auto row=[&](int it){ return &V[(size_t)it*R]; };
  auto ident=[&](int x,int y){ const ll*u=row(x); if(y<0){ for(int r=0;r<R;r++) if(u[r]) return false; return true; } const ll*w=row(y); for(int r=0;r<R;r++) if(u[r]!=w[r]) return false; return true; };
  // no-goods
  for(auto&g:ng) if(ident(g.x,g.y)){ prunedNogood++; return; }
  // classes
  vector<Cls> side, par;
  { vector<pair<u64,int>> hs(NI); for(int it=0;it<NI;it++){ u64 h=1469598103934665603ULL ^ (iside[it]?1:2); const ll*u=row(it); for(int r=0;r<R;r++){ h^=(u64)u[r]; h*=1099511628211ULL; } hs[it]={h,it}; }
    sort(hs.begin(),hs.end());
    vector<int> rep; // representatives of current group
    for(size_t i=0;i<hs.size();){ size_t j=i; while(j<hs.size()&&hs[j].first==hs[i].first) j++;
      // group [i,j): split by exact equality
      vector<int> items; for(size_t k=i;k<j;k++) items.push_back(hs[k].second); sort(items.begin(),items.end());
      vector<int> used(items.size(),0);
      for(size_t a=0;a<items.size();a++){ if(used[a]) continue; Cls c; c.ex=0; c.allD=true; int x=items[a]; bool isS=iside[x]!=0;
        for(size_t b=a;b<items.size();b++){ if(used[b]) continue; int y=items[b]; if((iside[y]!=0)!=isS) continue; if(b!=a && !ident(x,y)) continue; used[b]=1; c.mem.push_back(y); c.ex+=iside[y]; if(!isS && (y-6*m)%3!=2) c.allD=false; }
        c.zero = ident(x,-1); (isS?side:par).push_back(c); }
      i=j; } }
  vector<int> us, up;
  for(int k=0;k<(int)side.size();k++) if(side[k].ex!=0) us.push_back(k);
  for(int k=0;k<(int)par.size();k++) if(!par[k].zero && par[k].mem.size()%2) up.push_back(k);
  if(us.empty()&&up.empty()){ leafOut(side,par); return; }
  int S=us.size(), Pn=up.size();
  vector<ll> fb(R);
  auto feasF=[&](){ unsigned zs=0,ps=0,ns=0; bool hp=false,hn=false;
    for(int r=0;r<R;r++){ ll v=fb[r]; if(v>0){hp=true;ps|=C.R[r].supp;} else if(v<0){hn=true;ns|=C.R[r].supp;} else zs|=C.R[r].supp; }
    unsigned SS=zs; if(hp&&hn) SS|=ps|ns; return SS==ALL; };
  auto inK=[&](const Cls&K,int x){ for(int y:K.mem) if(y==x) return true; return false; };
  auto ngBad=[&](const Cls&K,const Cls&K2){ for(auto&g:ng){ if(g.y<0) continue; if((inK(K,g.x)&&inK(K2,g.y))||(inK(K,g.y)&&inK(K2,g.x))) return true; } return false; };
  auto ngZero=[&](const Cls&K){ for(auto&g:ng) if(g.y==-1 && inK(K,g.x)) return true; return false; };
  // killers: a single merge f=0 kills a common type (i,j) if both differences become 0,
  // i.e. each is 0 or proportional to f on all rays; it violates a no-good if its difference is
  // proportional to f.  Directions are compared through exact normalized vectors (hash + check).
  auto normv=[&](const ll*e, vector<ll>&out)->bool{ out.assign(e,e+R); ll g=0; for(ll v:out) g=gcdll(g,v); if(g==0) return false; int r0=0; while(out[r0]==0) r0++; if(out[r0]<0) g=-g; for(ll&v:out) v/=g; return true; };
  auto hv=[&](const vector<ll>&v){ u64 h=1469598103934665603ULL; for(ll x:v){ h^=(u64)x; h*=1099511628211ULL; } return h; };
  unordered_map<u64, vector<vector<ll>>> killDirs; // directions whose proportionality to f kills
  bool anyKill=false;
  if(PROP){ vector<ll> e1(R),e2(R),n1,n2;
    for(int i=0;i<m;i++) for(int j=m;j<T;j++){ for(int r=0;r<R;r++){ e1[r]=C.R[r].x[2*i]-C.R[r].x[2*j]; e2[r]=C.R[r].x[2*i+1]-C.R[r].x[2*j+1]; }
      bool nz1=normv(e1.data(),n1), nz2=normv(e2.data(),n2);
      if(!nz1 && !nz2) continue; // already common: impossible here (pruned), skip
      if(!nz1){ killDirs[hv(n2)].push_back(n2); anyKill=true; }
      else if(!nz2){ killDirs[hv(n1)].push_back(n1); anyKill=true; }
      else if(n1==n2){ killDirs[hv(n1)].push_back(n1); anyKill=true; } }
    for(auto&g:ng){ vector<ll> e(R); const ll*u=row(g.x); for(int r=0;r<R;r++) e[r]=u[r]-(g.y<0?0:row(g.y)[r]); if(normv(e.data(),n1)){ killDirs[hv(n1)].push_back(n1); anyKill=true; } } }
  vector<ll> fn;
  auto killed=[&](){ if(!PROP||!anyKill) return false; if(!normv(fb.data(),fn)) return false; auto it=killDirs.find(hv(fn)); if(it==killDirs.end()) return false;
    for(auto&v:it->second) if(v==fn){ propKill++; return true; } return false; };
  auto setF=[&](int x,int y){ const ll*u=row(x); if(y<0) for(int r=0;r<R;r++) fb[r]=u[r]; else { const ll*w=row(y); for(int r=0;r<R;r++) fb[r]=u[r]-w[r]; } };
  vector<vector<char>> es(S, vector<char>(S,0)), ep(Pn, vector<char>(Pn,0)); vector<char> zf(Pn,0);
  for(int i=0;i<S;i++) for(int j=i+1;j<S;j++){ const Cls&K=side[us[i]],&K2=side[us[j]]; if(!((K.ex>0&&K2.ex<0)||(K.ex<0&&K2.ex>0))) continue;
     if(ngBad(K,K2)) continue; setF(K.mem[0],K2.mem[0]); if(feasF() && !killed()) es[i][j]=es[j][i]=1; }
  for(int i=0;i<Pn;i++){ for(int j=i+1;j<Pn;j++){ if(ngBad(par[up[i]],par[up[j]])) continue; setF(par[up[i]].mem[0],par[up[j]].mem[0]); if(feasF() && !killed()) ep[i][j]=ep[j][i]=1; }
     if(par[up[i]].allD && !ngZero(par[up[i]])){ setF(par[up[i]].mem[0],-1); if(feasF() && !killed()) zf[i]=1; } }
  if(LOOK){
    vector<int> pi,ni; for(int i=0;i<S;i++) (side[us[i]].ex>0?pi:ni).push_back(i);
    vector<int> sup,dem; vector<unsigned> adj; for(int i:pi) sup.push_back(side[us[i]].ex); for(int j:ni) dem.push_back(-side[us[j]].ex);
    for(int i:pi){ unsigned b=0; for(size_t jj=0;jj<ni.size();jj++) if(es[i][ni[jj]]) b|=1u<<jj; adj.push_back(b); }
    if(!flowOK(sup,dem,adj)){ prunedFlow++; return; }
    if(Pn>0){ vector<u64> ad(Pn,0); u64 zab=0; for(int i=0;i<Pn;i++){ for(int j=0;j<Pn;j++) if(ep[i][j]) ad[i]|=1ULL<<j; if(zf[i]) zab|=1ULL<<i; }
      if(!coverMatch(Pn,ad,zab)){ prunedMatch++; return; } }
  }
  // MRV
  int bestI=-1; bool bestS=false; int bestCnt=INT_MAX;
  if(TIE==0){
  for(int i=0;i<S;i++){ int c=0; for(int j=0;j<S;j++) c+=es[i][j]; if(c<bestCnt){bestCnt=c;bestI=i;bestS=true;} }
  for(int i=0;i<Pn;i++){ int c=zf[i]; for(int j=0;j<Pn;j++) c+=ep[i][j]; if(c<bestCnt){bestCnt=c;bestI=i;bestS=false;} }
  } else if(TIE==1){
  for(int i=0;i<Pn;i++){ int c=zf[i]; for(int j=0;j<Pn;j++) c+=ep[i][j]; if(c<bestCnt){bestCnt=c;bestI=i;bestS=false;} }
  for(int i=0;i<S;i++){ int c=0; for(int j=0;j<S;j++) c+=es[i][j]; if(c<bestCnt){bestCnt=c;bestI=i;bestS=true;} }
  } else if(TIE>=4){ // 4: forced first, then largest value (sides+parity); 5: forced, then largest side, parity when sides done
    auto mx=[&](int it){ const ll*u=row(it); ll v=0; for(int r=0;r<R;r++) v+=u[r]; return v; };
    long long bestV=LLONG_MIN; int fc=INT_MAX;
    for(int i=0;i<S;i++){ int c=0; for(int j=0;j<S;j++) c+=es[i][j]; if(c<=1 && c<fc){ fc=c; bestCnt=c; bestI=i; bestS=true; } }
    for(int i=0;i<Pn;i++){ int c=zf[i]; for(int j=0;j<Pn;j++) c+=ep[i][j]; if(c<=1 && c<fc){ fc=c; bestCnt=c; bestI=i; bestS=false; } }
    if(fc==INT_MAX){
      for(int i=0;i<S;i++){ int c=0; for(int j=0;j<S;j++) c+=es[i][j]; ll v=mx(side[us[i]].mem[0]); if(v>bestV){bestV=v;bestCnt=c;bestI=i;bestS=true;} }
      if(TIE==4||S==0) for(int i=0;i<Pn;i++){ int c=zf[i]; for(int j=0;j<Pn;j++) c+=ep[i][j]; ll v=mx(par[up[i]].mem[0]); if(v>bestV){bestV=v;bestCnt=c;bestI=i;bestS=false;} }
    }
  } else { // TIE 2/3: score = count, ties broken by larger max value of the class on the rays (top-down), 3: smaller
    long long bestV=0;
    auto mx=[&](int it){ const ll*u=row(it); ll v=0; for(int r=0;r<R;r++) v+=u[r]; return v; };
    for(int i=0;i<S;i++){ int c=0; for(int j=0;j<S;j++) c+=es[i][j]; ll v=mx(side[us[i]].mem[0]); if(TIE==3) v=-v; if(c<bestCnt||(c==bestCnt&&v>bestV)){bestCnt=c;bestI=i;bestS=true;bestV=v;} }
    for(int i=0;i<Pn;i++){ int c=zf[i]; for(int j=0;j<Pn;j++) c+=ep[i][j]; ll v=mx(par[up[i]].mem[0]); if(TIE==3) v=-v; if(c<bestCnt||(c==bestCnt&&v>bestV)){bestCnt=c;bestI=i;bestS=false;bestV=v;} }
  }
  if(bestCnt==0){ deadEnds++; return; }
  statD[min(depth,63)][bestS][min(bestCnt,9)]++;
  const Cls&K = bestS? side[us[bestI]] : par[up[bestI]]; int x=K.mem[0];
  vector<int> opts; // partner representative, -1 = zero
  if(bestS){ for(int j=0;j<S;j++) if(es[bestI][j]) opts.push_back(side[us[j]].mem[0]); }
  else { if(zf[bestI]) opts.push_back(-1); for(int j=0;j<Pn;j++) if(ep[bestI][j]) opts.push_back(par[up[j]].mem[0]); }
  size_t base=ng.size();
  if(EST){ size_t o=rng()%opts.size(); for(size_t j=0;j<o;j++) ng.push_back({x,opts[j]}); estW*=opts.size(); estSum+=estW;
    setF(x,opts[o]); Cone C2=ddstep(C,fb,true,-1); if(!commonType(C2)) dfs(C2,ng,depth+1,pmask); ng.resize(base); return; }
  for(size_t o=0;o<opts.size();o++){
    setF(x,opts[o]);
    Cone C2=ddstep(C,fb,true,-1);
    if(commonType(C2)) prunedCommon++;
    else dfs(C2,ng,depth+1,pmask);
    ng.push_back({x,opts[o]});
  }
  ng.resize(base);
}

int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: cones5 m out [LOOK PROP]\n"); return 1; }
  m=atoi(argv[1]); n=4*m; T=2*m; ALL=(n>=32)?0xffffffffu:((1u<<n)-1);
  fout=fopen(argv[2],"w"); LOOK=argc>3?atoi(argv[3]):1; PROP=argc>4?atoi(argv[4]):1;
  if(getenv("TIE")) TIE=atoi(getenv("TIE"));
  if(getenv("SPLITD")) SPLITD=atoi(getenv("SPLITD")); if(getenv("NPART")) NPART=atoi(getenv("NPART")); if(getenv("PART")) PART=atoi(getenv("PART"));
  if(getenv("NODELIM")) NODELIM=atoll(getenv("NODELIM"));
  NI=12*m; itype.assign(NI,0); ica.assign(NI,0); icb.assign(NI,0); iside.assign(NI,0);
  int CA[6]={1,0,1,2,1,1}, CB[6]={0,1,1,1,2,-1};
  for(int t=0;t<T;t++) for(int k=0;k<3;k++){ int s=3*t+k, p=6*m+3*t+k; itype[s]=itype[p]=t; ica[s]=CA[k]; icb[s]=CB[k]; ica[p]=CA[3+k]; icb[p]=CB[3+k]; iside[s]=(t<m)?1:-1; iside[p]=0; }
  u64 dmy; Cone C=baseW(dmy);
  int bit=2*T;
  int LAZY=getenv("LAZY")?atoi(getenv("LAZY")):0; if(getenv("LAZYLIM")) LAZYLIM=atoll(getenv("LAZYLIM"));
  auto addC=[&](const vector<ll>&g,bool isEq,bool now){ int b=isEq?-1:bit++; if(now){ vector<ll> fv(C.R.size()); for(size_t r=0;r<C.R.size();r++){ ll s=0; for(int i=0;i<n;i++) s+=g[i]*C.R[r].x[i]; fv[r]=s; } C=ddstep(C,fv,isEq,b); } else pend.push_back({g,isEq,b}); };
  // LAZY=0: everything at the root.  LAZY=1: A chain at root, rest lazily.  LAZY=2: everything lazily.
  for(int i=1;i<m;i++){ vector<ll> g(n,0); g[2*(i-1)]+=1; g[2*(i-1)+1]+=1; g[2*i]-=1; g[2*i+1]-=1; addC(g,false,LAZY<=1); }
  for(int j=m+1;j<T;j++){ vector<ll> g(n,0); g[2*(j-1)]+=1; g[2*(j-1)+1]+=1; g[2*j]-=1; g[2*j+1]-=1; addC(g,false,LAZY==0); }
  { vector<ll> g(n,0); g[0]=1; g[2*m]=-1; addC(g,false,LAZY==0); }
  { vector<ll> g(n,0); for(int t=0;t<T;t++){ int sg=t<m?1:-1; g[2*t]+=sg; g[2*t+1]+=sg; } addC(g,true,LAZY==0); }
  fprintf(stderr,"initial rays %zu bits %d dim %d\n",C.R.size(),bit,C.d);
  t0=clock(); tsc0=__rdtsc(); vector<NG> ng;
  if(getenv("EST")){ EST=atoi(getenv("EST")); double tot=0, tot2=0; for(int k=0;k<EST;k++){ estW=1; estSum=1; dfs(C,ng,0,(1u<<pend.size())-1); tot+=estSum; tot2+=estSum*estSum; if((k+1)%(EST/10>0?EST/10:1)==0) fprintf(stderr,"probe %d est mean %.3g\n",k+1,tot/(k+1)); }
    double mu=tot/EST; fprintf(stderr,"EST probes %d mean %.4g sd/sqrt(n) %.3g  (time %.1fs)\n",EST,mu,sqrt(max(0.0,tot2/EST-mu*mu)/EST),(clock()-t0)/CLOCKS_PER_SEC); return 0; }
  dfs(C,ng,0,(1u<<pend.size())-1);
  fprintf(stderr,"DONE lazyApplied %lld prunedLazy %lld m=%d nodes %lld leaves %lld unique %zu deadEnds %lld prunedFlow %lld prunedMatch %lld prunedCommon %lld prunedNogood %lld propKill %lld dd %lld time %.1fs %s\n",
    lazyApplied,prunedLazy,m,nodes,leaves,leafSet.size(),deadEnds,prunedFlow,prunedMatch,prunedCommon,prunedNogood,propKill,ddSteps,(clock()-t0)/CLOCKS_PER_SEC, (NODELIM&&nodes>NODELIM)?"INCOMPLETE(NODELIM)":"complete");
  fprintf(stderr,"ddCyc %.2fG total %.2fG; ray hist (4^k):",ddCyc/1e9,(__rdtsc()-tsc0)/1e9); for(int i=0;i<8;i++) fprintf(stderr," %llu",rayHist[i]); fprintf(stderr,"\n");
  for(int d=0;d<64;d++) for(int b=0;b<2;b++){ long long tot=0; for(int c=0;c<10;c++) tot+=statD[d][b][c]; if(!tot) continue; fprintf(stderr,"depth %d %s:",d,b?"side":"par "); for(int c=0;c<10;c++) fprintf(stderr," %lld",statD[d][b][c]); fprintf(stderr,"\n"); }
  fclose(fout);
}
