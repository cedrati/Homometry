// Pairs (A,B) with a given family of unmatched triples, for any number of parameters. A family is a cone of A-gap
// vectors given by its extreme rays; positions are integer combinations of the A-gaps. The search goes from the two
// ends inwards (ends lemma, note 16). When a comparison is not constant inside the cone, the cone is cut in three parts:
// positive, negative, and zero (one dimension less), so that no special direction is left aside.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef unsigned long long ull; static int m,G; typedef array<int,12> P; typedef array<ll,12> R; struct Cone{vector<R> r;vector<P> h;auto begin()const{return r.begin();}auto end()const{return r.end();}size_t size()const{return r.size();}};
static Cone C; static ll cuts; struct Split{P f;}; static ll dot(const P&f,const R&r){ll s=0;for(int i=0;i<12;i++)s+=(ll)f[i]*r[i];return s;}
static P operator+(P x,const P&y){for(int i=0;i<12;i++)x[i]+=y[i];return x;} static P operator-(P x,const P&y){for(int i=0;i<12;i++)x[i]-=y[i];return x;}
static const P O0{};
static int sg(const P&f){bool p=false,q=false;for(auto&r:C){ll d=dot(f,r);p|=d>0;q|=d<0;}if(p&&q)throw Split{f};return p-q;}
static int cmp(const P&x,const P&y){return sg(x-y);}
// Constraints of the cone: the A-gaps and the earlier cuts. A ray is extreme when its set of zero constraints is maximal.
static void prune(Cone&z){sort(z.r.begin(),z.r.end());z.r.erase(unique(z.r.begin(),z.r.end()),z.r.end());size_t n=z.r.size(),h=z.h.size();if(h>512){puts("TOO MANY CUTS");exit(1);}vector<bitset<512>> b(n);for(size_t i=0;i<n;i++)for(size_t k=0;k<h;k++)if(!dot(z.h[k],z.r[i]))b[i][k]=1;
 vector<R> o;for(size_t i=0;i<n;i++){bool ok=true;for(size_t j=0;j<n&&ok;j++)if(j!=i&&(b[i]&~b[j]).none())ok=false;if(ok)o.push_back(z.r[i]);}z.r.swap(o);
 vector<P> g;for(auto&f:z.h){bool nz=false,ze=false;for(auto&r:z.r){ll d=dot(f,r);nz|=d!=0;ze|=!d;}if(nz&&ze)g.push_back(f);}z.h.swap(g);}
static void parts(const Cone&c,const P&f,Cone o[3]){vector<ll> l;for(auto&r:c)l.push_back(dot(f,r));Cone z;z.h=c.h;for(size_t i=0;i<c.size();i++)if(!l[i])z.r.push_back(c.r[i]);
 for(size_t i=0;i<c.size();i++)for(size_t j=0;j<c.size();j++)if(l[i]>0&&l[j]<0){ll a=l[i],b=-l[j],g=__gcd(a,b);a/=g;b/=g;R r{};ll h=0;__int128 v[40];for(int x=0;x<12;x++){v[x]=(__int128)b*c.r[i][x]+(__int128)a*c.r[j][x];if(v[x]>(__int128)1e15){puts("OVERFLOW");exit(1);}r[x]=v[x];h=__gcd(h,r[x]);}for(auto&x:r)x/=h;z.r.push_back(r);}
 o[2]=z;o[0]=z;o[1]=z;o[0].h.push_back(f);o[1].h.push_back(O0-f);for(size_t i=0;i<c.size();i++){if(l[i]>0)o[0].r.push_back(c.r[i]);if(l[i]<0)o[1].r.push_back(c.r[i]);}for(int t=0;t<3;t++)prune(o[t]);}
