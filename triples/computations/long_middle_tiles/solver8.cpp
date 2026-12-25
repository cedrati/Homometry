// Note 24, puzzle of section 5 - fifth program. The rules, the exact fractions and stage 2 are those of solver4.cpp.
// Stage 1 is new: it goes level by level, keeps each state once up to symmetry, tests the forbidden choices by comparing
// directions, and below the last stored level it searches without remembering anything. Two threads.
// Usage: ./solver8 l s cycles last_level, for example ./solver8 6 1 8+4 8. Compile with -DRAT -pthread.
// A state is a linear subspace of positions, kept as a reduced row echelon form with pivots equal to 1.
// A linear form is reduced modulo the rows; two forms are equal on the whole subspace exactly when their difference
// reduces to 0. There is no randomness and no hashing in the decisions; states are memorised by their exact echelon form.
// Rules (note 24, lemma 2):
//  R1 every number has as many red as blue edges          -> built in: edges form alternating cycles
//  R2 values i+j, and values 2i-j, 2j-i, occur an even number of times
//  R3 short sides balance: red |i-j| and red short sides = blue ones (up to sign)
//  R4 nonzero values p-q, 2p+q, p+2q of the short triples occur an even number of times (up to sign)
// Forbidden: an edge with i=j, a red edge equal to a blue edge, a short side equal to 0, a red short triple equal to a blue one.
// Branching: a value class with odd size (R2, R4) must merge with another odd class; a class with nonzero red-minus-blue
// count (R3) must merge with a class of opposite count. Both are necessary, so the search is complete.
// Usage: ./solver3 l s
#include <bits/stdc++.h>
#include <thread>
#include <mutex>
#include <atomic>
using namespace std; typedef long long ll; typedef __int128 LL;
static void die(const char*m){fprintf(stderr,"ABORT: %s\n",m);exit(2);}
#ifdef RAT
// Exact rational numbers: 64-bit numerator and denominator, intermediate results on 128 bits, the run stops on overflow.
struct Q{ll n,d; Q(){} Q(ll a,ll b=1){n=a;d=b;}};
static Q mk(LL a,LL b){if(!a)return Q(0,1);if(b<0){a=-a;b=-b;}
 if(b!=1){LL x=a<0?-a:a,y=b;if(x<=LLONG_MAX&&y<=LLONG_MAX){unsigned long long p=(unsigned long long)x,q=(unsigned long long)y;while(q){unsigned long long t=p%q;p=q;q=t;}
   if(p!=1){a=(LL)((ll)a/(ll)p);b=(LL)((ll)b/(ll)p);}}
  else{while(y){LL t=x%y;x=y;y=t;}a/=x;b/=x;}}
 if(a>LLONG_MAX/4||a<-LLONG_MAX/4||b>LLONG_MAX/4)die("overflow");return Q((ll)a,(ll)b);}
