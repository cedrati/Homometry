// Two-parameter families of unmatched triples. Gaps are linear forms a*s+b*t with s,t>0 in an open cone (d1,d2).
// All pairs (A,B) are searched from the two ends, positions being linear forms. By the ends lemma only the positions
// N-side and i+i' can be occupied. Whenever a comparison changes sign inside the cone, the cone is split; the ray of
// the split is written to rays.txt and treated separately as an isolated configuration.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; struct P{ll a,b;}; 
static P operator+(P x,P y){return{x.a+y.a,x.b+y.b};} static P operator-(P x,P y){return{x.a-y.a,x.b-y.b};}
static bool operator==(P x,P y){return x.a==y.a&&x.b==y.b;} static bool operator<(P x,P y){return x.a!=y.a?x.a<y.a:x.b<y.b;}
static P d1,d2; struct Split{P d;}; static ll dot(P f,P d){return f.a*d.a+f.b*d.b;}
static int sg(P f){ if(!f.a&&!f.b) return 0; ll x=dot(f,d1),y=dot(f,d2); int s=(x>0)-(x<0),t=(y>0)-(y<0); if(s*t<0){ P d{-f.b,f.a}; ll g=__gcd(llabs(d.a),llabs(d.b)); d.a/=g;d.b/=g; if(d.a<0||d.b<0){d.a=-d.a;d.b=-d.b;} throw Split{d}; } return s?s:t; }
static int cmp(P x,P y){return sg(x-y);}
static int m; static vector<pair<P,P>> tr[2]; static vector<P> side; static P N; static ll nodes,LIM=20000; static map<int,ll> found;
static vector<P> occ[2]; // occupied positions, all known, near either end
static P K; // everything at distance <=K from an end is known
static bool in(int s,P x){ for(P y:occ[s]) if(cmp(x,y)==0) return true; return false; }
static int at(int s,P x,bool&kn){ if(sg(x)<0||cmp(x,N)>0) return 0; if(cmp(x,K)>0&&cmp(N-x,K)>0){kn=false;return 0;} return in(s,x); }
static int g(P p,P q){ int r=0; for(int s=0;s<2;s++) for(auto&t:tr[s]) if((cmp(p,t.first)==0&&cmp(q,t.second)==0)||(cmp(p,t.second)==0&&cmp(q,t.first)==0)) r+=s?-1:1; return cmp(p,q)==0?2*r:r; }
static int want(P u,P v){ int z=sg(v); if(!z) return 0; int w=cmp(v,u); if(!w) return 0; if(z<0) return g(P{0,0}-v,u); if(w<0) return g(v,u-v); return g(u,v-u); }
static bool slc(P i){ P u=N-i; if(sg(u)<=0) return true; vector<P> cs[2]; vector<P> vs;
  for(int s=0;s<2;s++) for(P c:occ[s]) if(cmp(c,i)<=0){ bool k=true; int e=at(s,c+u,k); if(!k) return true; if(e) cs[s].push_back(c); }
  for(int s=0;s<2;s++) for(P c:cs[s]) for(P x:occ[s]){ vs.push_back(x-c); vs.push_back(c+u-x); }
  for(int s=0;s<2;s++) for(auto&t:tr[s]) for(int h=0;h<2;h++){ P p=h?t.second:t.first,q=h?t.first:t.second; if(cmp(p+q,u)==0) vs.push_back(p); if(cmp(p,u)==0){ vs.push_back(p+q); vs.push_back(P{0,0}-q);} }
  sort(vs.begin(),vs.end()); vs.erase(unique(vs.begin(),vs.end()),vs.end());
  for(P v:vs){ int t=0; bool k=true; for(int s=0;s<2&&k;s++) for(P c:cs[s]){ t+=(s?-1:1)*(at(s,c+v,k)+at(s,c+u-v,k)); if(!k) break; } if(k&&t!=want(u,v)) return false; }
  return true; }

