// m+m triplets : cotes egaux + parite, sans borne. Systemes a symetrie pres engendres niveau par niveau ; arbre avec test de positivite.
// Positivite par simplexe en double (exploration) ; les survivants sont verifies en entiers.
#include <bits/stdc++.h>
using namespace std;typedef long long ll;typedef array<ll,12> F;
int m;static ll nodes=0,lps=0;
static bool zero(const F&a,int k){for(int i=0;i<k;i++)if(a[i])return false;return true;}
static F lin(const F&a,ll x,const F&b,ll y){F o{};for(int i=0;i<12;i++)o[i]=a[i]*x+b[i]*y;return o;}
static F nrm(F a){for(int i=0;i<12;i++)if(a[i]){if(a[i]<0)for(auto&x:a)x=-x;break;}return a;}
struct St{int k;vector<F> f;};
static St impose(const St&s,const F&l){int j=-1;for(int i=0;i<s.k;i++)if(l[i]&&(j<0||llabs(l[i])<llabs(l[j])))j=i;
 ll c=llabs(l[j]),sg=l[j]>0?1:-1;St r;r.k=s.k-1;r.f.resize(s.f.size());ll g=0;
 for(size_t a=0;a<s.f.size();a++){F o{};int t=0;for(int i=0;i<s.k;i++)if(i!=j){__int128 v=(__int128)s.f[a][i]*c-(__int128)s.f[a][j]*sg*l[i];if(v>(__int128)1e15||v<-(__int128)1e15)abort();o[t]=(ll)v;g=__gcd(g,llabs(o[t]));t++;}r.f[a]=o;}
 // gcd par parametre
 for(int i=0;i<r.k;i++){ll h=0;for(auto&x:r.f)h=__gcd(h,llabs(x[i]));if(h>1)for(auto&x:r.f)x[i]/=h;}
 return r;}

// --- exact certificate of infeasibility ---
// The system f_i.t > 0 is impossible as soon as sum mu_i f_i = 0 with integers mu_i > 0.
// The simplex only suggests the support; mu is then computed and checked with exact integers.
static ll certified=0,uncertified=0;
static __int128 g128(__int128 a,__int128 b){if(a<0)a=-a;if(b<0)b=-b;while(b){__int128 t=a%b;a=b;b=t;}return a;}
static bool cert(const vector<const F*>&c,int k){int s=c.size();if(!s||s>13)return false;const __int128 LIM=(__int128)1<<60;__int128 M[12][13];
 for(int i=0;i<k;i++)for(int j=0;j<s;j++)M[i][j]=(*c[j])[i];
 int r=0;int pc[13];vector<int> fr;
 for(int j=0;j<s;j++){int p=-1;for(int i=r;i<k;i++)if(M[i][j]!=0&&(p<0||(M[i][j]<0?-M[i][j]:M[i][j])<(M[p][j]<0?-M[p][j]:M[p][j])))p=i;
  if(p<0){fr.push_back(j);continue;}
  if(p!=r)for(int l=0;l<s;l++)swap(M[p][l],M[r][l]);
  for(int i=0;i<k;i++)if(i!=r&&M[i][j]!=0){__int128 x=M[r][j],y=M[i][j],g=g128(x,y);x/=g;y/=g;g=0;for(int l=0;l<s;l++){M[i][l]=M[i][l]*x-M[r][l]*y;g=g128(g,M[i][l]);}
   if(g>1)for(int l=0;l<s;l++)M[i][l]/=g;for(int l=0;l<s;l++)if(M[i][l]>LIM||M[i][l]<-LIM)return false;}
  pc[r++]=j;}
 if(fr.size()!=1)return false;int e=fr[0];
 __int128 L=1;for(int i=0;i<r;i++){__int128 x=M[i][pc[i]];if(x<0)x=-x;L=L/g128(L,x)*x;if(L>LIM)return false;}
 __int128 mu[13];mu[e]=L;for(int i=0;i<r;i++){if(M[i][e]<LIM/L*-1||M[i][e]>LIM/L)return false;mu[pc[i]]=-M[i][e]*L/M[i][pc[i]];}
 for(int j=0;j<s;j++)if(mu[j]<=0||mu[j]>LIM)return false;
 for(int i=0;i<k;i++){__int128 t=0;for(int j=0;j<s;j++)t+=mu[j]*(*c[j])[i];if(t!=0)return false;} // final check on the original integers
 return true;}