static vector<pair<P,P>> tr[2]; static vector<P> side; static P N,K; static vector<P> occ[2],done; static ll nodes,prn,wk,LIM=2000000; static size_t mxr; static map<int,ll> found; static bool shown; static int curid;
static bool in(int s,const P&x){for(auto&y:occ[s])if(cmp(x,y)==0)return true;return false;}
static int at(int s,const P&x,bool&kn){if(sg(x)<0||cmp(x,N)>0)return 0;if(cmp(x,K)>0&&cmp(N-x,K)>0){kn=false;return 0;}return in(s,x);}
static int g(const P&p,const P&q){int r=0;for(int s=0;s<2;s++)for(auto&t:tr[s])if((cmp(p,t.first)==0&&cmp(q,t.second)==0)||(cmp(p,t.second)==0&&cmp(q,t.first)==0))r+=s?-1:1;return cmp(p,q)==0?2*r:r;}
static int want(const P&u,const P&v){int z=sg(v);if(!z)return 0;int w=cmp(v,u);if(!w)return 0;if(z<0)return g(O0-v,u);if(w<0)return g(v,u-v);return g(u,v-u);}
static bool eq(const P&x,const P&y){for(auto&r:C)if(dot(x,r)!=dot(y,r))return false;return true;}
static void uniq(vector<P>&v){vector<P> o;for(auto&x:v){bool f=false;for(auto&y:o)if(eq(x,y)){f=true;break;}if(!f)o.push_back(x);}v.swap(o);}
static void tv(const P&u,vector<P>&vs){for(int s=0;s<2;s++)for(auto&t:tr[s])for(int h=0;h<2;h++){const P&p=h?t.second:t.first,&q=h?t.first:t.second;if(eq(p+q,u))vs.push_back(p);if(eq(p,u)){vs.push_back(p+q);vs.push_back(O0-q);}}}
static bool slc(const P&i){P u=N-i;if(sg(u)<=0)return true;vector<P> cs[2],vs;for(int s=0;s<2;s++)for(auto&c:occ[s])if(cmp(c,i)<=0){bool k=true;int e=at(s,c+u,k);if(!k)return true;if(e)cs[s].push_back(c);}
 for(int s=0;s<2;s++)for(auto&c:cs[s])for(auto&x:occ[s]){vs.push_back(x-c);vs.push_back(c+u-x);}tv(u,vs);uniq(vs);
 for(auto&v:vs){int t=0;bool k=true;for(int s=0;s<2&&k;s++)for(auto&c:cs[s]){t+=(s?-1:1)*(at(s,c+v,k)+at(s,c+u-v,k));if(!k)break;}if(k&&t!=want(u,v))return false;}return true;}
// polynomials with exponents taken modulo the relations of the cone: key = values on the rays
typedef vector<ll> Key; typedef map<Key,pair<ll,P>> Pol; static Key ky(const P&f){Key k;for(auto&r:C)k.push_back(dot(f,r));return k;}
static void ad(Pol&p,const P&f,ll w){auto k=ky(f);auto it=p.find(k);if(it==p.end())p[k]={w,f};else if(!(it->second.first+=w))p.erase(it);}
static Pol mul(const Pol&a,const Pol&b,ll s,Pol r=Pol()){for(auto&x:a)for(auto&y:b)ad(r,x.second.second+y.second.second,s*x.second.first*y.second.first);return r;}
static array<Pol,5> row(const P&i){array<Pol,5> r;P u=N-i;for(int s=0;s<2;s++)for(auto&c:occ[s])if(cmp(c,i)<=0&&in(s,c+u)){ad(r[2*s],O0-c,s?-1:1);ad(r[2*s+1],c-i,s?-1:1);}vector<P> vs;tv(u,vs);uniq(vs);for(auto&v:vs){int w=want(u,v);if(w)ad(r[4],v,w);}return r;}
// a polynomial that is not zero stays non zero at every point of the cone as soon as its top exponent is unique there
static ll fbr=0;
static bool surely(const Pol&d){if(d.empty())return false;
 // it is enough to find one exponent that is never equal to another one inside the cone
 size_t R0=C.size();size_t tried=0;for(auto&x:d){if(++tried>400)break;bool ok=true;for(auto&y:d)if(&x!=&y){bool p=false,q=false;for(size_t r=0;r<R0;r++){p|=x.first[r]>y.first[r];q|=x.first[r]<y.first[r];}if(p&&q){ok=false;break;}}if(ok)return true;}
 fbr++;return false;} // undecided: the branch is kept
