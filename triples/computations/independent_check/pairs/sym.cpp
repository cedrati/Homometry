// Symbolic search over a family (cone of configurations).
// Positions are linear forms in the gap vector g (integer vectors of length 2m).
// Branches on the sign of forms when undecided (<,=,>), exactly (double description cones).
#include "region.h"
int DIMG;
int m; vector<V> rays; int famdim;
struct WT { V p,q; int sg; }; vector<WT> W; vector<V> sides;
V e(int i){ V v; v[i]=1; return v; }
// ---------------- statistics
ll nNodes=0, nSplit=0, nNine=0, nNineReal=0, nUnfinished=0, nCounter=0, nPruned=0, nStop=0;
int MAXPTS=14; bool SHOW=false; bool HAVEPT=false; V PTV; bool USEF4=true, MIR=true; // per-set point limit before declaring a branch unfinished
FILE* logf_=stderr;
struct Undec { V h; int opts; };
bool TRACE=false; V TG; vector<int> TA_,TB_; // target point and sets
static ll ev(const V&h){ LL s=dotL(h,TG); return (ll)s; }

struct State { Region R; V N; vector<V> L[4]; V f; bool mid=false, stop=false; int depth=0; };
// query helpers (throw Undec when undecided)
struct Ctx { const Region* R; Cache* K; unordered_map<V,bool,VH>& zero; Ctx(const Region*r):R(r),K(r->ch.get()),zero(r->ch->zero){ if(!K->init) K->prep(r->gens); } };
static int trysign(Ctx&c,const V&h){ int q=c.K->quick(h); if(q!=5) return q; auto it=c.K->sg.find(h); if(it!=c.K->sg.end()) return it->second; int s;
  bool p=false,n=false; for(auto&g:c.R->gens){ int t=sgnDot(h,g); if(t>0)p=true; else if(t<0)n=true; }
  if(p&&n) s=2; else if(!p&&!n) s=0; else s=c.R->faceFeasible(h)?2:(p?1:-1);
  c.K->sg[h]=s; return s; }
static int qsign(Ctx&c,const V&h){ int s=trysign(c,h); if(s==2) throw Undec{h,0}; return s; }
static bool canZero(Ctx&c,const V&h){ int t=trysign(c,h); if(t==0) return true; if(t!=2) return false; auto z=c.zero.find(h); if(z!=c.zero.end()) return z->second; int o; signInfo(*c.R,h,o); return c.zero[h]=(o&2)!=0; }
static bool qzero(Ctx&c,const V&h){ // is h==0 ? undecided between 0 and nonzero -> throw
  int t=trysign(c,h); if(t==0) return true; if(t!=2) return false; if(!canZero(c,h)) return false; throw Undec{h,0}; }
// ----------------
struct KP { V pos; int zone; }; // zone 0 left 1 right
static void knownPts(const State&S,int X,vector<KP>&P){ P.clear(); for(auto&l:S.L[2*X]) P.push_back({l,0}); const auto&R=S.L[2*X+1]; for(int j=(int)R.size()-1;j>=0;j--){ if(S.mid && j+1==(int)R.size() && R[j]==S.f) continue; P.push_back({S.N-R[j],1}); } }
// 1 = known point, 0 = known absent, -1 = unknown zone
static int zoneOf(Ctx&c,const State&S,int X,const V&z){
  bool closed=S.stop||S.mid;
  int s1=qsign(c,z-S.f);
  if(s1<=0){ for(auto&l:S.L[2*X]) if(qzero(c,z-l)) return 1; return 0; }
  V zr=S.N-z; // distance from right
  int s2=qsign(c,zr-S.f);
  if(s2>0) return closed?0:-1;
  for(auto&r:S.L[2*X+1]) if(qzero(c,zr-r)) return 1; return 0;
}
// count bounds of type {p,q} in set X (span s>=N-f required, verified by caller)
static void countType(Ctx&c,const State&S,int X,const vector<KP>&Pt,const V&p,const V&q,int&K,int&P){
  K=P=0; V s=p+q; bool pq=qzero(c,p-q);
  for(size_t i=0;i<Pt.size();i++) for(size_t j=i+1;j<Pt.size();j++){
    if(!qzero(c,Pt[j].pos-Pt[i].pos-s)) continue;
    for(int w=0;w<(pq?1:2);w++){ V mid=Pt[i].pos+(w?q:p); int z=zoneOf(c,S,X,mid); if(z==1)K++; else if(z==-1)P++; }
  }
}
static int Wcount(Ctx&c,const V&p,const V&q){ int t=0; for(auto&w:W){ if(!qzero(c,p+q-w.p-w.q)) continue; if(qzero(c,p-w.p)||qzero(c,p-w.q)) t+=w.sg; } return t; }
// check one type; returns false on contradiction. lazy: skip if span condition undecided
static vector<KP> PT[2];
static bool checkType(Ctx&c,const State&S,const V&p,const V&q,bool full){ extern bool OTG;
  V s=p+q;
  if(!full){ int t=trysign(c,s-(S.N-S.f)); if(t==2||t<0) return true; }
  int KA,PA,KB,PB; countType(c,S,0,PT[0],p,q,KA,PA); countType(c,S,1,PT[1],p,q,KB,PB);
  int w=Wcount(c,p,q);
  if(w<KA-KB-PB||w>KA+PA-KB){ if(OTG) fprintf(logf_,"   type (%lld,%lld) KA=%d PA=%d KB=%d PB=%d W=%d\n",ev(p),ev(q),KA,PA,KB,PB,w); return false;}
  return true;
}
bool OTG=false;
// all checks for a node: returns false if contradiction