static inline Q chk(LL a){if(a>LLONG_MAX/4||a<-LLONG_MAX/4)die("overflow");return Q((ll)a,1);}
static inline Q operator+(Q a,Q b){if(!a.n)return b;if(!b.n)return a;if(a.d==1&&b.d==1)return chk((LL)a.n+b.n);return mk((LL)a.n*b.d+(LL)b.n*a.d,(LL)a.d*b.d);}
static Q operator-(Q a,Q b){b.n=-b.n;return a+b;}
static Q operator*(Q a,Q b){if(!a.n||!b.n)return Q(0);if(a.d==1&&b.d==1)return chk((LL)a.n*b.n);return mk((LL)a.n*b.n,(LL)a.d*b.d);}
static Q inv(Q a){if(!a.n)die("division by 0");return mk(a.d,a.n);}
static Q operator/(Q a,Q b){return a*inv(b);}
static bool operator==(Q a,Q b){return a.n==b.n&&a.d==b.d;} static bool operator<(Q a,Q b){return (LL)a.n*b.d<(LL)b.n*a.d;}
static pair<ll,ll> rat(Q q){return {q.n,q.d};}
#else
// Arithmetic modulo the prime p = 2^61 - 1. This is exact for our zero tests: every equation is a difference or sum of two
// items, with at most 4 nonzero integer coefficients of size at most 4, so each row has Euclidean norm at most 8. The
// coordinates of a reduced form are quotients of minors of at most 19 such rows (Cramer), bounded by 8^19 < 1.5e17 < p/2
// (Hadamard). So a coordinate is 0 modulo p only if it is 0. Decisions are exact; nothing is random.
const unsigned long long PR=(1ull<<61)-1;
struct Q{ll n,d; Q(ll a=0,ll b=1){d=1;long long m=a%(ll)PR;if(m<0)m+=PR;n=m;(void)b;}};
static inline unsigned long long mm(unsigned long long a,unsigned long long b){__uint128_t t=(__uint128_t)a*b;unsigned long long r=(unsigned long long)(t&PR)+(unsigned long long)(t>>61);return r>=PR?r-PR:r;}
static Q mkq(unsigned long long v){Q q;q.n=(ll)v;q.d=1;return q;}
static Q operator+(Q a,Q b){unsigned long long r=(unsigned long long)a.n+(unsigned long long)b.n;if(r>=PR)r-=PR;return mkq(r);}
static Q operator-(Q a,Q b){unsigned long long x=a.n,y=b.n;return mkq(x>=y?x-y:x+PR-y);}
static Q operator*(Q a,Q b){return mkq(mm(a.n,b.n));}
static Q inv(Q a){if(!a.n)die("division by 0");unsigned long long r=1,e=PR-2,x=a.n;for(;e;e>>=1,x=mm(x,x))if(e&1)r=mm(r,x);return mkq(r);}
static Q operator/(Q a,Q b){return a*inv(b);}
static bool operator==(Q a,Q b){return a.n==b.n;} static bool operator<(Q a,Q b){return a.n<b.n;}
// small rational with value congruent to q (for printing only)
static pair<ll,ll> rat(Q q){for(ll D=1;D<2000000;D++){unsigned long long v=mm(q.n,D);ll w=v<PR/2?(ll)v:-(ll)(PR-v);if(llabs(w)<100000000)return {w,D};}die("no small rational");return {0,1};}
#endif
static int V; const int MV=24; // a linear form on V variables, stored in a fixed array (faster than a vector)
struct Fm{Q v[MV];int n;Fm():n(0){}Fm(int m):n(m){}Fm(int m,Q q):n(m){for(int i=0;i<m;i++)v[i]=q;}Fm(const Fm&o):n(o.n){for(int i=0;i<n;i++)v[i]=o.v[i];}
 Fm&operator=(const Fm&o){n=o.n;for(int i=0;i<n;i++)v[i]=o.v[i];return*this;}Q&operator[](size_t i){return v[i];}const Q&operator[](size_t i)const{return v[i];}
 Q*begin(){return v;}Q*end(){return v+n;}const Q*begin()const{return v;}const Q*end()const{return v+n;}size_t size()const{return n;}};
struct St{vector<Fm> rows; vector<int> piv;}; // rows in reduced echelon form, pivot = 1
static Fm red(const St&S,Fm f){for(size_t r=0;r<S.rows.size();r++){int c=S.piv[r];if(f[c].n){Q k=f[c];for(int i=0;i<V;i++)if(S.rows[r][i].n)f[i]=f[i]-k*S.rows[r][i];}}return f;}
static bool isz(const Fm&f){for(auto&q:f)if(q.n)return false;return true;}
static bool add(const St&S,Fm f,St&T){f=red(S,f);int c=-1;for(int i=0;i<V;i++)if(f[i].n){c=i;break;}if(c<0)return false;Q k=f[c];for(int i=0;i<V;i++)f[i]=f[i]/k;
  T=S;for(auto&r:T.rows)if(r[c].n){Q q=r[c];for(int i=0;i<V;i++)if(f[i].n)r[i]=r[i]-q*f[i];}T.rows.push_back(f);T.piv.push_back(c);
  vector<int> o(T.rows.size());iota(o.begin(),o.end(),0);sort(o.begin(),o.end(),[&](int a,int b){return T.piv[a]<T.piv[b];});St U;for(int i:o){U.rows.push_back(T.rows[i]);U.piv.push_back(T.piv[i]);}T=U;return true;}