// existe-t-il t avec f_i.t>0 pour tout i ? Dual : mu>=0, somme mu=1, somme mu_i f_i=0 (phase 1). faisable <=> dual infaisable.
static bool feas(const vector<F>&f0,int k){lps++;vector<F> f(f0.begin(),f0.end());sort(f.begin(),f.end());f.erase(unique(f.begin(),f.end()),f.end());
 int n=f.size(),R=k+1;static thread_local double a[14][64];double nr[64];
 for(int j=0;j<n;j++){double s=0;for(int i=0;i<k;i++)s+=fabs((double)f[j][i]);if(s==0){certified++;return false;}nr[j]=s;}
 for(int i=0;i<k;i++){for(int j=0;j<n;j++)a[i][j]=f[j][i]/nr[j];a[i][n]=0;}
 for(int j=0;j<=n;j++)a[k][j]=1;
 vector<int> b(R,-1);// artificielles implicites ; cout = somme des lignes artificielles
 double z[64];for(int j=0;j<=n;j++){z[j]=0;for(int i=0;i<R;i++)z[j]+=a[i][j];}
 for(int it=0;it<500;it++){int e=-1;for(int j=0;j<n;j++)if(z[j]>1e-9){e=j;break;}if(e<0)break;
  int r=-1;double best=1e300;for(int i=0;i<R;i++)if(a[i][e]>1e-9){double q=a[i][n]/a[i][e];if(q<best-1e-12||(q<best+1e-12&&r>=0&&b[i]<b[r])){best=q;r=i;}}
  if(r<0)break;double p=a[r][e];for(int j=0;j<=n;j++)a[r][j]/=p;for(int i=0;i<R;i++)if(i!=r&&a[i][e]!=0){double q=a[i][e];for(int j=0;j<=n;j++)a[i][j]-=q*a[r][j];}
  bool art=b[r]<0;double q=z[e];for(int j=0;j<=n;j++)z[j]-=q*a[r][j];b[r]=e;
  if(z[n]<1e-9)break;}
 if(z[n]>1e-9)return true;
 // announced infeasible: accepted only with an exact certificate, otherwise the branch is kept
 vector<const F*> c;for(int i=0;i<R;i++)if(b[i]>=0&&a[i][n]>1e-7)c.push_back(&f[b[i]]);
 if(cert(c,k)){certified++;return false;}uncertified++;return true;}
static bool commun(const St&s){for(int i=0;i<m;i++)for(int j=m;j<2*m;j++)if((s.f[2*i]==s.f[2*j]&&s.f[2*i+1]==s.f[2*j+1])||(s.f[2*i]==s.f[2*j+1]&&s.f[2*i+1]==s.f[2*j]))return true;return false;}
static set<vector<vector<pair<ll,ll>>>> rayons;static vector<St> fam;static map<int,ll> famd;
static void rec(const St&s){nodes++;if(s.k==0)return;
 vector<F> v;for(int i=0;i<2*m;i++){v.push_back(nrm(lin(s.f[2*i],2,s.f[2*i+1],1)));v.push_back(nrm(lin(s.f[2*i],1,s.f[2*i+1],2)));v.push_back(nrm(lin(s.f[2*i],1,s.f[2*i+1],-1)));}
 map<F,int> c;for(auto&x:v)if(!zero(x,s.k))c[x]++;
 bool any=false;vector<St> best;size_t bs=1e9;
 for(auto&o:c)if(o.second&1){any=true;set<F> eq;eq.insert(o.first);for(auto&x:c)if(x.first!=o.first){eq.insert(nrm(lin(o.first,1,x.first,-1)));eq.insert(nrm(lin(o.first,1,x.first,1)));}
  vector<St> ch;for(auto&l:eq){if(s.k==1)break;St t=impose(s,l);if(commun(t)||!feas(t.f,t.k))continue;ch.push_back(t);if(ch.size()>=bs)break;}
  if(ch.size()<bs){bs=ch.size();best.swap(ch);}if(!bs)return;}
 if(!any){famd[s.k]++;if(s.k>1){fam.push_back(s);return;}
  {bool P=true,Q=true;for(auto&x:s.f){P&=x[0]>0;Q&=x[0]<0;}if(!P&&!Q)return;} // exact positivity of the ray
  ll g=0;for(auto&x:s.f)g=__gcd(g,llabs(x[0]));vector<vector<pair<ll,ll>>> z(2);for(int i=0;i<2*m;i++){ll p=llabs(s.f[2*i][0])/g,q=llabs(s.f[2*i+1][0])/g;if(p>q)swap(p,q);z[i>=m].push_back({p,q});}
  for(auto&y:z)sort(y.begin(),y.end());sort(z.begin(),z.end());rayons.insert(z);return;}
 for(auto&t:best)rec(t);}