// ---------- generic sparse linear identity check
// identity: sum over terms  c * y^e * Z  (sg=+1)  or  c * y^e * Z°  (sg=-1)  =  sum rhs  r * y^u
struct Term { int c; V e; int X; int sg; };
struct Mono { int c; V u; };
static int presence(Ctx&c,const State&S,int X,const V&z){ // 1 present, 0 absent, -1 unknown
  int s0=qsign(c,z); if(s0<0) return 0; int s1=qsign(c,S.N-z); if(s1<0) return 0;
  return zoneOf(c,S,X,z); }
static bool checkIdentity(Ctx&c,const State&S,const vector<Term>&T,const vector<Mono>&Rh,const char*tag){
  vector<V> cand; unordered_set<V,VH> seen;
  auto add=[&](const V&t){ if(seen.insert(t).second) cand.push_back(t); };
  for(auto&m:Rh) add(m.u);
  for(auto&t:T) for(auto&k:PT[t.X]) add(t.sg>0? t.e+k.pos : t.e-k.pos);
  for(auto&t:cand){
    int K=0,up=0,un=0;
    for(auto&tm:T){ V z= tm.sg>0? t-tm.e : tm.e-t; int p=presence(c,S,tm.X,z); if(p==1) K+=tm.c; else if(p==-1){ if(tm.c>0) up+=tm.c; else un-=tm.c; } }
    int r=0; for(auto&m:Rh) if(qzero(c,m.u-t)) r+=m.c;
    if(r<K-un||r>K+up){ extern bool OTG; if(OTG) fprintf(logf_,"   identity %s fails at t K=%d up=%d un=%d r=%d\n",tag,K,up,un,r); return false; }
  }
  return true; }
// T_m : part of W with x-exponent  N-m  ; given the value s=N-m as a form
static void Tpart(Ctx&c,const V&s,vector<Mono>&out){
  for(auto&w:W){ V pq=w.p+w.q;
    if(qzero(c,w.p-s)){ out.push_back({w.sg,pq}); out.push_back({w.sg,V()-w.q}); }
    if(qzero(c,w.q-s)){ out.push_back({w.sg,pq}); out.push_back({w.sg,V()-w.p}); }
    if(qzero(c,pq-s)){ out.push_back({w.sg,w.p}); out.push_back({w.sg,w.q}); } } }
