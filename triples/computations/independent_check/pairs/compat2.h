bool USEC=true;
static void initC(){ mt19937_64 r(20261227); for(int i=0;i<MD;i++) ZR[i]=r()%(MP-2)+2; }
// A linear form on the span of the region is known by its key; to split we need a form in g-space:
// keep, for each key met in the rows, a representative form; keys of products are sums, so the representative is rebuilt by RepPoly.
typedef map<V,pair<ll,V>> RPoly; // key -> (coef, representative form)
struct RRow { map<V,V> rep[5]; };
static RPoly toR(const Poly&p,const map<V,V>&rep){ RPoly r; for(auto&x:p) r[x.first]={x.second,rep.at(x.first)}; return r; }
static void rpAddMul(RPoly&r,const RPoly&a,const RPoly&b,ll s){ for(auto&x:a) for(auto&y:b){ V k=x.first+y.first; auto it=r.find(k); ll c=s*x.second.first*y.second.first;
   if(it==r.end()) r.emplace(k,make_pair(c,x.second.second+y.second.second)); else { it->second.first+=c; if(llabs(it->second.first)>(1LL<<40)) fail("coef"); if(!it->second.first) r.erase(it);} } }
static RPoly rdet(const vector<vector<RPoly>>&M,const vector<int>&rs,const vector<int>&cs){
  int n=rs.size(); map<int,RPoly> cur; cur[0][V()]={1,V()};
  for(int j=0;j<n;j++){ map<int,RPoly> nx; for(auto&kv:cur) for(int i=0;i<n;i++) if(!(kv.first>>i&1)){ const RPoly&e=M[rs[i]][cs[j]]; if(e.empty()) continue;
     int inv=__builtin_popcount(kv.first>>(i+1)); rpAddMul(nx[kv.first|1<<i],kv.second,e,inv%2?-1:1); }
    cur.swap(nx); }
  auto it=cur.find((1<<n)-1); return it==cur.end()?RPoly():it->second; }
// D (a sum over keys, all coefficients nonzero, not empty) must vanish on the region. true = impossible everywhere (reject)
static bool nowhereZero(Ctx&c,const State&S,const RPoly&D){
  if(S.R.dim==1) return true;            // equal keys = equal exponents: D is a nonzero Laurent polynomial
  if(D.size()==1) return true;
  vector<V> F; for(auto&x:D) F.push_back(x.second.second); int n=F.size();
  auto undec=[&](const V&t,V&w,int lim){ int u=0; for(auto&o:F){ if(o==t) continue; V h=t-o; int s=trysign(c,h); if(s==1||s==-1) continue; if(s==0) fail("key/form");
      bool zf=canZero(c,h);
      if(zf){ if(!u) w=h; u++; if(u>=lim) return u; } } return u; };
  // candidates: extreme exponents at the rays combinations, then (small D) all terms
  vector<int> cand; mt19937 rg(7); 
  for(int t=0;t<6;t++){ V g; for(auto&r:S.R.gens) g=g+(ll)(1+rg()%9)*r; int a=0,b=0; for(int i=1;i<n;i++){ if(dotL(F[i]-F[a],g)>0) a=i; if(dotL(F[i]-F[b],g)<0) b=i; } cand.push_back(a); cand.push_back(b); }
  sort(cand.begin(),cand.end()); cand.erase(unique(cand.begin(),cand.end()),cand.end());
  if(n<=60) for(int i=0;i<n;i++) if(find(cand.begin(),cand.end(),i)==cand.end()) cand.push_back(i);
  int best=1<<30; V bw; for(int i:cand){ V w; int u=undec(F[i],w,best); if(u==0) return true; if(u<best){best=u;bw=w;} }
  nCompatSplit++; throw Undec{bw,0}; }