static Fm F0(){return Fm(V,Q(0));} static Fm var(int a,ll c=1){Fm f=F0();f[a]=Q(c);return f;}
static Fm lin(int a,ll ca,int b,ll cb){Fm f=F0();f[a]=f[a]+Q(ca);f[b]=f[b]+Q(cb);return f;}
static Fm sub(const Fm&a,const Fm&b){Fm r(V);for(int i=0;i<V;i++)r[i]=a[i]-b[i];return r;}
static Fm sum(const Fm&a,const Fm&b){Fm r(V);for(int i=0;i<V;i++)r[i]=a[i]+b[i];return r;}
static Fm neg(Fm a){for(auto&q:a)q=Q(0)-q;return a;}
static bool lessF(const Fm&a,const Fm&b){for(int i=0;i<V;i++){if(a[i]==b[i])continue;return a[i]<b[i];}return false;}
static Fm sgn(Fm a){Fm b=neg(a);return lessF(b,a)?b:a;} // canonical up to sign: the smaller of a and -a
static int l,s; static vector<pair<int,int>> E; // edge k: red if k even
static int sp(int t){return 2*l+2*t;} // short triple t uses variables sp(t), sp(t)+1; red if t<s
static bool useShort;
// all items of the rules, as forms
struct Items{vector<Fm> r2; vector<pair<Fm,int>> r3; vector<Fm> r4;};
static Items items(){Items I;for(size_t k=0;k<E.size();k++){int a=E[k].first,b=E[k].second;I.r2.push_back(lin(a,1,b,1));}
  for(size_t k=0;k<E.size();k++){int a=E[k].first,b=E[k].second;I.r2.push_back(lin(a,2,b,-1));I.r2.push_back(lin(b,2,a,-1));}
  // note: sums i+j and values 2i-j are in different ranges (near 2N and near N), so they are kept in two separate lists
  if(useShort){for(size_t k=0;k<E.size();k++){int a=E[k].first,b=E[k].second;I.r3.push_back({lin(b,1,a,-1),(k%2==0)?1:-1});}
    for(int t=0;t<2*s;t++){int c=(t<s)?1:-1;int p=sp(t),q=sp(t)+1;I.r3.push_back({var(p),c});I.r3.push_back({var(q),c});I.r3.push_back({lin(p,1,q,1),c});
      I.r4.push_back(lin(p,1,q,-1));I.r4.push_back(lin(p,2,q,1));I.r4.push_back(lin(p,1,q,2));}}
  return I;}
static Items IT;
static bool forbidden(const St&S){
  vector<pair<Fm,Fm>> ed;for(auto&e:E){Fm a=red(S,var(e.first)),b=red(S,var(e.second));if(isz(sub(a,b)))return true;if(lessF(b,a))swap(a,b);ed.push_back({a,b});}
  for(size_t i=0;i<ed.size();i+=2)for(size_t j=1;j<ed.size();j+=2)if(isz(sub(ed[i].first,ed[j].first))&&isz(sub(ed[i].second,ed[j].second)))return true;
  if(useShort){vector<array<Fm,3>> T;for(int t=0;t<2*s;t++){int p=sp(t),q=p+1;Fm a=red(S,var(p)),b=red(S,var(q)),c=sum(a,b);if(isz(a)||isz(b)||isz(c))return true;array<Fm,3> z={sgn(a),sgn(b),sgn(c)};sort(z.begin(),z.end(),lessF);T.push_back(z);}
    for(int i=0;i<s;i++)for(int j=s;j<2*s;j++){bool eq=true;for(int k=0;k<3;k++)eq&=isz(sub(T[i][k],T[j][k]));if(eq)return true;}}
  return false;}
// class structure of a list of forms (exact)
static vector<vector<int>> classes(const St&S,const vector<Fm>&v,bool upToSign,bool skipZero,vector<Fm>&R){R.clear();for(auto&f:v){Fm g=red(S,f);if(upToSign)g=sgn(g);R.push_back(g);}
  vector<int> o;for(size_t i=0;i<v.size();i++){if(skipZero&&isz(R[i]))continue;o.push_back(i);}sort(o.begin(),o.end(),[&](int a,int b){return lessF(R[a],R[b]);});
  vector<vector<int>> C;for(size_t i=0;i<o.size();){size_t j=i;while(j<o.size()&&isz(sub(R[o[j]],R[o[i]])))j++;C.push_back(vector<int>(o.begin()+i,o.begin()+j));i=j;}return C;}