static bool layerChecks(Ctx&c,const State&S){
  // pairs (c in XL, c' in XR) with c+c' <= f decided ; group by value
  struct Pr{ V l,r; int X; };
  vector<Pr> all; vector<char> seed;
  for(int X=0;X<2;X++) for(auto&l:S.L[2*X]) for(auto&r:S.L[2*X+1]){
    if(S.mid && l==S.f && r==S.f) continue;
    int t=trysign(c,S.f-l-r); all.push_back({l,r,X}); seed.push_back(!(t==2||t<0)); }
  vector<char> used(all.size(),0);
  for(size_t i=0;i<all.size();i++){ if(used[i]||!seed[i]) continue; V mval=all[i].l+all[i].r;
    vector<Term> T;
    // every pair whose sum equals m (on the region) must be included: scan all pairs
    for(size_t j=0;j<all.size();j++){ if(!qzero(c,all[j].l+all[j].r-mval)) continue; used[j]=1;
      int sgn=all[j].X==0?1:-1; T.push_back({sgn,V()-all[j].l,all[j].X,1}); T.push_back({sgn,S.N-all[j].r,all[j].X,-1}); }
    vector<Mono> Rh; Tpart(c,S.N-mval,Rh);
    if(!checkIdentity(c,S,T,Rh,"layer")) return false;
  }
  return true; }
// F4: identical ends up to f, first asymmetry k<=f  =>  eps*(y^-k - 1)*E = X' = T_k - S'_k T_0
static bool f4Checks(Ctx&c,const State&S){
  if(!(S.L[0]==S.L[2]&&S.L[1]==S.L[3])) return true;
  // first asymmetry
  const auto&L=S.L[0]; const auto&R=S.L[1]; size_t i=0; while(i<L.size()&&i<R.size()&&L[i]==R[i]) i++;
  if(i==L.size()&&i==R.size()) return true;
  V k; int eps;
  if(i==L.size()){ k=R[i]; eps=-1; } else if(i==R.size()){ k=L[i]; eps=1; }
  else { int t=qsign(c,L[i]-R[i]); if(t<0){ k=L[i]; eps=1;} else { k=R[i]; eps=-1; } }
  // S'_k = sum_{c in AL, k-c in AR} y^{-(k-c)}
  vector<Mono> Xp; Tpart(c,S.N-k,Xp);
  vector<Mono> T0; Tpart(c,S.N,T0);
  for(auto&l:L){ int t=qsign(c,k-l); if(t<0) continue; V cc=k-l; bool in=false; for(auto&r:R) if(qzero(c,r-cc)){in=true;break;} if(!in) continue;
    for(auto&m:T0) Xp.push_back({-m.c, m.u-cc}); }
  // identity 1: (A-B)(y^-k - 1) = eps X'
  { vector<Term> T={{1,V()-k,0,1},{-1,V(),0,1},{-1,V()-k,1,1},{1,V(),1,1}}; vector<Mono> Rh; for(auto&m:Xp) Rh.push_back({eps*m.c,m.u});
    if(!checkIdentity(c,S,T,Rh,"F4a")) return false; }
  // identity 2: eps[ A X'°(y^-k - 1) + A° X'(y^k - 1) ] = X' X'°   (and for B with -X'X'°)
  vector<Mono> XX; for(auto&a:Xp) for(auto&b:Xp) XX.push_back({a.c*b.c, a.u-b.u});
  for(int X=0;X<2;X++){ vector<Term> T; for(auto&m:Xp){ T.push_back({eps*m.c,V()-m.u-k,X,1}); T.push_back({-eps*m.c,V()-m.u,X,1}); T.push_back({eps*m.c,m.u+k,X,-1}); T.push_back({-eps*m.c,m.u,X,-1}); }
    vector<Mono> Rh=XX; if(X==1) for(auto&m:Rh) m.c=-m.c;
    if(!checkIdentity(c,S,T,Rh,X?"F4b-B":"F4b-A")) return false; }
  return true; }