static bool compat(Ctx&c,const State&S){
  if(S.stop) return true;
  struct Pr{ V l,r; int X; }; vector<Pr> all; vector<V> ms;
  auto addm=[&](const V&m){ for(auto&x:ms) if(qzero(c,x-m)) return; ms.push_back(m); };
  for(int X=0;X<2;X++) for(auto&l:S.L[2*X]) for(auto&r:S.L[2*X+1]){ int t=trysign(c,S.f-l-r); if(t==2||t<0) { all.push_back({l,r,X}); continue; } all.push_back({l,r,X}); addm(l+r); }
  setBasis(S.R);
  int n=ms.size(); if(n<2) return true;
  vector<vector<RPoly>> M(n,vector<RPoly>(5)); vector<array<ull,5>> v(n);
  auto put=[&](RPoly&p,const V&form,ll co){ V k=keyOf(form); auto it=p.find(k); if(it==p.end()) p.emplace(k,make_pair(co,form)); else { it->second.first+=co; if(!it->second.first) p.erase(it);} };
  vector<int> sz(n,0);
  for(int i=0;i<n;i++){ for(auto&a:all) if(qzero(c,a.l+a.r-ms[i])){ int s=a.X?-1:1; put(M[i][2*a.X],V()-a.l,s); put(M[i][2*a.X+1],V()-a.r,s); }
    vector<Mono> T; Tpart(c,S.N-ms[i],T); for(auto&t:T) put(M[i][4],t.u,t.c);
    for(int j=0;j<5;j++){ ull r=0; for(auto&x:M[i][j]){ ll co=x.second.first; r=addp(r,mulp(co>=0?(ull)co:MP-(ull)(-co),evalKey(x.first))); sz[i]+=(j<4||1); } v[i][j]=r; } }
  vector<int> ord(n); iota(ord.begin(),ord.end(),0); stable_sort(ord.begin(),ord.end(),[&](int a,int b){return sz[a]<sz[b];});
  // incremental elimination mod p on the 4 unknown columns, tracking the rows used
  vector<array<ull,5>> piv; vector<int> pc, pr; vector<char> tried;
  for(int id:ord){ array<ull,5> w=v[id]; vector<int> used; // which pivots contributed
    for(size_t k=0;k<piv.size();k++){ ull a=w[pc[k]]; if(a){ for(int j=0;j<5;j++) w[j]=subp(w[j],mulp(a,piv[k][j])); used.push_back(k);} }
    int col=-1; for(int j=0;j<4;j++) if(w[j]){col=j;break;}
    if(col>=0){ ull iv=powp(w[col],MP-2); for(int j=0;j<5;j++) w[j]=mulp(w[j],iv); piv.push_back(w); pc.push_back(col); pr.push_back(id); continue; }
    if(!w[4]) continue;
    // inconsistent modulo p: exact certificate.  Rows R = pivot rows + id ; columns pc.  try minimal row set first
    nCompatTry++;
    int r=piv.size(); vector<int> rows; vector<int> cols;
    // drop rows which are not needed: search subsets of pivot rows by increasing size, using the values mod p
    bool ok=false; 
    for(int k=0;k<=r&&!ok;k++) for(int msk=0;msk<(1<<r)&&!ok;msk++) if(__builtin_popcount(msk)==k){
      vector<int> rs; for(int t=0;t<r;t++) if(msk>>t&1) rs.push_back(pr[t]); rs.push_back(id);
      // rank of the 4 columns must be k (=> one relation) and the relation must not kill T
      vector<array<ull,5>> P; vector<int> C; bool good=true; array<ull,5> x{};
      for(int q=0;q<(int)rs.size();q++){ x=v[rs[q]]; for(size_t t=0;t<P.size();t++){ ull a=x[C[t]]; if(a) for(int j=0;j<5;j++) x[j]=subp(x[j],mulp(a,P[t][j])); }
        int cc=-1; for(int j=0;j<4;j++) if(x[j]){cc=j;break;} if(q+1==(int)rs.size()){ good=(cc<0&&x[4]); break; } if(cc<0){good=false;break;}
        ull iv=powp(x[cc],MP-2); for(int j=0;j<5;j++) x[j]=mulp(x[j],iv); P.push_back(x); C.push_back(cc); }
      if(good){ ok=true; rows=rs; cols=C; } }
    if(!ok) fail("certificate rows");
    // exact: minors with one extra column j must be 0 for the unused unknown columns and nonzero for j=4
    int k=cols.size(); bool exact=true; 
    for(int j=0;j<4&&exact;j++) if(find(cols.begin(),cols.end(),j)==cols.end()){ vector<int> cs=cols; cs.push_back(j); if(!rdet(M,rows,cs).empty()) exact=false; }
    if(!exact){ nCompatFail++; continue; }
    vector<int> cs=cols; cs.push_back(4); RPoly D=rdet(M,rows,cs); if(D.empty()) fail("det zero but nonzero mod p"); (void)k;
    if(nowhereZero(c,S,D)){ nCompatRej++; return false; }
  }
  return true; }