static const ull MP=(1ull<<61)-1;static ull mm(ull a,ull b){__uint128_t t=(__uint128_t)a*b;ull r=(ull)(t&MP)+(ull)(t>>61);return r>=MP?r-MP:r;}
static ull pw(ull a,ull e){ull r=1;for(;e;e>>=1,a=mm(a,a))if(e&1)r=mm(r,a);return r;}
static ull ev(const P&f){ull r=1;int j=0;for(auto&x:C){ll e=dot(f,x);ull g=(1234567890123456789ull+987654321987654321ull*(ull)++j)%MP;r=mm(r,pw(g,e>=0?e:(ull)(MP-1)-(ull)(-e)));}return r;}
static ull evp(const Pol&p){ull r=0;for(auto&x:p){ll w=x.second.first;r=(r+mm(w>0?w:MP-(ull)(-w),ev(x.second.second)))%MP;}return r;} // only a filter: every candidate kept is checked exactly
// Note 17, section 1: all the equations S_m A + S'_m A* - R_m B - R'_m B* = T_m must be compatible. Gaussian elimination modulo a
// prime suggests which equations contradict each other; the contradiction is then written with exact polynomials: factors
// c_i with sum c_i (S,S',-R,-R')_i = 0 and D = sum c_i T_i. The branch is dropped only if D is not zero at every point of the cone.
static Pol det(const vector<vector<const Pol*>>&M,bool&big){size_t n=M.size();if(!n){Pol o;ad(o,O0,1);return o;}Pol r;for(size_t j=0;j<n&&!big;j++)if(!M[0][j]->empty()){vector<vector<const Pol*>> N1;for(size_t i=1;i<n;i++){vector<const Pol*> v;for(size_t c=0;c<n;c++)if(c!=j)v.push_back(M[i][c]);N1.push_back(v);}Pol d=det(N1,big);if(d.size()*M[0][j]->size()>200000){big=true;return r;}r=mul(*M[0][j],d,j&1?-1:1,r);}return r;}
static ll toobig=0;
static bool compat(){ vector<P> dd; for(auto&i:done)if(sg(N-i)>0)dd.push_back(i); struct Ro{ull v[5];map<int,ull> c;}; vector<Ro> ech; vector<int> piv; vector<array<Pol,5>> w; int tries=0;
 for(size_t q=0;q<dd.size();q++){ w.push_back(row(dd[q])); bool e=true;for(int a=0;a<5;a++)e&=w[q][a].empty();if(e)continue; Ro r;for(int a=0;a<5;a++)r.v[a]=evp(w[q][a]);r.c[q]=1;
  for(size_t k=0;k<ech.size();k++){ull f=r.v[piv[k]];if(f){for(int a=0;a<5;a++)r.v[a]=(r.v[a]+MP-mm(f,ech[k].v[a]))%MP;for(auto&x:ech[k].c){ull&t=r.c[x.first];t=(t+MP-mm(f,x.second))%MP;}}}
  int c=0;while(c<4&&!r.v[c])c++;
  if(c<4){ull iv=pw(r.v[c],MP-2);for(auto&x:r.v)x=mm(x,iv);for(auto&x:r.c)x.second=mm(x.second,iv);for(size_t k=0;k<ech.size();k++){ull f=ech[k].v[c];if(f){for(int a=0;a<5;a++)ech[k].v[a]=(ech[k].v[a]+MP-mm(f,r.v[a]))%MP;for(auto&x:r.c){ull&t=ech[k].c[x.first];t=(t+MP-mm(f,x.second))%MP;}}}ech.push_back(r);piv.push_back(c);continue;}
  if(!r.v[4]||tries>=3)continue; tries++;
  vector<int> I;for(auto&x:r.c)if(x.second)I.push_back(x.first); int n=I.size()-1; if(n==0){if(surely(w[I[0]][4]))return false;continue;}
  // choose n columns
  for(int mask=0;mask<16;mask++)if(__builtin_popcount(mask)==n){ vector<int> co;for(int a=0;a<4;a++)if(mask>>a&1)co.push_back(a); bool big=false; vector<Pol> la; bool nz=false;
    for(int t=0;t<=n&&!big;t++){vector<vector<const Pol*>> M;for(int u=0;u<=n;u++)if(u!=t){vector<const Pol*> v;for(int a:co)v.push_back(&w[I[u]][a]);M.push_back(v);}Pol d=det(M,big);if(t&1)for(auto&x:d)x.second.first*=-1;nz|=!d.empty();la.push_back(d);}
    if(big){toobig++;break;} if(!nz)continue; bool ok=true; for(int a=0;a<4&&ok;a++){Pol z;for(int u=0;u<=n;u++)z=mul(la[u],w[I[u]][a],1,z);ok=z.empty();} if(!ok)continue; Pol D;for(int u=0;u<=n;u++)D=mul(la[u],w[I[u]][4],1,D); if(surely(D))return false; break; } }
 return true; }
