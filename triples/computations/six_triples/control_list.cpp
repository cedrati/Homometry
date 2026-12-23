// Parity tree in exact integers. A state is the cone of all A-gap vectors (2m nonnegative integers) satisfying the
// equalities imposed so far, given by its extreme rays. A linear form vanishes somewhere inside the cone (all gaps
// positive) exactly when it takes both signs on the rays, or is zero on all of them.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef array<int,6> V; static const int E=INT_MAX; static int m;
typedef array<int,12> R; typedef vector<R> Cone; typedef vector<ll> Val;
static ll nodes=0,cases=0; static int gcdv(const R&r){int g=0;for(int i=0;i<2*m;i++)g=__gcd(g,r[i]);return g;}
static unsigned supp(const R&r){unsigned s=0;for(int i=0;i<2*m;i++)if(r[i])s|=1u<<i;return s;}
static Cone cut(const Cone&c,const Val&l){Cone o;vector<int> P,M;for(size_t i=0;i<c.size();i++){if(!l[i])o.push_back(c[i]);else if(l[i]>0)P.push_back(i);else M.push_back(i);}
 static thread_local vector<unsigned> su;su.resize(c.size());for(size_t i=0;i<c.size();i++)su[i]=supp(c[i]);
 for(int i:P)for(int j:M){unsigned u=su[i]|su[j];bool adj=true;for(size_t k=0;k<c.size();k++)if((int)k!=i&&(int)k!=j&&!(su[k]&~u)){adj=false;break;}if(!adj)continue;
  ll a=l[i],b=-l[j],g=__gcd(a,b);a/=g;b/=g;R r{};ll t[12];ll h=0;for(int x=0;x<2*m;x++){t[x]=b*c[i][x]+a*c[j][x];h=__gcd(h,t[x]);}for(int x=0;x<2*m;x++){ll v=t[x]/h;if(v>1000000000){puts("OVERFLOW");exit(1);}r[x]=v;}o.push_back(r);}
 return o;}
// B gaps are given as slots of A sides : slot 3i+h (h=0,1 gaps, 2 sum)
static int bs[12];
static int X[12]; static vector<ll> XV;  // B triples c*1024+a*32+b, sorted ; unused = INT_MAX

struct Can{ int own[18],ro[18]; int nz; int zc[6],za[6],zb[6];
 // code of the component reached from A triple i with orientation h, free choices given by mask
 int walk(int i,int h,unsigned mask,int*code,int&len,int*order,int*ori,int&na,int off,unsigned&seenB){ int lab[6];fill(lab,lab+6,-1);na=0;len=0;int used=0;seenB=0;
  auto add=[&](int t,int o){lab[t]=na;order[na]=t;ori[na]=o;na++;};
  add(i,h); for(int x=0;x<na;x++){int t=order[x],o=ori[x];int sl[3]={3*t+o,3*t+1-o,3*t+2};for(int y=0;y<3;y++){int b=own[sl[y]];if(b<0||(seenB>>b&1))continue;seenB|=1u<<b;int oth[2];
    if(ro[sl[y]]==0){oth[0]=za[b];oth[1]=zb[b];if(mask>>used&1)swap(oth[0],oth[1]);used++;}else{oth[0]=zc[b];oth[1]=ro[sl[y]]==1?zb[b]:za[b];}
    for(int w=0;w<2;w++){int u=oth[w]/3,g=oth[w]%3;if(lab[u]<0){if(g==2){add(u,mask>>used&1);used++;}else add(u,g);}}}}
  auto mp=[&](int q){int u=q/3,g=q%3;return 3*lab[u]+(g==2?2:(g^ori[lab[u]]));};
  for(int b=0;b<nz;b++)if(seenB>>b&1){int c=mp(zc[b]),a=mp(za[b]),d=mp(zb[b]);if(a>d)swap(a,d);code[len++]=c*1024+a*32+d;}sort(code,code+len);return used;}
 V run(const V&z){fill(own,own+18,-1);nz=0;while(nz<6&&z[nz]!=E){int b=nz++;zc[b]=z[b]>>10;za[b]=z[b]>>5&31;zb[b]=z[b]&31;own[zc[b]]=b;ro[zc[b]]=0;own[za[b]]=b;ro[za[b]]=1;own[zb[b]]=b;ro[zb[b]]=2;}
  struct C{int na,len;int code[6];};vector<C> cs;unsigned done=0;
  for(int i=0;i<m;i++)if(!(done>>i&1)){ // component of i
    int code[6],len,ord[6],ori[6],na;unsigned sb;walk(i,0,0,code,len,ord,ori,na,0,sb);unsigned comp=0;for(int x=0;x<na;x++)comp|=1u<<ord[x];done|=comp;C best;best.na=na;best.len=len;bool f=true;if(!len){cs.push_back(best);continue;}
    for(int j=0;j<m;j++)if(comp>>j&1)for(int h=0;h<2;h++){int mx=0;for(unsigned mask=0;;mask++){int u=walk(j,h,mask,code,len,ord,ori,na,0,sb);mx=max(mx,u);if(f||lexicographical_compare(code,code+len,best.code,best.code+len)){f=false;copy(code,code+len,best.code);}if(mask+1>=(1u<<mx))break;}}
    cs.push_back(best);}
  sort(cs.begin(),cs.end(),[](const C&a,const C&b){if(a.len!=b.len)return a.len>b.len;if(a.na!=b.na)return a.na>b.na;return lexicographical_compare(a.code,a.code+a.len,b.code,b.code+b.len);});
  V r;r.fill(E);int o=0,k=0;for(auto&c:cs){for(int x=0;x<c.len;x++)r[k++]=c.code[x]+3*o*(1024+32+1);o+=c.na;}sort(r.begin(),r.end());return r;}};