static map<vector<ll>,int> memo; static long nodes=0; static vector<St> leaves; static vector<vector<int>> group;
static vector<ll> key(const St&S){vector<ll> k;for(auto&r:S.rows)for(auto&q:r){k.push_back(q.n);k.push_back(q.d);}k.push_back(S.rows.size());return k;}
// canonical form: the smallest key among the images of the space under the symmetries of the cycles
static vector<ll> canon(const St&S){const int R=S.rows.size();vector<ll> best;Q M[MV][MV];int ord[MV];
  for(auto&g:group){for(int r=0;r<R;r++)for(int i=0;i<V;i++)M[r][g[i]]=S.rows[r][i];
    int rk=0;for(int r=0;r<R;r++)ord[r]=r;
    for(int c=0;c<V&&rk<R;c++){int p=-1;for(int r=rk;r<R;r++)if(M[ord[r]][c].n){p=r;break;}if(p<0)continue;swap(ord[p],ord[rk]);Q*P=M[ord[rk]];
      if(!(P[c].n==1&&P[c].d==1)){Q k=inv(P[c]);for(int i=c;i<V;i++)if(P[i].n)P[i]=P[i]*k;}
      for(int r=0;r<R;r++)if(r!=rk){Q*Z=M[ord[r]];if(Z[c].n){Q k=Z[c];for(int i=c;i<V;i++)if(P[i].n)Z[i]=Z[i]-k*P[i];}}rk++;}
    if(rk!=R)die("bad symmetry");
    int cmp=best.empty()?-1:0;for(int r=0,t=0;r<R&&!cmp;r++)for(int i=0;i<V;i++,t+=2){const Q&q=M[ord[r]][i];if(q.n!=best[t]){cmp=q.n<best[t]?-1:1;break;}if(q.d!=best[t+1]){cmp=q.d<best[t+1]?-1:1;break;}}
    if(cmp<0){best.clear();for(int r=0;r<R;r++)for(int i=0;i<V;i++){best.push_back(M[ord[r]][i].n);best.push_back(M[ord[r]][i].d);}best.push_back(R);}}
  return best;}
// compact storage of a key: one byte for a small number, nine bytes otherwise
static string pack(const vector<ll>&k){string o;for(size_t i=0;i+1<k.size();i++){ll x=k[i];if(x>-127&&x<=127)o.push_back((char)x);else{o.push_back((char)-128);for(int b=0;b<8;b++)o.push_back((char)(((unsigned long long)x)>>(8*b)));}}return o;}
static St unpack(const string&o){vector<ll> k;for(size_t p=0;p<o.size();){signed char c=o[p++];if(c!=-128)k.push_back(c);else{unsigned long long x=0;for(int b=0;b<8;b++)x|=(unsigned long long)(unsigned char)o[p++]<<(8*b);k.push_back((ll)x);}}
  St S;for(size_t t=0;t<k.size();t+=2*V){Fm f(V);int pv=-1;for(int i=0;i<V;i++){f[i].n=k[t+2*i];f[i].d=k[t+2*i+1];if(pv<0&&f[i].n)pv=i;}S.rows.push_back(f);S.piv.push_back(pv);}return S;}
