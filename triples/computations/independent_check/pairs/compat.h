// Rule C (compatibility of the layer equations, note 17 section 1), exact on the whole region.
// Rows m (N-m decided >= N-f): (S_m, S'_m, -R_m, -R'_m | T_m), Laurent polynomials whose exponents are linear forms.
// If c M = 0 identically then c T must be 0 at every point of the region.
typedef unsigned long long ull;
static const ull MP=(1ULL<<61)-1;
static inline ull mulp(ull a,ull b){ unsigned __int128 t=(unsigned __int128)a*b; ull r=(ull)(t&MP)+(ull)(t>>61); return r>=MP?r-MP:r; }
static inline ull addp(ull a,ull b){ ull r=a+b; return r>=MP?r-MP:r; }
static inline ull subp(ull a,ull b){ return a>=b?a-b:a+MP-b; }
static ull powp(ull a,ull e){ ull r=1; while(e){ if(e&1) r=mulp(r,a); a=mulp(a,a); e>>=1;} return r; }
static ull ZR[MD];
typedef map<V,ll> Poly; // key: values of the form on the basis rays
struct PRow { Poly c[5]; ull v[5]; int size; };
static vector<V> BAS; 
static void setBasis(const Region&R){ BAS.clear(); for(auto&g:R.gens){ if((int)BAS.size()==R.dim) break; BAS.push_back(g); if(R.dim==2 ? (BAS.size()==2&&BAS[0]==BAS[1]) : (R.dim>2&&rankOf(BAS)<(int)BAS.size())) BAS.pop_back(); }
  if((int)BAS.size()!=R.dim) fail("basis"); }
static V keyOf(const V&h){ V k; for(size_t i=0;i<BAS.size();i++){ LL s=dotL(h,BAS[i]); if(s>(LL)LLONG_MAX/64||s<-(LL)LLONG_MAX/64) fail("key"); k[i]=(ll)s; } return k; }
static ull evalKey(const V&k){ ull r=1; for(size_t i=0;i<BAS.size();i++){ ll x=k[i]%(ll)(MP-1); if(x<0) x+=MP-1; r=mulp(r,powp(ZR[i],x)); } return r; }
static void padd(Poly&p,const V&k,ll c){ auto it=p.emplace(k,0).first; it->second+=c; if(llabs(it->second)>(1LL<<40)) fail("coef"); if(!it->second) p.erase(it); }
static Poly pmul(const Poly&a,const Poly&b){ Poly r; for(auto&x:a) for(auto&y:b) padd(r,x.first+y.first,x.second*y.second); return r; }
static void paddm(Poly&r,const Poly&a,ll c){ for(auto&x:a) padd(r,x.first,c*x.second); }
static ull evalPoly(const Poly&p){ ull r=0; for(auto&x:p){ ll c=x.second; ull cc=c>=0?(ull)c%MP:MP-(ull)(-c)%MP; r=addp(r,mulp(cc,evalKey(x.first))); } return r; }
// determinant of rows rs, columns cs, by expansion along the first column with memo on subsets
static Poly pdet(const vector<const PRow*>&rs,const vector<int>&cs){
  int n=rs.size(); if(n==0){ Poly o; o[V()]=1; return o; }
  // dp[mask of rows used] for first popcount columns
  map<int,Poly> cur; cur[0][V()]=1;
  for(int j=0;j<n;j++){ map<int,Poly> nx; for(auto&kv:cur) for(int i=0;i<n;i++) if(!(kv.first>>i&1)){ const Poly&e=rs[i]->c[cs[j]]; if(e.empty()) continue;
      int inv=__builtin_popcount(kv.first>>(i+1)); Poly t=pmul(kv.second,e); paddm(nx[kv.first|1<<i],t,inv%2?-1:1); }
    cur.swap(nx); }
  auto it=cur.find((1<<n)-1); return it==cur.end()?Poly():it->second; }
ll nCompatTry=0,nCompatRej=0,nCompatSplit=0,nCompatFail=0;
// is sum c y^key nonzero at every point of the region?  true: yes ; false: gave up ; throws to split
struct UndecKey { V key; };
static V formOfKey(const map<V,V>&rep,const V&k){ return rep.at(k); }