// Note 17, section 2: let k be the first position where A is not symmetric, and suppose that B agrees with A, or with its
// mirror image, up to k. Then d (1 - y^k) E = y^k (T_k - S'_k T_0), with E = A - B (or A - B*) and d = A_k - A_(N-k).
// When the right side can be divided term by term, E is known; its coefficients must be -1, 0 or 1 and match the known positions.
// Closing rule. With J = (1 - y^k) E, a factor P0 = 1 + y^a + y^h such that P0* J = P0 (J - (1 - y^k) T_0) has the same ratio
// P*/P as the true factor. If moreover the unmatched triples are exactly those of P0 + Q0 and P0 - Q0 for some
// Q0 = 1 + y^b + y^(N-h), then A = P0 Q0 (uniqueness statement of the note), so the pair has 9 points: nothing more to search.
static ll closed=0;
typedef map<pair<Key,Key>,int> TM; static void kt2(TM&T,const P&p,const P&q,int w){Key a=ky(p),b=ky(q);if(b<a)swap(a,b);if(!(T[{a,b}]+=w))T.erase({a,b});}
static void tri9(TM&T,vector<P> v,int w){for(int i=0;i<9;i++)for(int j=0;j<9;j++)for(int k=0;k<9;k++)if(i!=j&&j!=k&&i!=k){P p=v[j]-v[i],q=v[k]-v[j];
   // order on the cone is not needed: use the first ray direction, then lexicographic order of the values
   Key a=ky(p),b=ky(q);Key z(a.size(),0);if(a>z&&b>z)kt2(T,p,q,w);}}
static void uniq2(vector<pair<P,P>>&v){vector<pair<P,P>> o;for(auto&x:v){bool f=false;for(auto&y:o)if(eq(x.first,y.first)&&eq(x.second,y.second))f=true;if(!f)o.push_back(x);}v.swap(o);}
static bool closes(const P&k,const Pol&J){ Pol T0=row(O0)[4],one; ad(one,O0,1);ad(one,k,-1); Pol M=mul(one,T0,-1); for(auto&x:J)ad(M,x.second.second,x.second.first); // M = J - (1-y^k) T0
 auto lt=[&](const P&x,const P&y){for(auto&r:C)if(dot(x,r)>dot(y,r))return false;return !eq(x,y);}; // x < y on the whole cone
 vector<P> S=side;uniq(S);vector<P> Hs=S;for(auto&x:S)Hs.push_back(N-x);vector<P> df;for(auto&x:J)for(auto&y:J)if(lt(O0,x.second.second-y.second.second))df.push_back(x.second.second-y.second.second);df.push_back(k);for(auto&x:done)if(!eq(x,O0))df.push_back(x);uniq(df);for(auto&x:df)Hs.push_back(x);uniq(Hs);vector<pair<P,P>> tri;ull vM=evp(M),vJ=evp(J);vector<P> as=S;for(auto&x:df)as.push_back(x);uniq(as);vector<ull> va,vi;for(auto&x:as){va.push_back(ev(x));vi.push_back(ev(O0-x));}for(auto&h:Hs){if(!lt(O0,h)||!lt(h,N))continue;ull vh=ev(h);for(size_t i=0;i<as.size();i++){ull p=(1+vh+va[i])%MP,q=(1+vh+mm(vh,vi[i]))%MP;if(mm(p,vM)==mm(q,vJ)&&lt(O0,as[i])&&lt(as[i],h))tri.push_back({h,as[i]});if(mm(q,vM)==mm(p,vJ)&&lt(O0,as[i])&&lt(as[i],h))tri.push_back({h,h-as[i]});}uniq2(tri);}
 TM F;for(int s=0;s<2;s++)for(auto&t:tr[s])kt2(F,t.first,t.second,s?-1:1);
 for(auto&t:tri){const P&h=t.first,&a=t.second;Pol p,q;ad(p,O0,1);ad(p,a,1);ad(p,h,1);ad(q,O0,1);ad(q,h-a,1);ad(q,h,1);if(!mul(p,M,-1,mul(q,J,1)).empty())continue;
  P H=N-h;for(auto&e:T0){P b=e.second.second-a;if(!lt(O0,b)||!lt(b,H))continue;vector<P> A,B;for(auto&x:{O0,a,h})for(auto&y:{O0,b,H}){A.push_back(x+y);B.push_back(x+(H-y));}TM T;tri9(T,A,1);tri9(T,B,-1);if(T==F)return true;TM U;for(auto&x:T)U[x.first]=-x.second;if(U==F)return true;}}
 return false;}