// expand(S): 0 = forbidden, 1 = leaf (every rule holds), 2 = the necessary choices are in best
static int expand(const St&S,vector<Fm>&best){best.clear();
  if(forbidden(S))return 0;
  // collect the possible branchings, keep the one with fewest options
  bool have=false;vector<Fm> R;
  // keep only the options that lead to an allowed state; choose the condition with fewest of them
  vector<vector<Fm>> conds;
  auto consider0=[&](vector<Fm> opts){if(have&&best.empty())return;vector<Fm> ok;for(auto&f:opts){St T;if(!add(S,f,T))continue;if(forbidden(T))continue;ok.push_back(f);if(have&&ok.size()>=best.size())return;}best=ok;have=true;};
  auto consider=[&](vector<Fm> opts){conds.push_back(opts);};
  // R2: sums and reflections are two separate lists
  {vector<Fm> sums(IT.r2.begin(),IT.r2.begin()+E.size()),refl(IT.r2.begin()+E.size(),IT.r2.end());
   for(auto*L:{&sums,&refl}){auto C=classes(S,*L,false,false,R);vector<int> odd;for(size_t c=0;c<C.size();c++)if(C[c].size()%2)odd.push_back(c);
     for(int a:odd){vector<Fm> o;for(int b:odd)if(b!=a)o.push_back(sub((*L)[C[a][0]],(*L)[C[b][0]]));consider(o);}}}
  if(useShort){ // R3
    vector<Fm> L;vector<int> col;for(auto&x:IT.r3){L.push_back(x.first);col.push_back(x.second);}auto C=classes(S,L,true,false,R);
    vector<int> net(C.size(),0);for(size_t c=0;c<C.size();c++)for(int i:C[c])net[c]+=col[i];
    for(size_t a=0;a<C.size();a++)if(net[a]){vector<Fm> o;for(size_t b=0;b<C.size();b++)if(net[b]*net[a]<0){o.push_back(sub(L[C[a][0]],L[C[b][0]]));o.push_back(sum(L[C[a][0]],L[C[b][0]]));}consider(o);}
    // R4
    auto D=classes(S,IT.r4,true,true,R);vector<int> odd;for(size_t c=0;c<D.size();c++)if(D[c].size()%2)odd.push_back(c);
    for(int a:odd){vector<Fm> o;o.push_back(IT.r4[D[a][0]]);for(int b:odd)if(b!=a){o.push_back(sub(IT.r4[D[a][0]],IT.r4[D[b][0]]));o.push_back(sum(IT.r4[D[a][0]],IT.r4[D[b][0]]));}consider(o);}
  }
  // conditions with few options first: the filtered count can only be smaller
  sort(conds.begin(),conds.end(),[](const vector<Fm>&a,const vector<Fm>&b){return a.size()<b.size();});
  for(auto&o:conds){if(have&&o.size()==0)break;consider0(o);if(have&&best.size()<=1)break;}
  return have?2:1;}
static void rec(const St&S){nodes++;vector<Fm> best;int e=expand(S,best);if(e==0)return;if(e==1){leaves.push_back(S);return;}
  for(auto&f:best){St T;if(!add(S,f,T))continue;auto k=canon(T);if(!memo.emplace(k,1).second)continue;rec(T);}}
// expand1: the same as expand, for stage 1 only (no short triples), with a faster exact test of the forbidden choices.
// W[v] is the reduced form of the variable v. Adding the equation f = 0 makes a form g vanish exactly when g is a multiple
// of f, that is when g is 0 or has the direction of f (the form divided by its first nonzero coefficient).
static Fm dirn(Fm f){int c=0;while(c<V&&!f[c].n)c++;if(c==V)return f;if(f[c].n==1&&f[c].d==1)return f;Q k=inv(f[c]);for(int i=c;i<V;i++)if(f[i].n)f[i]=f[i]*k;return f;}
static inline bool same(const Fm&a,const Fm&b){for(int i=0;i<V;i++)if(a[i].n!=b[i].n||a[i].d!=b[i].d)return false;return true;}
static int expand1(const St&S,vector<Fm>&best){best.clear();const int m=E.size();static thread_local Fm W[MV],D[MV][MV];static thread_local char Z[MV][MV];
  for(int v=0;v<V;v++){W[v]=Fm(V,Q(0));W[v][v]=Q(1);}
  for(size_t r=0;r<S.rows.size();r++){int p=S.piv[r];W[p]=Fm(V,Q(0));for(int i=0;i<V;i++)if(i!=p&&S.rows[r][i].n)W[p][i]=Q(0)-S.rows[r][i];}
  for(int a=0;a<V;a++)for(int b=0;b<V;b++){if(b<a){D[a][b]=D[b][a];Z[a][b]=Z[b][a];continue;}D[a][b]=dirn(sub(W[a],W[b]));Z[a][b]=isz(D[a][b]);}
  // zero(a,b,f): do the positions a and b become equal once f = 0 is added? (f = null: are they equal now?)
  auto bad=[&](const Fm*f){auto zero=[&](int a,int b){return Z[a][b]||(f&&same(D[a][b],*f));};
    for(auto&e:E)if(zero(e.first,e.second))return true;
    for(int i=0;i<m;i+=2)for(int j=1;j<m;j+=2){int a=E[i].first,b=E[i].second,c=E[j].first,d=E[j].second;if((zero(a,c)&&zero(b,d))||(zero(a,d)&&zero(b,c)))return true;}
    return false;};
  if(bad(nullptr))return 0;
  bool have=false;vector<vector<Fm>> conds;
  for(int w=0;w<2;w++){vector<Fm> L;for(auto&e:E){const Fm&A=W[e.first],&B=W[e.second];if(w==0)L.push_back(sum(A,B));else{L.push_back(sub(sum(A,A),B));L.push_back(sub(sum(B,B),A));}}
    vector<int> cnt(L.size(),0);vector<int> odd;for(size_t i=0;i<L.size();i++){size_t j=0;while(j<i&&!same(L[j],L[i]))j++;cnt[j]++;}
    for(size_t i=0;i<L.size();i++)if(cnt[i]%2)odd.push_back(i);
    for(int a:odd){vector<Fm> o;for(int b:odd)if(b!=a){Fm f=dirn(sub(L[a],L[b]));bool dup=false;for(auto&x:o)if(same(x,f)){dup=true;break;}if(!dup)o.push_back(f);}conds.push_back(o);}}
  sort(conds.begin(),conds.end(),[](const vector<Fm>&a,const vector<Fm>&b){return a.size()<b.size();});
  for(auto&o:conds){vector<Fm> ok;bool more=false;for(auto&f:o){if(bad(&f))continue;ok.push_back(f);if(have&&ok.size()>=best.size()){more=true;break;}}if(!more){best=ok;have=true;}if(have&&best.size()<=1)break;}
  return have?2:1;}