int main(int ac,char**av){m=atoi(av[1]);int part=ac>2?atoi(av[2]):0,np=ac>3?atoi(av[3]):1;int n=3*m;
 vector<vector<int>> G;vector<int> pm(m);iota(pm.begin(),pm.end(),0);do for(int b=0;b<1<<m;b++){vector<int>g(n);for(int i=0;i<m;i++){int h=b>>i&1;g[3*i]=3*pm[i]+h;g[3*i+1]=3*pm[i]+1-h;g[3*i+2]=3*pm[i]+2;}G.push_back(g);}while(next_permutation(pm.begin(),pm.end()));
 typedef vector<int> V;auto canon=[&](const V&z){V best;for(auto&g:G){V e(z.size());for(size_t i=0;i<z.size();i++){int c=g[z[i]/256],a=g[z[i]/16%16],b=g[z[i]%16];if(a>b)swap(a,b);e[i]=c*256+a*16+b;}sort(e.begin(),e.end());if(best.empty()||e<best)best=e;}return best;};
 vector<F> sd(n);for(int i=0;i<m;i++){F p{},q{};p[2*i]=1;q[2*i+1]=1;sd[3*i]=p;sd[3*i+1]=q;sd[3*i+2]=lin(p,1,q,1);}
 auto build=[&](const V&z,bool&ok){St s;s.k=2*m;s.f.assign(5*m,F{});for(int i=0;i<m;i++){s.f[2*i]=sd[3*i];s.f[2*i+1]=sd[3*i+1];}
  for(size_t j=0;j<z.size();j++){s.f[2*m+2*j]=sd[z[j]/16%16];s.f[2*m+2*j+1]=sd[z[j]%16];s.f[4*m+j]=sd[z[j]/256];}
  ok=true;for(size_t j=0;j<z.size();j++){F l=lin(lin(s.f[2*m+2*j],1,s.f[2*m+2*j+1],1),1,s.f[4*m+j],-1);if(!zero(l,s.k))s=impose(s,l);if(!s.k){ok=false;return s;}}
  St t=s;t.f.resize(2*m);if(!feas(t.f,t.k))ok=false;
  // type commun deja force
  t=s;t.f.resize(2*m+2*z.size());for(int i=0;i<m&&ok;i++)for(size_t j=0;j<z.size();j++){auto&f=t.f;int b=2*m+2*j;if((f[2*i]==f[b]&&f[2*i+1]==f[b+1])||(f[2*i]==f[b+1]&&f[2*i+1]==f[b]))ok=false;}
  s.f.resize(4*m);return s;};
 set<V> lev={V{}};vector<St> sys;
 for(int d=1;d<=m;d++){set<V> nx;for(auto&z:lev){int u=0;for(int t:z)u|=1<<(t/256)|1<<(t/16%16)|1<<(t%16);
   for(int c=0;c<n;c++)if(!(u>>c&1))for(int a=0;a<n;a++)if(a!=c&&!(u>>a&1))for(int b=a+1;b<n;b++)if(b!=c&&!(u>>b&1)){V y=z;y.push_back(c*256+a*16+b);y=canon(y);if(nx.count(y))continue;bool ok;St s=build(y,ok);if(ok)nx.insert(y);}}
  lev.swap(nx);printf("niveau %d : %zu systemes possibles\n",d,lev.size());fflush(stdout);}
 int i=0;auto t0=time(0);for(auto&z:lev){if(i++%np!=part)continue;bool ok;St s=build(z,ok);rec(s);if(i%500<np){fprintf(stderr,"%d/%zu noeuds %lld lp %lld rayons %zu fam %zu %lds\n",i,lev.size(),nodes,lps,rayons.size(),fam.size(),(long)(time(0)-t0));}}
 printf("m=%d noeuds %lld LP %lld rayons %zu familles %zu",m,nodes,lps,rayons.size(),fam.size());for(auto&x:famd)printf(" dim%d:%lld",x.first,x.second);puts("");printf("infeasible systems with an exact certificate %lld, kept for lack of one %lld\n",certified,uncertified);
 for(auto&z:rayons){for(int s=0;s<2;s++){for(auto&t:z[s])printf("(%lld,%lld)",t.first,t.second);printf(s?"\n":" | ");}}
 for(auto&s:fam){printf("FAMILLE k=%d:",s.k);for(auto&x:s.f){printf(" (");for(int j=0;j<s.k;j++)printf("%lld ",x[j]);printf(")");}puts("");}}