static ll etest=0;
// While B agrees with A (or with its mirror image) up to K, two equations of note 17 must be compatible:
// d (y^(-k) - 1) (T_m - S'_m T_0) = (S_m - S'_m) (T_k - S'_k T_0) for m = K, and T_m = S'_m T_0 before the first asymmetry.
static ll pairt=0;
static bool agree(){ bool id=true,mi=true; int d=0; P k{}; bool has=false; if(sg(K)==0)return true; if(cmp(K+K,N)>=0)return true;
 vector<P> dd=done; for(auto&i:dd){ if(sg(i)==0)continue; int a=in(0,i),b=in(0,N-i),c=in(1,i),e=in(1,N-i); id=id&&a==c&&b==e; mi=mi&&a==e&&b==c; if(!id&&!mi)return true; if(a!=b&&(!has||cmp(i,k)<0)){has=true;k=i;d=a-b;} }
 auto rhs=[&](const P&m,Pol&S,Pol&Sp){ S.clear();Sp.clear(); for(auto&c:occ[0])if(cmp(c,m)<=0&&in(0,c+(N-m))){ad(S,O0-c,1);ad(Sp,c-m,1);} Pol r=mul(Sp,row(O0)[4],-1); auto t=row(m)[4]; for(auto&x:t)ad(r,x.second.second,x.second.first); return r; };
 Pol S,Sp,S2,Sq; Pol rm=rhs(K,S,Sp); Pol df=S; for(auto&x:Sp)ad(df,x.second.second,-x.second.first);
 if(!has){ if(surely(rm)){pairt++;return false;} return true; }
 if(eq(k,K))return true; Pol rk=rhs(k,S2,Sq); Pol f;ad(f,O0-k,d);ad(f,O0,-d); Pol z=mul(df,rk,-1,mul(f,rm,1)); if(surely(z)){pairt++;return false;} return true; }
static bool diffok(){ int fl=-1,d=0; P k{}; bool id=true,mi=true; vector<P> dd=done; sort(dd.begin(),dd.end(),[](const P&x,const P&y){return cmp(x,y)<0;});
 for(auto&i:dd){ if(sg(i)==0)continue; if(cmp(i+i,N)>=0)return true; int a=in(0,i),b=in(0,N-i),c=in(1,i),e=in(1,N-i); id=id&&a==c&&b==e; mi=mi&&a==e&&b==c; if(!id&&!mi)return true; if(a!=b){k=i;d=a-b;fl=id?0:1;break;} }
 if(fl<0)return true;
 auto r0=row(O0),r=row(k); Pol Sp; // S'_k of A alone
 for(auto&c:occ[0])if(cmp(c,k)<=0&&in(0,c+(N-k)))ad(Sp,c-k,1);
 Pol rhs=mul(Sp,r0[4],-1); for(auto&x:r[4])ad(rhs,x.second.second,x.second.first);
 vector<pair<P,ll>> t; for(auto&x:rhs)t.push_back({x.second.second+k,d*x.second.first}); // jumps: E(x)-E(x-k)
 if(eq(k,K)||done.size()%8==0){Pol J;for(auto&x:t)ad(J,x.first,x.second);if(closes(k,J)){closed++;return false;}}
 // classes of jumps whose positions differ by a fixed integer multiple of k ; other alignments may only occur at some points
 struct Cl{int i;map<ll,ll> c;ll q;}; vector<Cl> cls; vector<char> us(t.size(),0);
 for(size_t i=0;i<t.size();i++)if(!us[i]){ Cl z;z.i=i;z.q=0; for(size_t j=i;j<t.size();j++)if(!us[j]){ P f=t[j].first-t[i].first; ll c=0; bool ok=true,first=true; for(auto&r:C){ll x=dot(f,r),y=dot(k,r); if(!y){if(x)ok=false;}else if(x%y)ok=false;else if(first){c=x/y;first=false;}else if(c!=x/y)ok=false; if(!ok)break;} if(ok&&!first){us[j]=1;z.c[c]+=t[j].second;z.q+=t[j].second;} } cls.push_back(z); }
 auto posi=[&](const Cl&z,ll c){P x=t[z.i].first;for(int h=0;h<12;h++)x[h]+=c*k[h];return x;};
 // whatever the alignments, E takes at a jump the value: partial sum of its class + partial sums of some other classes
 auto reach=[&](ll s,const vector<ll>&o,int lo,int hi){set<ll> v{s};for(ll x:o)if(x){set<ll> w=v;for(ll y:v)w.insert(y+x);v.swap(w);}for(ll x:v)if(x>=lo&&x<=hi)return true;return false;};
 if(cls.size()<=12)for(auto&z:cls){ vector<ll> tot; for(auto&w:cls)if(w.i!=z.i)tot.push_back(w.q); if(!reach(z.q,tot,0,0)){etest++;return false;}
   ll v=0; for(auto&e:z.c){ v+=e.second; if(llabs(v)<=1)continue; P x=posi(z,e.first); vector<ll> o; for(auto&w:cls)if(w.i!=z.i){ll p=0;for(auto&g:w.c)if(g.second&&cmp(posi(w,g.first),x)<=0)p+=g.second;o.push_back(p);} if(!reach(v,o,-1,1)){etest++;return false;} } }
 Pol E; for(auto&z:cls){ if(z.q)return true; if(z.c.rbegin()->first-z.c.begin()->first>3000)return true; ll v=0; for(ll c=z.c.begin()->first;c<z.c.rbegin()->first;c++){auto it=z.c.find(c);if(it!=z.c.end())v+=it->second; if(v)ad(E,posi(z,c),v);} }
 for(auto&x:E){ const P&p=x.second.second; bool nl=sg(p)<=0||cmp(p,K)<=0,nr=cmp(p,N)>=0||cmp(N-p,K)<=0; if(!nl&&!nr&&llabs(x.second.first)<2)continue; ll v=0; for(auto&y:E)if(cmp(y.second.second,p)==0)v+=y.second.first; if(llabs(v)>1){etest++;return false;}
   if(nl||nr){ bool kn=true; int a=at(0,p,kn),b=at(1,fl?N-p:p,kn); if(kn&&a-b!=v){etest++;return false;} } }
 return true; }