#include "compat.h"
#include "compat2.h"
static int THETA=5; static bool PENDING=false; static V PENDH;
static bool checks(Ctx&c,const State&S){
  bool full=S.stop||S.mid;
  knownPts(S,0,PT[0]); knownPts(S,1,PT[1]);
  // every check is run; one that meets an undecided comparison is put aside, and the split is only made if no check rejects the whole region
  map<V,int> pend; bool ok=true; bool force=false; V fh;
  auto ds=[&](const V&h,int w){ V a=h; for(int i=0;i<MD;i++) if(a[i]){ if(a[i]<0) a=V()-a; break; } pend[a]+=w; };
  // exclude A-type == B-type
  for(int i=0;i<(int)W.size();i++) for(int j=0;j<(int)W.size();j++){ if(W[i].sg!=1||W[j].sg!=-1) continue;
    for(int t=0;t<2;t++){ V a=W[i].p-(t?W[j].q:W[j].p), b=W[i].q-(t?W[j].p:W[j].q); if(isNull(a)&&isNull(b)) return false;
      try{ if(trysign(c,b)==0){ if(qzero(c,a)) return false; } else if(qzero(c,a)&&qzero(c,b)) return false; }catch(Undec&u){ ds(u.h,1); } } }
#define DEFER(expr,w) { try{ ok=(expr); }catch(Undec&u){ ds(u.h,w); ok=true; } if(!ok) return false; }
  for(auto&w:W) DEFER(checkType(c,S,w.p,w.q,full),4)
  for(int X=0;X<2;X++){ const auto&P=PT[X];
    for(size_t i=0;i<P.size();i++) for(size_t j=i+2;j<P.size();j++){
      if(!full){ int t=trysign(c,P[j].pos-P[i].pos-(S.N-S.f)); if(t==2||t<0) continue; }
      for(size_t k=i+1;k<j;k++) DEFER(checkType(c,S,P[k].pos-P[i].pos,P[j].pos-P[k].pos,full),1)
    }
  }
  DEFER(layerChecks(c,S),2)
  if(USEC) DEFER(compat(c,S),2)
  if(USEF4){ DEFER(f4Checks(c,S),2) State S2=S; swap(S2.L[2],S2.L[3]); if(!(S2.L[2]==S.L[2]&&S2.L[3]==S.L[3])) DEFER(f4Checks(c,S2),2) }
  PENDING=false; if(!pend.empty()){ V b; int bw=-1; for(auto&x:pend) if(x.second>bw){bw=x.second;b=x.first;} if(full||bw>=THETA) throw Undec{b,0}; PENDING=true; PENDH=b; }
  return true;
}
static string fs(const V&v){ string s="("; for(int i=0;i<DIMG;i++){ s+=to_string(v[i]); if(i+1<DIMG) s+=","; } return s+")"; }
static void dumpState(const State&S,const char*tag){
  fprintf(logf_,"%s depth=%d N=%s f=%s dim=%d\n",tag,S.depth,fs(S.N).c_str(),fs(S.f).c_str(),S.R.dim);
  const char* nm[4]={"AL","AR","BL","BR"}; for(int k=0;k<4;k++){ fprintf(logf_,"  %s:",nm[k]); for(auto&x:S.L[k]) fprintf(logf_," %s",fs(x).c_str()); fprintf(logf_,"\n"); }
  fprintf(logf_,"  gens:"); for(auto&g:S.R.gens) fprintf(logf_," %s",fs(g).c_str()); fprintf(logf_,"\n");
}
static ll PROFN=0;
static void process(State S);
static void refineAndGo(const State&S,const Undec&u){
  nSplit++; if(getenv("DBG")) fprintf(stderr,"SPLIT depth=%d dim=%d gens=%zu nL=%zu %zu %zu %zu str=%zu h=%s\n",S.depth,S.R.dim,S.R.gens.size(),S.L[0].size(),S.L[1].size(),S.L[2].size(),S.L[3].size(),S.R.strict.size(),fs(u.h).c_str());
  int o=u.opts; if(o==0){ int oo; signInfo(S.R,u.h,oo); o=oo; }
  if(o&1){ State T=S; T.R=S.R.addStrict(V()-u.h); if(T.R.feasible()) process(T); }
  if(o&2){ State T=S; T.R=S.R.addEq(u.h); if(T.R.feasible()) process(T); }
  if(o&4){ State T=S; T.R=S.R.addStrict(u.h); if(T.R.feasible()) process(T); }
}
static bool symmetricIdentical(const State&S){ return S.L[0]==S.L[1]&&S.L[0]==S.L[2]&&S.L[0]==S.L[3]; }
static bool onTarget(const State&S){
  if(!TRACE) return false;
  for(auto&h:S.R.strict) if(ev(h)<=0) return false; for(auto&h:S.R.cons) if(ev(h)<0) return false; for(auto&h:S.R.eqs) if(ev(h)!=0) return false; for(auto&h:S.R.neq) if(ev(h)==0) return false;
  ll N=ev(S.N), f=ev(S.f); vector<char> inA(N+1,0),inB(N+1,0); for(int a:TA_) inA[a]=1; for(int b:TB_) inB[b]=1;
  for(int k=0;k<4;k++){ auto&T=(k<2)?inA:inB; vector<ll> want; for(ll d=0;d<=f;d++){ ll pos=(k%2)?N-d:d; if(T[pos]) want.push_back(d);} vector<ll> have; for(auto&x:S.L[k]) have.push_back(ev(x)); if(want!=have) return false; }
  return true; }
