// Red/blue edge puzzle for twins with a long full middle (note 24).
// l red and l blue edges between numbers; each number has as many red as blue edges, so the edges form alternating cycles.
// Conditions: every value u+v occurs an even number of times; every value among 2u-v, 2v-u occurs an even number of times;
// no edge u=v; no red edge equal to a blue edge. With s short triples on each side: the lengths |u-v| and the short sides
// balance (red = blue), and the values p-q, 2p+q, p+2q of the short triples (0 excepted) occur an even number of times.
// Exact linear algebra modulo 2^61-1. States are identified up to the symmetries of the cycles.
// Usage: ./puzzle l s mode   mode 0: long part, then its completions with s short triples; mode 1: s = 0, lengths used at once
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long ull; typedef __uint128_t LL;
const ull p=(1ull<<61)-1; const int X=22; typedef array<ull,X> F; typedef vector<F> Sys; typedef pair<ull,ull> Key;
static ull ml(ull a,ull b){LL t=(LL)a*b;ull r=(ull)(t&p)+(ull)(t>>61);return r>=p?r-p:r;}
static ull ad(ull a,ull b){a+=b;return a>=p?a-p:a;} static ull sb(ull a,ull b){return a>=b?a-b:a+p-b;}
static ull inv(ull a){ // extended Euclid
  __int128 r0=p,r1=a,t0=0,t1=1;while(r1){__int128 q=r0/r1,t=r0-q*r1;r0=r1;r1=t;t=t0-q*t1;t0=t1;t1=t;}if(t0<0)t0+=p;return (ull)t0;}
static int l,s,V,nv; static vector<pair<int,int>> E; static vector<vector<int>> G; static bool useG;
static F red(F f,const Sys&S){for(auto&r:S){int c=0;while(!r[c])c++;if(f[c]){ull k=f[c];for(int i=c;i<V;i++)if(r[i])f[i]=sb(f[i],ml(k,r[i]));}}return f;}
static bool zero(const F&f){for(int i=0;i<V;i++)if(f[i])return false;return true;}
static Sys addr(const Sys&S0,F f){Sys S=S0;int c=0;while(!f[c])c++;if(f[c]!=1){ull k=inv(f[c]);for(int i=c;i<V;i++)f[i]=ml(f[i],k);}
  for(auto&r:S)if(r[c]){ull q=r[c];for(int i=c;i<V;i++)if(f[i])r[i]=sb(r[i],ml(q,f[i]));}S.push_back(f);sort(S.begin(),S.end(),greater<F>());return S;}
static F dif(const F&a,const F&b){F r{};for(int i=0;i<V;i++)r[i]=sb(a[i],b[i]);return r;}
static F sum(const F&a,const F&b){F r{};for(int i=0;i<V;i++)r[i]=ad(a[i],b[i]);return r;}
static F neg(const F&a){F r{};for(int i=0;i<V;i++)r[i]=a[i]?p-a[i]:0;return r;}
static F cn(const F&a){F b=neg(a);return b<a?b:a;}
static Key hs(const Sys&S){ull h=S.size()+7,g=S.size()*31+1;for(auto&r:S)for(int i=0;i<V;i++){h=(h^r[i])*0xff51afd7ed558ccdull;h^=h>>32;g=(g+r[i])*0xc4ceb9fe1a85ec53ull;g^=g>>29;}return {h,g};}
static Key canon(const Sys&S){if(G.size()<2)return hs(S);Key b{~0ull,~0ull};for(auto&g:G){Sys T;for(auto&r:S){F f{};for(int i=0;i<V;i++)f[g[i]]=r[i];f=red(f,T);T=addr(T,f);}b=min(b,hs(T));}return b;}
static int so(int k){return 2*l+2*k;}
struct Fm{vector<F> sm,ref,g[2],sp;vector<pair<F,F>> ed;};
static bool forms(const Sys&S,Fm&f){vector<F> x(V);for(int i=0;i<V;i++){F e{};e[i]=1;x[i]=red(e,S);}
  for(size_t i=0;i<E.size();i++){F a=x[E[i].first],b=x[E[i].second];if(b<a)swap(a,b);if(a==b)return false;f.ed.push_back({a,b});}
  for(int i=0;i<2*l;i+=2)for(int q=1;q<2*l;q+=2)if(f.ed[i]==f.ed[q])return false;
  for(size_t i=0;i<E.size();i++){F a=f.ed[i].first,b=f.ed[i].second,d=dif(b,a);f.sm.push_back(sum(a,b));f.ref.push_back(sum(b,d));f.ref.push_back(dif(a,d));if(useG)f.g[i&1].push_back(cn(d));}
  if(useG&&s){vector<array<F,3>> ty;for(int k=0;k<2*s;k++){F a=x[so(k)],b=x[so(k)+1],c=sum(a,b);if(zero(a)||zero(b)||zero(c))return false;for(const F&z:{a,b,c})f.g[k&1].push_back(cn(z));for(const F&z:{dif(a,b),sum(a,c),sum(b,c)})if(!zero(z))f.sp.push_back(cn(z));array<F,3> t{cn(a),cn(b),cn(c)};sort(t.begin(),t.end());ty.push_back(t);}
    for(int a=0;a<2*s;a+=2)for(int b=1;b<2*s;b+=2)if(ty[a]==ty[b])return false;}
  return true;}