static ll slot(const R&r,int s){int i=s/3,h=s%3;return h==2?(ll)r[2*i]+r[2*i+1]:r[2*i+h];}
static vector<ll> val(const Cone&c,int t,int h){vector<ll> v(c.size());for(size_t i=0;i<c.size();i++)v[i]=t<m?c[i][2*t+h]:slot(c[i],bs[2*(t-m)+h]);return v;}
static map<int,ll> dims; static set<vector<vector<ll>>> iso; static set<vector<ll>> fams; static FILE*fo;
static int rk(const Cone&c){vector<array<double,12>> a;for(auto&r:c){array<double,12> x;for(int i=0;i<12;i++)x[i]=r[i];a.push_back(x);}int k=0;for(int j=0;j<2*m&&k<(int)a.size();j++){int p=-1;double b=1e-7;for(size_t i=k;i<a.size();i++)if(fabs(a[i][j])>b){b=fabs(a[i][j]);p=i;}if(p<0)continue;swap(a[p],a[k]);for(size_t i=0;i<a.size();i++)if((int)i!=k){double q=a[i][j]/a[k][j];for(int x=0;x<12;x++)a[i][x]-=q*a[k][x];}k++;}return k;}
static void leaf(const Cone&c){int k=rk(c);dims[k]++;
 // canonical form of the leaf as a set of triples, rays sorted : each triple -> pair of value vectors
 vector<vector<ll>> z[2];vector<int> o(c.size());
 for(int t=0;t<2*m;t++){auto p=val(c,t,0),q=val(c,t,1);if(q<p)swap(p,q);p.insert(p.end(),q.begin(),q.end());z[t>=m].push_back(p);}
 // sort the rays by an invariant key, then order triples ; duplicates that escape are harmless
 size_t n=c.size();vector<vector<ll>> key(n);for(size_t i=0;i<n;i++){vector<ll> s[2];for(int w=0;w<2;w++){for(auto&x:z[w]){ll a=x[i],b=x[i+n];if(a>b)swap(a,b);s[w].push_back(a*1000003+b);}sort(s[w].begin(),s[w].end());}if(s[1]<s[0])swap(s[0],s[1]);key[i]=s[0];key[i].insert(key[i].end(),s[1].begin(),s[1].end());}
 iota(o.begin(),o.end(),0);sort(o.begin(),o.end(),[&](int a,int b){return key[a]<key[b];});
 for(int w=0;w<2;w++){for(auto&x:z[w]){vector<ll> p(n),q(n);for(size_t i=0;i<n;i++){p[i]=x[o[i]];q[i]=x[o[i]+n];}if(q<p)swap(p,q);p.insert(p.end(),q.begin(),q.end());x=p;}sort(z[w].begin(),z[w].end());}
 if(z[1]<z[0])swap(z[0],z[1]);vector<ll> f{(ll)k,(ll)n};for(int w=0;w<2;w++)for(auto&x:z[w])f.insert(f.end(),x.begin(),x.end());if(fams.insert(f).second&&fo){fprintf(fo,"%d %d %zu",m,k,n);for(auto&r:c)for(int i=0;i<2*m;i++)fprintf(fo," %d",r[i]);for(int i=0;i<2*m;i++)fprintf(fo," %d",bs[i]);fprintf(fo,"\n");fflush(fo);}}