static void process(State S){
  nNodes++; if(PROFN && nNodes>PROFN){ fprintf(stderr,"PROFILE STOP splits=%lld nine=%lld crej=%lld csplit=%lld\n",nSplit,nNine,nCompatRej,nCompatSplit); exit(9); }
  bool OT=onTarget(S); if(OT) fprintf(logf_,"[on target node depth=%d f=%lld stop=%d mid=%d]\n",S.depth,ev(S.f),S.stop,S.mid);
  if(nNodes%100000==0){ fprintf(logf_,"  ..nodes=%lld splits=%lld nine=%lld unf=%lld\n",nNodes,nSplit,nNine,nUnfinished); fflush(logf_);}
  Ctx c(&S.R); OTG=OT;
  vector<State> kids;
  try{
    if(!checks(c,S)){ nPruned++; if(OT) fprintf(logf_,"  target pruned by checks\n"); return; }
    bool full=S.stop||S.mid;
    int nA=S.L[0].size()+S.L[1].size()-((S.mid&&S.L[0].back()==S.f)?1:0), nB=S.L[2].size()+S.L[3].size()-((S.mid&&S.L[2].back()==S.f)?1:0);
    if(full){ nStop++;
      if(HAVEPT && nA==nB){ bool in=true; for(auto&h:S.R.strict) if(dotL(h,PTV)<=0) in=false; for(auto&h:S.R.cons) if(dotL(h,PTV)<0) in=false; for(auto&h:S.R.eqs) if(dotL(h,PTV)!=0) in=false; for(auto&h:S.R.neq) if(dotL(h,PTV)==0) in=false;
        if(in){ const V&g=PTV; ll N=dotL(S.N,g); set<ll> A,B; for(auto&x:S.L[0]) A.insert((ll)dotL(x,g)); for(auto&x:S.L[1]) A.insert(N-(ll)dotL(x,g)); for(auto&x:S.L[2]) B.insert((ll)dotL(x,g)); for(auto&x:S.L[3]) B.insert(N-(ll)dotL(x,g));
        printf("PLEAF A:"); for(auto a:A) printf(" %lld",a); printf(" | B:"); for(auto b:B) printf(" %lld",b); printf("\n"); } }
      if(SHOW && nA==nB){ const V&g=S.R.gens[0]; ll N=dotL(S.N,g); set<ll> A,B; for(auto&x:S.L[0]) A.insert((ll)dotL(x,g)); for(auto&x:S.L[1]) A.insert(N-(ll)dotL(x,g)); for(auto&x:S.L[2]) B.insert((ll)dotL(x,g)); for(auto&x:S.L[3]) B.insert(N-(ll)dotL(x,g));
        printf("LEAF A:"); for(auto a:A) printf(" %lld",a); printf(" | B:"); for(auto b:B) printf(" %lld",b); printf("\n"); }
      if(nA!=nB){ nPruned++; if(OT) fprintf(logf_,"  target pruned size\n"); return; }
      if(nA==9){ nNine++; return; }
      nCounter++; dumpState(S,"COUNTEREXAMPLE?"); return; }
    if(nA>MAXPTS||nB>MAXPTS){ if(PENDING) throw Undec{PENDH,0}; nUnfinished++; dumpState(S,"UNFINISHED"); return; }
    // STOP child
    { State T=S; T.stop=true; T.depth++; kids.push_back(T); }
    // candidates
    vector<V> cand; set<V> seen;
    auto addc=[&](const V&x){ if(seen.count(x)) return; seen.insert(x); int t=trysign(c,x-S.f); if(t<=0) return; int u=trysign(c,S.N-2*x); if(u==-1) return; cand.push_back(x); };
    for(auto&s:sides) addc(S.N-s);
    for(int X=0;X<2;X++) for(auto&u:S.L[2*X]) for(auto&v:S.L[2*X+1]) if(!isNull(u)&&!isNull(v)) addc(u+v);
    bool symId=symmetricIdentical(S);
    for(size_t i=0;i<cand.size();i++){
      const V&x=cand[i];
      Region R=S.R;
      R=R.addStrict(x-S.f); for(size_t j=0;j<i&&R.feasible();j++) R=R.addNeq(cand[j]-x);
      if(!R.feasible()) continue;
      for(int midc=0;midc<2;midc++){
        Region R2 = midc? R.addEq(S.N-2*x) : R.addStrict(S.N-2*x);
        if(!R2.feasible()) continue;
        for(int msk=1;msk<16;msk++){
          if(midc){ if(((msk>>0)&1)!=((msk>>1)&1) || ((msk>>2)&1)!=((msk>>3)&1)) continue; }
          if(MIR){ int a=msk&3,b=msk>>2; if(a==2&&S.L[0]==S.L[1]) continue; if(b==2&&S.L[2]==S.L[3]) continue; }
          State T=S; T.R=R2; T.f=x; T.mid=midc; T.depth++;
          for(int k=0;k<4;k++) if(msk>>k&1) T.L[k].push_back(x);
          if(symId && msk==15){
            // F4.1: identical symmetric ends, x in A  =>  N-x is a side
            bool isS=false; for(auto&s:sides) if(x==S.N-s) isS=true;
            if(!isS){ for(auto&s:sides){ State U=T; U.R=T.R.addEq(x-(S.N-s)); if(U.R.feasible()) kids.push_back(U);} continue; }
          }
          kids.push_back(T);
        }
      }
    }
  } catch(Undec&u){ refineAndGo(S,u); return; }
  for(auto&k:kids) process(k);
}
int main(int argc,char**argv){
  // input: one family line on stdin ; args: maxpts
  if(argc>1) MAXPTS=atoi(argv[1]);
  if(getenv("POINT")){ HAVEPT=true; istringstream ps(getenv("POINT")); for(int i=0;i<MD;i++) ps>>PTV[i]; }
  initC(); if(getenv("THETA")) THETA=atoi(getenv("THETA")); if(getenv("PROFN")) PROFN=atoll(getenv("PROFN")); if(getenv("SHOW")) SHOW=true; if(getenv("NOMIR")) MIR=false; if(getenv("NOC")) USEC=false; if(getenv("NOF4")) USEF4=false;
  if(getenv("TRACE")){ TRACE=true; istringstream ts(getenv("TRACE")); for(int i=0;i<MD;i++) ts>>TG[i]; int x; string tok; ts>>tok; while(ts>>tok){ if(tok=="|") break; TA_.push_back(stoi(tok)); } while(ts>>tok) TB_.push_back(stoi(tok)); }
  string line; int ln=0; int lineFilter=-1; if(argc>2) lineFilter=atoi(argv[2]);
  while(getline(cin,line)){ ln++; if(lineFilter>0&&ln!=lineFilter) continue;
    istringstream is(line); int d,r; is>>m>>d>>r; if(2*m>MD) fail("m too large for MD"); DIMG=2*m; rays.assign(r,V()); for(auto&x:rays) for(int i=0;i<2*m;i++) is>>x[i];
    vector<int> bs(2*m); for(auto&x:bs) is>>x;
    famdim=d;
    W.clear(); sides.clear();
    for(int i=0;i<m;i++) W.push_back({e(2*i),e(2*i+1),1});
    auto side=[&](int s){ int t=s/3,k=s%3; return k==0?e(2*t):(k==1?e(2*t+1):e(2*t)+e(2*t+1)); };
    for(int j=0;j<m;j++) W.push_back({side(bs[2*j]),side(bs[2*j+1]),-1});
    for(auto&w:W){ for(V s:{w.p,w.q,w.p+w.q}){ if(find(sides.begin(),sides.end(),s)==sides.end()) sides.push_back(s);} }
    // initial region: cone of rays; facets
    Region R0; for(auto&x:rays) R0.gens.push_back(primitive(x)); R0.dim=rankOf(R0.gens);
    if(R0.dim!=d) fail("dim mismatch");
    if(d>=2){ // facets: (d-1)-subsets
      vector<int> basis; { vector<V> tmp; for(int i=0;i<r;i++){ tmp.push_back(R0.gens[i]); if(rankOf(tmp)>(int)basis.size()) basis.push_back(i); else tmp.pop_back(); } }
      vector<int> idx(d-1); function<void(int,int)> rec=[&](int st,int k){
        if(k==d-1){ vector<V> sub; for(int t:idx) sub.push_back(R0.gens[t]); if(rankOf(sub)!=d-1) return;
          // w = sum a_k b_k with sum_k a_k (b_k.r_i)=0 : cofactors of (d-1)x d matrix
          vector<vector<LL>> M(d-1,vector<LL>(d)); for(int i=0;i<d-1;i++) for(int k2=0;k2<d;k2++) M[i][k2]=dotL(R0.gens[basis[k2]],sub[i]);
          auto det=[&](vector<vector<LL>> A){ int n=A.size(); LL dd=1; LL prev=1; for(int col=0;col<n;col++){ int piv=-1; for(int i=col;i<n;i++) if(A[i][col]){piv=i;break;} if(piv<0) return (LL)0; if(piv!=col){ swap(A[piv],A[col]); dd=-dd;} for(int i=col+1;i<n;i++){ for(int j=col+1;j<n;j++) A[i][j]=(A[i][j]*A[col][col]-A[i][col]*A[col][j])/prev; A[i][col]=0;} prev=A[col][col]; } return dd*A[n-1][n-1]; };
          V w; for(int k2=0;k2<d;k2++){ vector<vector<LL>> A(d-1); for(int i=0;i<d-1;i++) for(int j=0;j<d;j++) if(j!=k2) A[i].push_back(M[i][j]); LL dt=(d-1==0)?1:det(A); if(k2%2) dt=-dt; w=w+((ll)dt)*R0.gens[basis[k2]]; }
          w=primitive(w); bool pos=false,neg=false; for(auto&g:R0.gens){ int s=sgnDot(w,g); if(s>0)pos=true; if(s<0)neg=true; }
          if(pos&&neg) return; if(!pos&&!neg) return; if(neg) w=V()-w;
          R0.cons.push_back(w); if(CHKDD) R0.consAll.push_back(w); return; }
        for(int t=st;t<r;t++){ idx[k]=t; rec(t+1,k+1);} };
      rec(0,0);
    }
    for(int i=0;i<2*m;i++){ R0=R0.addStrict(e(i)); }
    for(auto&w:W){ R0=R0.addStrict(w.p); R0=R0.addStrict(w.q); }
    nNodes=nSplit=nNine=nUnfinished=nCounter=nPruned=nStop=0; nCompatRej=nCompatSplit=nCompatFail=0;
    auto t0=clock();
    if(R0.feasible()){
      vector<V> spans; for(auto&w:W){ V s=w.p+w.q; if(find(spans.begin(),spans.end(),s)==spans.end()) spans.push_back(s);}
      for(size_t i=0;i<spans.size();i++){
        Region R=R0; for(size_t j=0;j<spans.size()&&R.feasible();j++) if(j!=i){ if(j<i) R=R.addStrict(spans[i]-spans[j]); else R=R.addGE(spans[i]-spans[j]); }
        // N must also be >= every side (automatic for spans);
        if(!R.feasible()) continue;
        State S; S.R=R; S.N=spans[i]; for(int k=0;k<4;k++) S.L[k].push_back(V()); S.f=V();
        process(S);
      }
    }
    printf("line %d m=%d dim=%d nodes=%lld splits=%lld stopleaves=%lld nine=%lld unfinished=%lld counter=%lld time=%.2f crej=%lld csplit=%lld cfail=%lld\n",ln,m,d,nNodes,nSplit,nStop,nNine,nUnfinished,nCounter,(double)(clock()-t0)/CLOCKS_PER_SEC,nCompatRej,nCompatSplit,nCompatFail);
    fflush(stdout); if(CHKDD) fprintf(stderr,"adjacency checks %lld\n",nChk);
  }
}
