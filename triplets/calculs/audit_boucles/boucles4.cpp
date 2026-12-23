// g = somme_A (y^i z^j + y^j z^i) - somme_B(...). Necessaire : g a un facteur r non trivial invariant par D6.
// donc le polygone de Newton de g contient les 6 (ou 12) directions d'une orbite de D6. Filtre exact, puis pgcd (python).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstring>
using namespace std;typedef pair<int,int> P;typedef long long ll;
static int S,M;static vector<P> ed;struct R{uint64_t d;uint64_t e;};static vector<R> v;static int ch[8];
static ll G(ll a,ll b){a=llabs(a);b=llabs(b);while(b){ll t=a%b;a=b;b=t;}return a;}
static bool poly(const vector<P>&in){vector<P> p=in;sort(p.begin(),p.end());p.erase(unique(p.begin(),p.end()),p.end());int n=p.size(),k=0;static P h[128];
 auto cr=[](P o,P a,P b){return (ll)(a.first-o.first)*(b.second-o.second)-(ll)(a.second-o.second)*(b.first-o.first);};
 for(int i=0;i<n;i++){while(k>=2&&cr(h[k-2],h[k-1],p[i])<=0)k--;h[k++]=p[i];}for(int i=n-2,t=k+1;i>=0;i--){while(k>=t&&cr(h[k-2],h[k-1],p[i])<=0)k--;h[k++]=p[i];}k--;if(k<6)return false;
 static P d[128];for(int i=0;i<k;i++){int a=h[(i+1)%k].first-h[i].first,b=h[(i+1)%k].second-h[i].second,g=G(a,b);d[i]=P(a/g,b/g);}
 auto has=[&](P q){for(int i=0;i<k;i++)if(d[i]==q)return true;return false;};
 for(int i=0;i<k;i++){P q=d[i];bool ok=true;for(int s=0;s<3&&ok;s++){ok=has(q)&&has(P(-q.first,-q.second))&&has(P(q.second,q.first))&&has(P(-q.second,-q.first));q=P(-q.second,q.first-q.second);}if(ok)return true;}return false;}
typedef unsigned long long U;static const U PP=2147483647ull;static U pw(U b,U e){U r=1;b%=PP;while(e){if(e&1)r=r*b%PP;b=b*b%PP;e>>=1;}return r;}
static const U Y0=987654321,Yi=pw(987654321,PP-2);static U py[128],pi_[128];
struct Po{U c[80];int n;};
static void norm(Po&a){int s=0;while(s<a.n&&!a.c[s])s++;for(int i=s;i<a.n;i++)a.c[i-s]=a.c[i];a.n-=s;while(a.n&&!a.c[a.n-1])a.n--;}
static bool divl(Po&a,U root){ /* divise par (z-root) */ if(a.n<2)return false;U r=0;Po q;q.n=a.n-1;for(int i=a.n-1;i>0;i--){r=(r*root+a.c[i])%PP;q.c[i-1]=r;}r=(r*root+a.c[0])%PP;if(r)return false;a=q;return true;}
static Po gc(Po a,Po b){while(b.n){U iv=pw(b.c[b.n-1],PP-2);while(a.n>=b.n){U f=a.c[a.n-1]*iv%PP;int o=a.n-b.n;for(int i=0;i<b.n;i++)a.c[i+o]=(a.c[i+o]+PP-f*b.c[i]%PP)%PP;while(a.n&&!a.c[a.n-1])a.n--;}swap(a,b);}return a;}
static ll npoly=0,nchk=0,ndiv=0;static int common(const vector<P>&w){Po g[3];const int O=36;for(int t=0;t<3;t++){memset(g[t].c,0,sizeof g[t].c);g[t].n=80;for(size_t k=0;k<w.size();k++){int i=w[k].first,j=w[k].second;
  /* t=0: y^i z^j ; t=1: z^i x^j ; t=2: x^i y^j ; x=1/(y0 z) */ int ey=t==0?i:t==1?-j:j-i,ez=t==0?j:t==1?i-j:-i;U c=ey>=0?py[ey]:pi_[-ey];if(k%2)c=(PP-c)%PP;g[t].c[ez+O]=(g[t].c[ez+O]+c)%PP;}if(t==0){int hi=0;for(size_t k=0;k<w.size();k++)hi=max(hi,w[k].second);if(!g[0].c[O]||!g[0].c[O+hi])nchk++;}norm(g[t]);}
 npoly++;if(!divl(g[0],1)||!divl(g[1],1)||!divl(g[1],Yi)||!divl(g[2],Yi)){ndiv++;return -1;}for(int t=0;t<3;t++)norm(g[t]);
 Po d=gc(g[0],g[1]);if(d.n>1)d=gc(d,g[2]);return d.n-1;}
static void gen2(int k,int s,uint64_t d,uint64_t e){if(k==M){if((d&15)&&((d>>(4*S))&15))v.push_back({d,e});return;}for(int i=s;i<(int)ed.size();i++)gen2(k+1,i,d+(1ull<<4*ed[i].first)+(1ull<<4*ed[i].second),e<<7|i);}
int main(int c,char**a){M=atoi(a[1]);S=atoi(a[2]);for(int i=0;i<=S;i++)for(int j=i+1;j<=S;j++)ed.push_back(P(i,j));if(ed.size()>127||S>15){puts("trop");return 1;}
 py[0]=pi_[0]=1;for(int i=1;i<128;i++){py[i]=py[i-1]*Y0%PP;pi_[i]=pi_[i-1]*Yi%PP;}gen2(0,0,0,0);sort(v.begin(),v.end(),[](const R&x,const R&y){return x.d<y.d;});ll n=0,s=0;
 for(size_t i=0;i<v.size();){size_t j=i;while(j<v.size()&&v[j].d==v[i].d)j++;for(size_t x=i;x<j;x++)for(size_t y=x+1;y<j;y++){int ea[8],eb[8];uint64_t p=v[x].e,q=v[y].e;bool dis=true;for(int k=0;k<M;k++){ea[k]=p>>(7*k)&127;eb[k]=q>>(7*k)&127;}for(int k=0;k<M&&dis;k++)for(int l=0;l<M;l++)if(ea[k]==eb[l]){dis=false;break;}if(!dis)continue;n++;
   vector<P> w;for(int k=0;k<M;k++){w.push_back(ed[ea[k]]);w.push_back(ed[eb[k]]);w.push_back(P(ed[ea[k]].second,ed[ea[k]].first));w.push_back(P(ed[eb[k]].second,ed[eb[k]].first));}
   int dg;if(poly(w)&&(dg=common(w))!=0){s++;if(1)printf("G");if(1)for(int k=0;k<M;k++)printf(" %d,%d",ed[ea[k]].first,ed[ea[k]].second);if(1)printf(" |");if(1)for(int k=0;k<M;k++)printf(" %d,%d",ed[eb[k]].first,ed[eb[k]].second);if(1)printf(" deg %d\n",dg);}}i=j;}
 fprintf(stderr,"longs=%d envergure=%d : boucles equilibrees %lld, avec facteur en flocon %lld | polygone %lld | extremites nulles mod p %lld | divisions en echec %lld\n",M,S,n,s,npoly,nchk,ndiv);}