static void fin(){vector<P> A[2];for(int s=0;s<2;s++){A[s]=occ[s];sort(A[s].begin(),A[s].end(),[](const P&x,const P&y){return cmp(x,y)<0;});}if(A[0].size()!=A[1].size())return;int n=A[0].size();bool e=true,f=true;for(int i=0;i<n;i++){e&=cmp(A[0][i],A[1][i])==0;f&=cmp(A[0][i],N-A[1][n-1-i])==0;}if(e||f)return;
 map<Key,int> D;for(int s=0;s<2;s++)for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)D[ky(A[s][j]-A[s][i])]+=s?-1:1;for(auto&x:D)if(x.second)return;
 map<pair<Key,Key>,int> T;auto kt=[&](const P&p,const P&q,int w){if(cmp(p,q)>0)T[{ky(q),ky(p)}]+=w;else T[{ky(p),ky(q)}]+=w;};for(int s=0;s<2;s++)for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)kt(A[s][j]-A[s][i],A[s][k]-A[s][j],s?-1:1);
 int mm=0;for(auto&x:T)mm+=max(0,x.second);for(int s=0;s<2;s++)for(auto&t:tr[s])kt(t.first,t.second,s?1:-1);for(auto&x:T)if(x.second)return;found[n]++;
 if(n>=10&&mm){printf("PAIR id %d n=%d m=%d rays %zu; first ray A=",curid,n,mm,C.size());R z{};for(auto&r:C)for(int i=0;i<12;i++)z[i]+=r[i];for(auto&x:A[0])printf("%lld ",dot(x,z));printf("B=");for(auto&x:A[1])printf("%lld ",dot(x,z));puts("");fflush(stdout);}}