// Below the last stored level: plain search, nothing is remembered. Repeats cost time only; no state can be missed.
static int CUT=99; static atomic<long> deep{0};
static void dive(const St&S,vector<St>&out){deep++;vector<Fm> best;int e=expand1(S,best);if(e==0)return;if(e==1){out.push_back(S);return;}for(auto&f:best){St T;if(add(S,f,T))dive(T,out);}}
// Stage 1, level by level. A choice adds exactly one independent equation, so all states of a level have the same rank and
// a state can only be met again inside the same level: removing repeats level by level removes them all.
static unordered_set<string> lseen;
static void levels(){vector<string> cur(1);int lev=0;
  while(!cur.empty()){unordered_set<string> nxt;mutex mx;atomic<size_t> at{0};long lf=0;auto t0=chrono::steady_clock::now();
    auto work=[&](){vector<Fm> best;while(true){size_t i=at++;if(i>=cur.size())break;St S=unpack(cur[i]);int e=expand1(S,best);if(e==0)continue;
        if(e==1){lock_guard<mutex> g(mx);leaves.push_back(S);lf++;continue;}
        if(lev>=CUT){vector<St> out;for(auto&f:best){St T;if(add(S,f,T))dive(T,out);}if(!out.empty()){lock_guard<mutex> g(mx);for(auto&T:out)if(lseen.insert(pack(canon(T))).second){leaves.push_back(T);lf++;}}continue;}
        vector<string> ch;for(auto&f:best){St T;if(!add(S,f,T))continue;ch.push_back(pack(canon(T)));}
        lock_guard<mutex> g(mx);for(auto&c:ch)nxt.insert(move(c));}};
    vector<thread> th;for(int k=0;k<2;k++)th.emplace_back(work);for(auto&t:th)t.join();
    nodes+=cur.size();printf("  level %d: %zu states, %ld leaves, %.0fs\n",lev,cur.size(),lf,chrono::duration<double>(chrono::steady_clock::now()-t0).count());fflush(stdout);
    vector<string>().swap(cur);cur.reserve(nxt.size());while(!nxt.empty())cur.push_back(move(nxt.extract(nxt.begin()).value()));lev++;}}