static bool same(const Val&a,const Val&b){return a==b;}
// X lies in the span of the rays with the same equalities: check that X satisfies every linear relation of the cone
static bool inside(const Cone&d){Cone e=d;R r{};for(int i=0;i<12;i++)r[i]=X[i];int k=rk(e);e.push_back(r);return !d.empty()&&rk(e)==k;}
static void rec(const Cone&c){nodes++;size_t n=c.size();vector<Val> P(2*m),Q(2*m);for(int t=0;t<2*m;t++){P[t]=val(c,t,0);Q[t]=val(c,t,1);}
 for(int i=0;i<m;i++)for(int j=m;j<2*m;j++)if((P[i]==P[j]&&Q[i]==Q[j])||(P[i]==Q[j]&&Q[i]==P[j]))return; // common type
 vector<Val> v;for(int t=0;t<2*m;t++){Val a(n),b(n),d(n);for(size_t i=0;i<n;i++){a[i]=2*P[t][i]+Q[t][i];b[i]=P[t][i]+2*Q[t][i];d[i]=P[t][i]-Q[t][i];}
  for(size_t i=0;i<n;i++)if(d[i]){if(d[i]<0)for(auto&x:d)x=-x;break;}v.push_back(a);v.push_back(b);v.push_back(d);}
 sort(v.begin(),v.end());vector<Val> F;vector<char> odd;for(size_t i=0;i<v.size();){size_t j=i;while(j<v.size()&&v[j]==v[i])j++;bool z=true;for(ll x:v[i])if(x)z=false;if(!z){F.push_back(v[i]);odd.push_back((j-i)&1);}i=j;}
 size_t bs_=1e9;vector<Val> best;bool any=false;
 for(size_t a=0;a<F.size()&&bs_>0;a++)if(odd[a]){any=true;vector<Val> ch;auto tst=[&](const Val&l){bool p=false,q=false;for(ll x:l){p|=x>0;q|=x<0;}if(p&&q)ch.push_back(l);};tst(F[a]);
  for(size_t b=0;b<F.size()&&ch.size()<bs_;b++)if(b!=a){Val l(n),s(n);for(size_t i=0;i<n;i++){l[i]=F[a][i]-F[b][i];s[i]=F[a][i]+F[b][i];}tst(l);tst(s);}
  if(ch.size()<bs_){bs_=ch.size();best.swap(ch);}}
 if(!any){leaf(c);return;}
 bool any2=false;for(auto&l:best){Cone d=cut(c,l);if(inside(d)){any2=true;rec(d);}}if(!any2)puts("LOST");}
int main(int ac,char**av){m=6;set<V> S;{FILE*f=fopen("run6/sys6.bin","rb");V z;while(fread(&z,sizeof z,1,f)==1)S.insert(z);}fo=fopen("chk_leaves.txt","w");int n=0,bad=0;
 while(scanf("%d",&X[0])==1){for(int i=1;i<12;i++)scanf("%d",&X[i]);V z;for(int j=0;j<6;j++)scanf("%d",&z[j]);sort(z.begin(),z.end());n++;Can k;if(!S.count(k.run(z))){bad++;puts("SYSTEM NOT IN LIST");continue;}
  Cone c;for(int i=0;i<12;i++){R r{};r[i]=1;c.push_back(r);}for(int j=0;j<6;j++){Val l(c.size());bool p=false,q=false;for(size_t i=0;i<c.size();i++){l[i]=slot(c[i],z[j]>>5&31)+slot(c[i],z[j]&31)-slot(c[i],z[j]>>10);p|=l[i]>0;q|=l[i]<0;}if(p&&q)c=cut(c,l);bs[2*j]=z[j]>>5&31;bs[2*j+1]=z[j]&31;}
  if(!inside(c)){puts("OUT");bad++;continue;}auto b=dims.size();rec(c);} printf("configurations %d not in the list %d distinct leaves %zu\n",n,bad,fams.size());}