struct H{size_t operator()(const Key&k)const{return k.first;}}; static unordered_set<Key,H> sn; static long nodes; static vector<Sys> out;
static void rec(const Sys&S){nodes++;if(nodes%200000==0){fprintf(stderr,"  %ld nodes, %zu states, %zu solutions\n",nodes,sn.size(),out.size());}
  Fm f;if(!forms(S,f))return;vector<Sys> best;bool any=false;size_t bn=1e9;
  auto tryl=[&](const vector<F>&eq){vector<Sys> ch;set<Key> dd;for(auto&e:eq){if(zero(e))continue;Sys T=addr(S,e);if(!dd.insert(hs(T)).second)continue;Fm g;if(!forms(T,g))continue;ch.push_back(T);if(ch.size()>=bn)return;}bn=ch.size();best.swap(ch);};
  // a value with an odd count must meet another value with an odd count
  auto par=[&](const vector<F>&v,bool pm){map<F,int> c;for(auto&x:v)c[x]++;vector<F> o;for(auto&x:c)if(x.second&1)o.push_back(x.first);if(o.empty())return;any=true;
    for(auto&x:o){vector<F> eq;if(pm)eq.push_back(x);for(auto&y:o)if(y!=x){eq.push_back(dif(x,y));if(pm)eq.push_back(sum(x,y));}tryl(eq);if(!bn)return;}};
  par(f.sm,false);if(any&&!bn)return;par(f.ref,false);if(any&&!bn)return;
  if(useG){map<F,int> c;for(auto&x:f.g[0])c[x]++;for(auto&x:f.g[1])c[x]--;for(auto&x:c)if(x.second){any=true;vector<F> eq;for(auto&y:c)if(y.second*x.second<0){eq.push_back(dif(x.first,y.first));eq.push_back(sum(x.first,y.first));}tryl(eq);if(!bn)return;}
    if(s){par(f.sp,true);if(any&&!bn)return;}}
  if(!any){out.push_back(S);return;}
  for(auto&T:best){if(!sn.insert(canon(T)).second)continue;rec(T);}}
static bool doubled(const Sys&S){Fm f;bool u=useG;useG=false;forms(S,f);useG=u;map<pair<F,F>,int> c;for(auto&e:f.ed)c[e]++;for(auto&x:c)if(x.second&1)return false;return true;}
// one isolated solution as integers
static string show(const Sys&S){int d=V-(int)S.size();if(d!=2)return "dimension "+to_string(d-1);
  vector<char> pv(V,0);for(auto&r:S){int q=0;while(!r[q])q++;pv[q]=1;}vector<int> fr;for(int i=0;i<V;i++)if(!pv[i])fr.push_back(i);vector<ull> y(V,0);
  // shift = all of the first 2l variables equal: choose the direction and remove the shift
  vector<vector<ull>> B;for(int f:fr){vector<ull> z(V,0);z[f]=1;for(auto&r:S){int q=0;while(!r[q])q++;z[q]=sb(0,r[f]);}B.push_back(z);}
  y=B[0];{bool t=true;for(int i=0;i<2*l;i++)t&=y[i]==y[0];for(int i=2*l;i<V;i++)t&=y[i]==0;if(t)y=B[1];}
  ull y0=y[0];for(int i=0;i<2*l;i++)y[i]=sb(y[i],y0);
  for(long D=1;D<20000;D++){vector<long> z;bool ok=true;for(ull t:y){ull q=ml(t,D);long w=q<p/2?(long)q:-(long)(p-q);if(labs(w)>4000000){ok=false;break;}z.push_back(w);}if(!ok)continue;
    long mn=*min_element(z.begin(),z.begin()+2*l),g=0;for(int i=0;i<V;i++){if(i<2*l)z[i]-=mn;g=__gcd(g,z[i]);}for(long&w:z)w/=g;long mx=*max_element(z.begin(),z.begin()+2*l);string b;
    for(int h=0;h<4;h++){vector<pair<long,long>> R[2],Q[2];for(int i=0;i<2*l;i++){long a=z[E[i].first],c=z[E[i].second];if(h&1){a=mx-a;c=mx-c;}R[(i^(h>>1))&1].push_back({min(a,c),max(a,c)});}
      if(useG)for(int k=0;k<2*s;k++){long t[3]={labs(z[so(k)]),labs(z[so(k)+1]),labs(z[so(k)]+z[so(k)+1])};sort(t,t+3);Q[(k^(h>>1))&1].push_back({t[0],t[1]});}
      string o;for(int w=0;w<2;w++){sort(R[w].begin(),R[w].end());sort(Q[w].begin(),Q[w].end());o+=w?" | blue":"red";for(auto&e:R[w])o+=" "+to_string(e.first)+"-"+to_string(e.second);for(auto&e:Q[w])o+=" ("+to_string(e.first)+","+to_string(e.second)+")";}
      if(b.empty()||o<b)b=o;}
    return b;}
  return "?";}