// Stage 2 by matchings. R3 says that the red items (edge lengths |x_b - x_a| of red edges, sides p, q, p+q of red short
// triples) and the blue items can be paired with equal values. Short sides are positive (p, q > 0 for a real triple), so
// a pair of two short sides gives one equation; a pair involving an edge length gives two choices of sign.
// Every real solution satisfies the equations of at least one complete matching, so the enumeration is complete.
static vector<Fm> RI,BI; static vector<char> RE,BE; static vector<St> matched; static long mnodes=0;
static set<pair<vector<ll>,vector<char>>> mseen; // (space, used blue items); the red item is known from the number used
static void match(const St&S,int r,vector<char>&used){if(!mseen.insert({key(S),used}).second)return;mnodes++;if(forbidden(S))return;
  if(r==(int)RI.size()){matched.push_back(S);return;}
  // if this item already equals an unused blue item everywhere, pairing the two loses nothing (exchange argument)
  for(size_t b=0;b<BI.size();b++)if(!used[b]){bool eq=isz(red(S,sub(RI[r],BI[b])));if(!eq&&(RE[r]||BE[b]))eq=isz(red(S,sum(RI[r],BI[b])));if(eq){used[b]=1;match(S,r+1,used);used[b]=0;return;}}
  for(size_t b=0;b<BI.size();b++){if(used[b])continue;
    vector<Fm> eq;eq.push_back(sub(RI[r],BI[b]));if(RE[r]||BE[b])eq.push_back(sum(RI[r],BI[b]));
    for(auto&f:eq){Fm g=red(S,f);St T;if(isz(g))T=S;else if(!add(S,f,T))continue;used[b]=1;match(T,r+1,used);used[b]=0;}}}
static vector<St> stage2(const St&S0){RI.clear();BI.clear();RE.clear();BE.clear();
  for(size_t k=0;k<E.size();k++){Fm f=lin(E[k].second,1,E[k].first,-1);if(k%2==0){RI.push_back(f);RE.push_back(1);}else{BI.push_back(f);BE.push_back(1);}}
  for(int t=0;t<2*s;t++){int p=sp(t),q=p+1;for(Fm f:{var(p),var(q),lin(p,1,q,1)}){if(t<s){RI.push_back(f);RE.push_back(0);}else{BI.push_back(f);BE.push_back(0);}}}
  matched.clear();mseen.clear();mnodes=0;vector<char> used(BI.size(),0);match(S0,0,used);
  // the same space can come from several matchings
  map<vector<ll>,St> u;for(auto&T:matched)u[key(T)]=T;vector<St> out;for(auto&x:u)out.push_back(x.second);return out;}
static bool doubled(const St&S){map<pair<vector<ll>,vector<ll>>,int> c;for(auto&e:E){Fm a=red(S,var(e.first)),b=red(S,var(e.second));if(lessF(b,a))swap(a,b);vector<ll> x,y;for(auto&q:a){x.push_back(q.n);x.push_back(q.d);}for(auto&q:b){y.push_back(q.n);y.push_back(q.d);}c[{x,y}]++;}for(auto&z:c)if(z.second%2)return false;return true;}
// dimension of the solution space, minus the shift of the edge positions
static int dim(const St&S){return V-(int)S.rows.size()-1;}
// one isolated solution, as integers, written in a canonical way
static string show(const St&S){vector<int> isp(V,0);for(int c:S.piv)isp[c]=1;vector<int> fr;for(int i=0;i<V;i++)if(!isp[i])fr.push_back(i);
  if(fr.size()!=2)return "dimension "+to_string(fr.size()-1);
  // general solution: free variables f0,f1; the shift direction has all edge variables equal and short variables 0
  vector<vector<Q>> B;for(int f:fr){vector<Q> x(V,Q(0));x[f]=Q(1);for(size_t r=0;r<S.rows.size();r++)x[S.piv[r]]=Q(0)-S.rows[r][f];B.push_back(x);}
  vector<Q> x=B[0];{bool t=true;for(int i=0;i<2*l;i++)t&=x[i]==x[0];for(int i=2*l;i<V;i++)t&=x[i].n==0;if(t)x=B[1];}
  Q x0=x[0];for(int i=0;i<2*l;i++)x[i]=x[i]-x0;int f=0;while(f<V&&!x[f].n)f++;Q k=inv(x[f]);for(auto&q:x)q=q*k;
  ll D=1;vector<pair<ll,ll>> rr;for(auto&q:x){auto t=rat(q);rr.push_back(t);D=D/__gcd(D,t.second)*t.second;}vector<ll> z;for(auto&t:rr)z.push_back(t.first*(D/t.second));ll g=0;for(ll w:z)g=__gcd(g,llabs(w));for(ll&w:z)w/=g;
  string b;for(int h=0;h<4;h++){vector<ll> y=z;if(h&1)for(ll&w:y)w=-w;ll mn=*min_element(y.begin(),y.begin()+2*l);vector<pair<ll,ll>> Rd[2],Sh[2];
    for(size_t k=0;k<E.size();k++){ll a=y[E[k].first]-mn,c=y[E[k].second]-mn;Rd[(k%2)^(h>>1)].push_back({min(a,c),max(a,c)});}
    if(useShort)for(int t=0;t<2*s;t++){ll p=llabs(y[sp(t)]),q=llabs(y[sp(t)+1]),r=llabs(y[sp(t)]+y[sp(t)+1]);ll w[3]={p,q,r};sort(w,w+3);Sh[(t<s?0:1)^(h>>1)].push_back({w[0],w[1]});}
    string o;for(int w=0;w<2;w++){sort(Rd[w].begin(),Rd[w].end());sort(Sh[w].begin(),Sh[w].end());o+=w?" | blue":"red";for(auto&e:Rd[w])o+=" "+to_string(e.first)+"-"+to_string(e.second);for(auto&e:Sh[w])o+=" ("+to_string(e.first)+","+to_string(e.second)+")";}
    if(b.empty()||o<b)b=o;}
  return b;}