// Linear test. The slice at N-m reads S_m A + S'_m A* - R_m B - R'_m B* = T_m, where the coefficients only use the
// positions at distance <= m from the ends. All these equations share the same unknowns A, A*, B, B*, so the system
// must be consistent; it is evaluated at a random point modulo a prime.
typedef unsigned long long ull; static const ull MP=(1ull<<61)-1; static ull mm(ull a,ull b){__uint128_t t=(__uint128_t)a*b;ull r=(ull)(t&MP)+(ull)(t>>61);return r>=MP?r-MP:r;}
static ull pw(ull a,ull e){ull r=1;for(;e;e>>=1,a=mm(a,a))if(e&1)r=mm(r,a);return r;}
static ull Y[2]={1234567890123456789ull%MP,987654321987654321ull%MP},Yi[2]; static ull ev(P x){ull r=1;for(int h=0;h<2;h++){ll e=h?x.b:x.a;r=mm(r,e>=0?pw(Y[h],e):pw(Yi[h],-e));}return r;}
typedef array<ull,5> Row; static vector<Row> ech; static vector<int> piv; static ll linp=0;
static FILE*cert=0; static vector<P> done;
static void dump(P last){ if(!cert) return; fprintf(cert,"PRUNE cone %lld %lld %lld %lld\n",d1.a,d1.b,d2.a,d2.b); fprintf(cert,"N %lld %lld\nTR",N.a,N.b); for(int s=0;s<2;s++) for(auto&t:tr[s]) fprintf(cert," %d %lld %lld %lld %lld",s?-1:1,t.first.a,t.first.b,t.second.a,t.second.b);
  for(int s=0;s<2;s++){ fprintf(cert,"\n%c",s?'B':'A'); for(P x:occ[s]) fprintf(cert," %lld %lld",x.a,x.b);} fprintf(cert,"\nM"); for(P x:done) fprintf(cert," %lld %lld",x.a,x.b); fprintf(cert,"\n"); }
static bool addrow(P i){ Row r{}; P u=N-i; if(sg(u)<=0) return true;
  for(int s=0;s<2;s++) for(P c:occ[s]) if(cmp(c,i)<=0){ P o=N-(i-c); if(!in(s,o)) continue;
     ull a=ev(P{0,0}-c),b=ev(P{0,0}-(i-c)); if(s){a=MP-a;b=MP-b;} r[2*s]=(r[2*s]+a)%MP; r[2*s+1]=(r[2*s+1]+b)%MP; }
  vector<P> vs; for(int s=0;s<2;s++) for(auto&t:tr[s]) for(int h=0;h<2;h++){ P p=h?t.second:t.first,q=h?t.first:t.second; if(cmp(p+q,u)==0) vs.push_back(p); if(cmp(p,u)==0){ vs.push_back(p+q); vs.push_back(P{0,0}-q);} }
  vector<P> vd; for(P v:vs){ bool f=false; for(P x:vd) if(cmp(x,v)==0) f=true; if(!f) vd.push_back(v); }
  for(P v:vd){ int w=want(u,v); if(w) r[4]=(r[4]+mm(w>0?w:MP+w,ev(v)))%MP; }
  for(size_t k=0;k<ech.size();k++){ ull f=r[piv[k]]; if(f) for(int c=0;c<5;c++) r[c]=(r[c]+MP-mm(f,ech[k][c]))%MP; }
  int c=0; while(c<4&&!r[c]) c++; if(c==4){ if(r[4]){linp++; dump(i); return false;} return true; }
  ull iv=pw(r[c],MP-2); for(auto&x:r) x=mm(x,iv); ech.push_back(r); piv.push_back(c); return true; }
static bool checkall(){ for(P i:done) if(!slc(i)) return false; return true; }
static void fin(){ // exact check of the whole pair
  P k0=K; K=N; vector<P> A[2]; for(int s=0;s<2;s++){ A[s]=occ[s]; sort(A[s].begin(),A[s].end(),[](P x,P y){return cmp(x,y)<0;}); }
  K=k0; if(A[0].size()!=A[1].size()) return; int n=A[0].size(); bool e=true,f=true; for(int i=0;i<n;i++){ e&=cmp(A[0][i],A[1][i])==0; f&=cmp(A[0][i],N-A[1][n-1-i])==0; } if(e||f) return;
  auto key=[&](vector<pair<P,int>>&M,P x,int w){ for(auto&y:M) if(cmp(y.first,x)==0){y.second+=w;return;} M.push_back({x,w}); };
  vector<pair<P,int>> D; for(int s=0;s<2;s++) for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) key(D,A[s][j]-A[s][i],s?-1:1); for(auto&x:D) if(x.second) return;
  vector<pair<pair<P,P>,int>> T; auto kt=[&](P p,P q,int w){ if(cmp(p,q)>0) swap(p,q); for(auto&y:T) if(cmp(y.first.first,p)==0&&cmp(y.first.second,q)==0){y.second+=w;return;} T.push_back({{p,q},w}); };
  for(int s=0;s<2;s++) for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) for(int k=j+1;k<n;k++) kt(A[s][j]-A[s][i],A[s][k]-A[s][j],s?-1:1);
  for(int s=0;s<2;s++) for(auto&t:tr[s]) kt(t.first,t.second,s?1:-1); for(auto&x:T) if(x.second) return;
  found[n]++; if(n>9||found[n]==1){ printf("   PAIR n=%d A=",n); for(P x:A[0]) printf("(%lld,%lld)",x.a,x.b); printf(" B="); for(P x:A[1]) printf("(%lld,%lld)",x.a,x.b); puts(""); } }