// On a face of the cone, a triple of A may become equal to a triple of B. Then fewer than m triples are unmatched: covered
// by the smaller cases (0: congruent sets; 1 to 3: impossible, proved in Lean; 4 and 5: their own lists).
static ll smaller=0;
static bool common(){for(auto&a:tr[0])for(auto&b:tr[1])if((eq(a.first,b.first)&&eq(a.second,b.second))||(eq(a.first,b.second)&&eq(a.second,b.first))){smaller++;return true;}return false;}
static void rec(){if(++nodes>LIM)throw 1;mxr=max(mxr,C.size());bool have=false,last=false;P b{};
 try{for(auto&i:done)if(!slc(i))return;if(!compat()){prn++;return;}if(!agree())return;if(!diffok())return;
  if(last=false,true){auto cand=[&](const P&x){if(cmp(x,K)<=0||cmp(x+x,N)>0)return;if(!have||cmp(x,b)<0){b=x;have=true;}};
   for(auto&s:side)cand(N-s);for(int s=0;s<2;s++){vector<P> l,r;for(auto&x:occ[s])if(cmp(x+x,N)<=0)l.push_back(x);else r.push_back(N-x);for(auto&x:l)for(auto&y:r)cand(x+y);}}
  if(!have){P K0=K;K=N;bool ok=true;try{for(auto&i:done)if(!slc(i)){ok=false;break;}if(ok)fin();}catch(Split&){K=K0;throw;}K=K0;return;}
  last=cmp(b+b,N)==0;
 }catch(Split&s){cuts++;Cone c=C,o[3];parts(c,s.f,o);for(int h=0;h<3;h++){C=o[h];if(h==2&&common())continue;rec();}C=c;return;}
 P K0=K;size_t z0=occ[0].size(),z1=occ[1].size();done.push_back(b);K=b;
 for(int w=0;w<16;w++){int p=w&1,q=w>>1&1,r=w>>2&1,s=w>>3&1;if(last&&(p!=q||r!=s))continue;if(p)occ[0].push_back(b);if(q&&!last)occ[0].push_back(N-b);if(r)occ[1].push_back(b);if(s&&!last)occ[1].push_back(N-b);rec();occ[0].resize(z0);occ[1].resize(z1);}
 K=K0;done.pop_back();}
static void start(){try{N=side[0];for(auto&s:side)if(cmp(s,N)>0)N=s;}catch(Split&s){Cone c=C,o[3];parts(c,s.f,o);for(int h=0;h<3;h++){C=o[h];if(h==2&&common())continue;start();}C=c;return;}
 for(int s=0;s<2;s++)occ[s]={O0,N};K=O0;done={O0};rec();}
int main(int ac,char**av){if(ac>1)LIM=atoll(av[1]);int part=ac>2?atoi(av[2]):0,np=ac>3?atoi(av[3]):1;string l;int id=-1;map<int,array<ll,3>> st;map<int,ll> all;ll lim=0;auto t0=clock();
 while(getline(cin,l)){id++;if(id%np!=part)continue;curid=id;stringstream ss(l);int k,n;ss>>m>>k>>n;G=2*m;C.h.clear();for(int i=0;i<G;i++){P p{};p[i]=1;C.h.push_back(p);}C.r.assign(n,R{});for(auto&r:C.r)for(int i=0;i<G;i++)ss>>r[i];vector<int> bs(G);for(int&x:bs)ss>>x;auto sl=[&](int s){P p{};if(s%3==2){p[s/3*2]=1;p[s/3*2+1]=1;}else p[s/3*2+s%3]=1;return p;};
  tr[0].clear();tr[1].clear();side.clear();for(int i=0;i<m;i++){tr[0].push_back({sl(3*i),sl(3*i+1)});tr[1].push_back({sl(bs[2*i]),sl(bs[2*i+1])});}for(int i=0;i<3*m;i++)side.push_back(sl(i));nodes=0;mxr=0;found.clear();
  try{start();}catch(int){lim++;printf("LIMIT id %d dim %d\n",id,k);fflush(stdout);}st[k][0]++;st[k][1]+=nodes;st[k][2]=max(st[k][2],nodes);for(auto&x:found)all[x.first]+=x.second;
  if(ac>4){printf("id %d dim %d rays %d nodes %lld maxrays %zu cuts %lld",id,k,n,nodes,mxr,cuts);cuts=0;for(auto&x:found)printf(" n=%d(x%lld)",x.first,x.second);puts("");fflush(stdout);}}
 for(auto&x:st)printf("dim %d: families %lld nodes %lld max %lld\n",x.first,x.second[0],x.second[1],x.second[2]);printf("undecided, branch kept %lld\n",fbr);printf("too big %lld pair test %lld closed %lld difference test %lld smaller %lld limits %lld linear prunings %lld sizes:",toobig,pairt,closed,etest,smaller,lim,prn);for(auto&x:all)printf(" n=%d(x%lld)",x.first,x.second);printf(" %.1fs\n",(clock()-t0)/1e6);return lim?2:0;}