static vector<St> SL; static string NM;
static void setup(const string&nm){vector<int> P;{stringstream ss(nm);string t;while(getline(ss,t,'+'))P.push_back(atoi(t.c_str())/2);}
  E.clear();int o=0;vector<int> off;for(int k:P){off.push_back(o);for(int i=0;i<2*k;i++)E.push_back({o+i,o+(i+1)%(2*k)});o+=2*k;}
  V=2*l;useShort=false;IT=items();vector<int> id(V);iota(id.begin(),id.end(),0);vector<vector<int>> gen;
  for(size_t j=0;j<P.size();j++){int k=2*P[j];auto g=id;for(int i=0;i<k;i++)g[off[j]+i]=off[j]+(i+2)%k;gen.push_back(g);g=id;for(int i=0;i<k;i++)g[off[j]+i]=off[j]+(k+1-i)%k;gen.push_back(g);
    if(j&&P[j]==P[j-1]){g=id;for(int i=0;i<k;i++){g[off[j]+i]=off[j-1]+i;g[off[j-1]+i]=off[j]+i;}gen.push_back(g);}}
  set<vector<int>> gr{id};vector<vector<int>> q{id};for(size_t a=0;a<q.size();a++)for(auto&g:gen){vector<int> h(V);for(int i=0;i<V;i++)h[i]=g[q[a][i]];if(gr.insert(h).second)q.push_back(h);}group=q;}
int main(int c,char**v){l=atoi(v[1]);s=atoi(v[2]);NM=v[3];if(c>4)CUT=atoi(v[4]);setup(NM);auto t0=clock();
  memo.clear();leaves.clear();nodes=0;levels();vector<St> L=leaves;long n1=nodes;
  int nd=0;for(auto&x:L)nd+=doubled(x);
  printf("  searched below the last level: %ld states\n",deep.load());printf("cycles %s: %ld states, %zu edge solutions (doubled %d)\n",NM.c_str(),n1,L.size(),nd);
  for(auto&x:L)if(!doubled(x))printf("EDGES %s\n",show(x).c_str());
  vector<char> dbl;for(auto&x:L)dbl.push_back(doubled(x));
  int Vl=V;V=2*l+4*s;useShort=true;IT=items();group={vector<int>(V)};iota(group[0].begin(),group[0].end(),0);set<string> fin,done;long n2=0;
  for(size_t li=0;li<L.size();li++){const St&X=L[li];if(dbl[li])continue;{V=Vl;useShort=false;string t=show(X);V=2*l+4*s;useShort=true;if(t.rfind("dimension",0)!=0&&!done.insert(t).second)continue;}St T;for(auto&r:X.rows){Fm f=F0();for(int i=0;i<Vl;i++)f[i]=r[i];St U;add(T,f,U);T=U;}
    vector<St> M=stage2(T);memo.clear();leaves.clear();nodes=0;for(auto&W:M)rec(W);n2+=nodes;for(auto&U:leaves){auto t=show(U);bool d=doubled(U);if(fin.insert(t).second)printf("COMPLETE %s%s\n",t.c_str(),d?" (doubled)":"");}}
  printf("STATUS done %s: stage 2 %ld nodes, %.0fs of computing, no overflow\n",NM.c_str(),n2,(double)(clock()-t0)/CLOCKS_PER_SEC);}