static void rec(){ nodes++; if(nodes>LIM){ throw 1; }
  // next candidate position > K
  bool have=false; P b{0,0}; auto cand=[&](P x){ if(cmp(x,K)<=0) return; if(cmp(x+x,N)>0) return; if(!have||cmp(x,b)<0){b=x;have=true;} };
  for(P s:side) cand(N-s);
  for(int s=0;s<2;s++){ vector<P> l,r; for(P x:occ[s]) if(cmp(x+x,N)<=0) l.push_back(x); else r.push_back(N-x); for(P x:l) for(P y:r) cand(x+y); }
  P K0=K; if(!have){ K=N; bool ok=checkall(); if(ok) fin(); K=K0; return; }
  bool mid=cmp(b+b,N)==0; size_t z0=occ[0].size(),z1=occ[1].size(); done.push_back(b); K=b;
  for(int w=0;w<16;w++){ int p=w&1,q=w>>1&1,r=w>>2&1,s=w>>3&1; if(mid&&(p!=q||r!=s)) continue;
    if(p) occ[0].push_back(b); if(q&&!mid) occ[0].push_back(N-b); if(r) occ[1].push_back(b); if(s&&!mid) occ[1].push_back(N-b);
    size_t e0=ech.size(); if(checkall()&&addrow(b)) rec(); ech.resize(e0); piv.resize(e0); occ[0].resize(z0); occ[1].resize(z1); }
  K=K0; done.pop_back(); }
static const ull Z0=1122334455667788991ull%MP;
// each line of the input: index of the family, then the direction (a,b) of the ray; families are read from the file
static int raymode(const char*ff){ vector<string> F; {ifstream I(ff); string l; while(getline(I,l)) F.push_back(l);} int id; ll a,b; ll tot=0,mx=0; int lim=0,cnt=0; cert=0; map<int,ll> all;
  while(cin>>id>>a>>b){ vector<P> f; string&l=F[id-1]; for(size_t i=0;i<l.size();i++) if(l[i]=='('){ P p; sscanf(l.c_str()+i,"(%lld %lld",&p.a,&p.b); f.push_back(p); }
    m=f.size()/4; tr[0].clear();tr[1].clear(); side.clear(); for(int i=0;i<2*m;i++){ tr[i>=m].push_back({f[2*i],f[2*i+1]}); side.push_back(f[2*i]);side.push_back(f[2*i+1]);side.push_back(f[2*i]+f[2*i+1]); }
    d1=d2=P{a,b}; for(P x:f) if(sg(x)<=0){printf("BAD RAY\n");return 1;} Y[0]=pw(Z0,a);Y[1]=pw(Z0,b); for(int h=0;h<2;h++) Yi[h]=pw(Y[h],MP-2);
    nodes=0; found.clear(); done.clear(); ech.clear(); piv.clear(); N=side[0]; for(P s:side) if(cmp(s,N)>0) N=s; for(int s=0;s<2;s++) occ[s]={P{0,0},N}; K=P{0,0}; done={P{0,0}};
    try{ if(checkall()&&addrow(P{0,0})) rec(); }catch(int){lim++;printf("LIMIT family %d ray (%lld,%lld)\n",id,a,b);} cnt++; tot+=nodes; mx=max(mx,nodes);
    printf("family %d ray (%lld,%lld) nodes %lld sizes:",id,a,b,nodes); for(auto&x:found){printf(" n=%d(x%lld)",x.first,x.second);all[x.first]+=x.second;} puts(""); }
  printf("TOTAL rays %d nodes %lld (max %lld) limits %d linear prunings %lld sizes:",cnt,tot,mx,lim,linp); for(auto&x:all) printf(" n=%d(x%lld)",x.first,x.second); puts(""); if(lim){ puts("INCOMPLETE"); return 2; } return 0; }
