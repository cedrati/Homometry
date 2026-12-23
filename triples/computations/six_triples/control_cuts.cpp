// Parity tree in exact integers. A state is the cone of all A-gap vectors (2m nonnegative integers) satisfying the
// equalities imposed so far, given by its extreme rays. A linear form vanishes somewhere inside the cone (all gaps
// positive) exactly when it takes both signs on the rays, or is zero on all of them.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef array<int,6> V; static const int E=INT_MAX; static int m;
typedef array<int,12> R; typedef vector<R> Cone; typedef vector<ll> Val;
static ll nodes=0,cases=0; static int gcdv(const R&r){int g=0;for(int i=0;i<2*m;i++)g=__gcd(g,r[i]);return g;}
static unsigned supp(const R&r){unsigned s=0;for(int i=0;i<2*m;i++)if(r[i])s|=1u<<i;return s;}
static Cone cutA(const Cone&c,const Val&l); static ll cmpn=0,diffn=0;
// Reference: all pairs of rays of opposite signs, no adjacency test; then keep the minimal supports by brute force.
static Cone cut(const Cone&c,const Val&l){Cone A=cutA(c,l),o;for(size_t i=0;i<c.size();i++)if(!l[i])o.push_back(c[i]);
 for(size_t i=0;i<c.size();i++)for(size_t j=0;j<c.size();j++)if(l[i]>0&&l[j]<0){ll a=l[i],b=-l[j],h=0,t[12];for(int x=0;x<2*m;x++){t[x]=b*c[i][x]+a*c[j][x];h=__gcd(h,t[x]);}R r{};for(int x=0;x<2*m;x++)r[x]=t[x]/h;o.push_back(r);}
 sort(o.begin(),o.end());o.erase(unique(o.begin(),o.end()),o.end());Cone e;for(size_t i=0;i<o.size();i++){bool ok=true;unsigned si=supp(o[i]);for(size_t j=0;j<o.size()&&ok;j++)if(i!=j&&!(supp(o[j])&~si))ok=false;if(ok)e.push_back(o[i]);}
 Cone B=A;sort(B.begin(),B.end());cmpn++;if(B!=e)diffn++;return A;}
static Cone cutA(const Cone&c,const Val&l){Cone o;vector<int> P,M;for(size_t i=0;i<c.size();i++){if(!l[i])o.push_back(c[i]);else if(l[i]>0)P.push_back(i);else M.push_back(i);}
 static thread_local vector<unsigned> su;su.resize(c.size());for(size_t i=0;i<c.size();i++)su[i]=supp(c[i]);
 for(int i:P)for(int j:M){unsigned u=su[i]|su[j];bool adj=true;for(size_t k=0;k<c.size();k++)if((int)k!=i&&(int)k!=j&&!(su[k]&~u)){adj=false;break;}if(!adj)continue;
  ll a=l[i],b=-l[j],g=__gcd(a,b);a/=g;b/=g;R r{};ll t[12];ll h=0;for(int x=0;x<2*m;x++){t[x]=b*c[i][x]+a*c[j][x];h=__gcd(h,t[x]);}for(int x=0;x<2*m;x++){ll v=t[x]/h;if(v>1000000000){puts("OVERFLOW");exit(1);}r[x]=v;}o.push_back(r);}
 return o;}
// B gaps are given as slots of A sides : slot 3i+h (h=0,1 gaps, 2 sum)
static int bs[12];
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
 for(auto&l:best)rec(cut(c,l));}
int main(int ac,char**av){m=atoi(av[1]);int part=ac>3?atoi(av[3]):0,np=ac>4?atoi(av[4]):1;ll from=ac>5?atoll(av[5]):0,to=ac>6?atoll(av[6]):(1ll<<60);FILE*f=fopen(av[2],"rb");fo=fopen(ac>7?av[7]:"leaves.txt","w");V z;ll id=-1;auto t0=clock();ll done=0;
 while(fread(&z,sizeof z,1,f)==1){id++;if(id%np!=part||id<from||id>=to)continue;done++;Cone c;for(int i=0;i<2*m;i++){R r{};r[i]=1;c.push_back(r);}bool ok=true;
  for(int j=0;j<m&&ok;j++){Val l(c.size());bool p=false,q=false;for(size_t i=0;i<c.size();i++){l[i]=slot(c[i],z[j]>>5&31)+slot(c[i],z[j]&31)-slot(c[i],z[j]>>10);p|=l[i]>0;q|=l[i]<0;}if(p&&q)c=cut(c,l);else if(p||q)ok=false;bs[2*j]=z[j]>>5&31;bs[2*j+1]=z[j]&31;}
  if(!ok){printf("INFEASIBLE SYSTEM %lld\n",id);continue;}rec(c);if(done%20000==0){fprintf(stderr,"%lld systems nodes %lld families %zu %.0fs\n",done,nodes,fams.size(),(clock()-t0)/1e6);}}
 printf("cuts compared %lld, different %lld\n",cmpn,diffn);printf("m=%d systems %lld nodes %lld leaves",m,done,nodes);for(auto&x:dims)printf(" dim%d:%lld",x.first,x.second);printf(" distinct %zu %.1fs\n",fams.size(),(clock()-t0)/1e6);
 for(auto&f:fams){for(ll x:f)printf("%lld ",x);puts("");}}