int main(int c,char**v){l=atoi(v[1]);s=atoi(v[2]);int mode=atoi(v[3]);const char*only=c>4?v[4]:0;
  vector<vector<int>> parts;function<void(int,int,vector<int>)> pt=[&](int r,int m,vector<int> a){if(!r){parts.push_back(a);return;}for(int k=min(r,m);k>=2;k--){auto b=a;b.push_back(k);pt(r-k,k,b);}};pt(l,l,{});
  set<string> iso,fin;long nd=0,big=0,dbl=0;auto t0=clock();
  for(auto&P:parts){string nm;for(int k:P)nm+=(nm.empty()?"":"+")+to_string(2*k);if(only&&nm!=only)continue;
    V=2*l;E.clear();int o=0;vector<int> off;for(int k:P){off.push_back(o);for(int i=0;i<2*k;i++)E.push_back({o+i,o+(i+1)%(2*k)});o+=2*k;}
    // symmetry group, generated by: rotation by 2 in a cycle, reflection in a cycle, swap of equal cycles, rotation by 1 everywhere
    vector<vector<int>> gen;vector<int> id(X);iota(id.begin(),id.end(),0);for(size_t j=0;j<P.size();j++){int k=2*P[j];auto g=id;for(int i=0;i<k;i++)g[off[j]+i]=off[j]+(i+2)%k;gen.push_back(g);g=id;for(int i=0;i<k;i++)g[off[j]+i]=off[j]+(k+1-i)%k;gen.push_back(g);
      if(j&&P[j]==P[j-1]){g=id;for(int i=0;i<k;i++){g[off[j]+i]=off[j-1]+i;g[off[j-1]+i]=off[j]+i;}gen.push_back(g);}}
    {auto g=id;for(size_t j=0;j<P.size();j++)for(int i=0;i<2*P[j];i++)g[off[j]+i]=off[j]+(i+1)%(2*P[j]);gen.push_back(g);}
    set<vector<int>> grp{id};vector<vector<int>> q{id};for(size_t a=0;a<q.size();a++)for(auto&g:gen){vector<int> h(X);for(int i=0;i<X;i++)h[i]=g[q[a][i]];if(grp.insert(h).second)q.push_back(h);}G=q;
    useG=mode==1;sn.clear();out.clear();nodes=0;rec({});vector<Sys> L=out;long d=0;for(auto&S:L)d+=doubled(S);dbl+=d;map<int,int> dm;for(auto&S:L)dm[V-(int)S.size()-1]++;
    printf("cycles %s: group %zu, nodes %ld, long parts %zu (doubled %ld), dimensions",nm.c_str(),G.size(),nodes,L.size(),d);for(auto&x:dm)printf(" %d:%d",x.first,x.second);printf(", %.0fs\n",(double)(clock()-t0)/CLOCKS_PER_SEC);fflush(stdout);
    set<string> li;for(auto&S:L)if(!doubled(S)){auto t=show(S);if(iso.insert(t).second)printf("   long part %s\n",t.c_str());}fflush(stdout);
    if(mode==0&&s>0){G.clear();for(auto&S:L){if(doubled(S)){continue;}V=2*l+4*s;useG=true;sn.clear();out.clear();nodes=0;rec(S);nd+=nodes;for(auto&T:out)if(fin.insert(show(T)).second)printf("   COMPLETE %s\n",show(T).c_str());V=2*l;useG=false;}printf("   completions: %ld nodes, %.0fs\n",nd,(double)(clock()-t0)/CLOCKS_PER_SEC);fflush(stdout);}}
  printf("l=%d s=%d mode %d: complete solutions %zu\n",l,s,mode,fin.size());}