static bool incomplete=false; // set when a limit stops the search: the exit code is then 2
int main(int ac,char**av){ for(int h=0;h<2;h++) Yi[h]=pw(Y[h],MP-2); int maxs=ac>1?atoi(av[1]):2000; if(ac>2) LIM=atoll(av[2]); cert=fopen("prunings.txt","w"); if(ac>3) return raymode(av[3]); ofstream R("rays.txt"); string l; int id=0; while(getline(cin,l)){ vector<P> f; for(size_t i=0;i<l.size();i++) if(l[i]=='('){ P p; sscanf(l.c_str()+i,"(%lld %lld",&p.a,&p.b); f.push_back(p); }
    m=f.size()/4; tr[0].clear();tr[1].clear(); side.clear(); for(int i=0;i<2*m;i++){ tr[i>=m].push_back({f[2*i],f[2*i+1]}); side.push_back(f[2*i]);side.push_back(f[2*i+1]);side.push_back(f[2*i]+f[2*i+1]); }
    P c1{1,0},c2{0,1}; bool ch=true; // cone where all gaps are positive
    for(P x:f){ ll a=dot(x,c1),b=dot(x,c2); if(a<=0&&b<=0&&!(a==0&&b==0)&&(a<0||b<0)){ch=false;} if(a<0&&b>0){ P d{-x.b,x.a}; if(d.a<0||d.b<0) d={x.b,-x.a}; c1=d; } else if(b<0&&a>0){ P d{-x.b,x.a}; if(d.a<0||d.b<0) d={x.b,-x.a}; c2=d; } }
    printf("FAMILY %d m=%d cone (%lld,%lld)-(%lld,%lld)%s\n",++id,m,c1.a,c1.b,c2.a,c2.b,ch?"":" EMPTY"); found.clear(); ll tot=0; int cones=0,limit=0; set<P> rays; deque<pair<P,P>> Q{{c1,c2}};
    while(!Q.empty()){ if(cones+(int)Q.size()>maxs){ incomplete=true; printf("   STOP: %zu cones left, e.g. (%lld,%lld)-(%lld,%lld)\n",Q.size(),Q[0].first.a,Q[0].first.b,Q[0].second.a,Q[0].second.b); break; }
      auto c=Q.front(); Q.pop_front(); d1=c.first; d2=c.second; nodes=0; for(int s=0;s<2;s++) occ[s].clear(); done.clear(); auto keep=found;
      try{ N=side[0]; for(P s:side) if(cmp(s,N)>0) N=s; for(int s=0;s<2;s++){occ[s]={P{0,0},N};} K=P{0,0}; done={P{0,0}}; ech.clear(); piv.clear(); if(checkall()&&addrow(P{0,0})) rec(); cones++; tot+=nodes; }
      catch(Split&s){ found=keep; rays.insert(s.d); Q.push_back({c.first,s.d}); Q.push_back({s.d,c.second}); }
      catch(int){ incomplete=true; limit++; printf("   limit in cone (%lld,%lld)-(%lld,%lld)\n",c.first.a,c.first.b,c.second.a,c.second.b); } }
    printf("   cones %d, split rays %zu, nodes %lld, limits %d, linear prunings %lld, sizes:",cones,rays.size(),tot,limit,linp); for(auto&x:found) printf(" n=%d(x%lld)",x.first,x.second); puts(""); fflush(stdout);
    for(P d:rays) printf("   ray (%lld,%lld)\n",d.a,d.b); for(P d:rays){ ll g=0; vector<ll> v; for(P x:f){ v.push_back(dot(x,d)); g=__gcd(g,llabs(v.back())); } for(int i=0;i<2*m;i++){ if(i==m) R<<" | "; R<<"("<<v[2*i]/g<<","<<v[2*i+1]/g<<")"; } R<<"\n"; } } if(incomplete){ puts("INCOMPLETE"); return 2; } }
