// Same puzzle as puzzle.cpp, second method. A state is a linear space of positions, given by random vectors that span it.
// Two linear forms are equal on the space exactly when they agree at a random point (error below 1e-5 for the whole run).
// Spaces are identified up to the symmetries of the cycles by a fingerprint of their orthogonal projection.
// Usage: ./puzzle2 l s mode [cycles]   (same meaning as puzzle.cpp)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long ull; typedef __uint128_t LL;
const ull p=(1ull<<61)-1; const int X=22;
static inline ull ml(ull a,ull b){LL t=(LL)a*b;ull r=(ull)(t&p)+(ull)(t>>61);return r>=p?r-p:r;}
static inline ull ad(ull a,ull b){a+=b;return a>=p?a-p:a;} static inline ull sb(ull a,ull b){return a>=b?a-b:a+p-b;}
static ull inv(ull a){ull r=1,e=p-2;for(;e;e>>=1,a=ml(a,a))if(e&1)r=ml(r,a);return r;}
typedef array<ull,X> Vec; struct Sp{int k;Vec b[X];};
struct Form{int n;int v[6];int c[6];}; // sparse form with small coefficients
static inline ull mc(ull a,int c){return c==1?a:c==-1?(a?p-a:0):c>0?ml(a,c):sb(0,ml(a,-c));}
static int l,s,V; static vector<pair<int,int>> E; static vector<vector<int>> G; static bool useG; static mt19937_64 rng(20261225);
static ull ev(const Form&f,const Vec&y){ull r=0;for(int i=0;i<f.n;i++)r=ad(r,mc(y[f.v[i]],f.c[i]));return r;}
static Form comb(const Form&a,int s1,const Form&b,int s2){Form r;r.n=0;auto put=[&](int v,int c){for(int i=0;i<r.n;i++)if(r.v[i]==v){r.c[i]+=c;return;}r.v[r.n]=v;r.c[r.n++]=c;};for(int i=0;i<a.n;i++)put(a.v[i],a.c[i]*s1);for(int i=0;i<b.n;i++)put(b.v[i],b.c[i]*s2);return r;}
static Form F2(int a,int ca,int b,int cb){Form f;f.n=2;f.v[0]=a;f.c[0]=ca;f.v[1]=b;f.c[1]=cb;return f;} static Form F1(int a){Form f;f.n=1;f.v[0]=a;f.c[0]=1;return f;}
static vector<Form> sm,rfl,len[2],sp; static int so(int k){return 2*l+2*k;}
static void setup(){sm.clear();rfl.clear();len[0].clear();len[1].clear();sp.clear();for(int i=0;i<2*l;i++){int a=E[i].first,b=E[i].second;sm.push_back(F2(a,1,b,1));rfl.push_back(F2(a,2,b,-1));rfl.push_back(F2(b,2,a,-1));len[i&1].push_back(F2(a,1,b,-1));}
  if(useG)for(int k=0;k<2*s;k++){int a=so(k),b=a+1;len[k&1].push_back(F1(a));len[k&1].push_back(F1(b));len[k&1].push_back(F2(a,1,b,1));sp.push_back(F2(a,1,b,-1));sp.push_back(F2(a,2,b,1));sp.push_back(F2(a,1,b,2));}}
static inline ull cn(ull a){ull b=a?p-a:0;return min(a,b);}
static bool valid(const Vec&y){pair<ull,ull> e[X];for(int i=0;i<2*l;i++){ull a=y[E[i].first],b=y[E[i].second];if(a==b)return false;e[i]={min(a,b),max(a,b)};}for(int i=0;i<2*l;i+=2)for(int q=1;q<2*l;q+=2)if(e[i]==e[q])return false;
  if(useG&&s){array<ull,3> t[8];for(int k=0;k<2*s;k++){ull a=y[so(k)],b=y[so(k)+1],c=ad(a,b);if(!a||!b||!c)return false;t[k]={cn(a),cn(b),cn(c)};sort(t[k].begin(),t[k].end());}for(int a=0;a<2*s;a+=2)for(int b=1;b<2*s;b+=2)if(t[a]==t[b])return false;}return true;}
// intersect with f=0
static bool cut(const Sp&S,const Form&f,Sp&T){ull e[X];int d=-1;for(int i=0;i<S.k;i++){e[i]=ev(f,S.b[i]);if(e[i])d=i;}if(d<0)return false;T.k=0;for(int i=0;i<S.k;i++)if(i!=d){Vec&t=T.b[T.k++];for(int j=0;j<V;j++)t[j]=sb(ml(e[d],S.b[i][j]),ml(e[i],S.b[d][j]));}return T.k>0;}
static bool quick(const Sp&S,const Form&f){ull a=ev(f,S.b[0]);if(!a)return false;int d=-1;ull ed=0;for(int i=1;i<S.k;i++)if((ed=ev(f,S.b[i]))){d=i;break;}if(d<0)return false;Vec t;for(int j=0;j<V;j++)t[j]=sb(ml(ed,S.b[0][j]),ml(a,S.b[d][j]));return valid(t);}
typedef pair<ull,ull> Key; struct H{size_t operator()(const Key&k)const{return k.first;}}; static unordered_set<Key,H> sn; static Vec R1,R2;
static ull mix(ull h){h^=h>>30;h*=0xbf58476d1ce4e5b9ull;h^=h>>27;h*=0x94d049bb133111ebull;return h^h>>31;}
static Key fp(const Sp&S){int k=S.k;static ull M[X][2*X];for(int i=0;i<k;i++){for(int j=0;j<k;j++){ull t=0;for(int q=0;q<V;q++)t=ad(t,ml(S.b[i][q],S.b[j][q]));M[i][j]=t;}for(int q=0;q<V;q++)M[i][k+q]=S.b[i][q];}
  for(int c=0;c<k;c++){int r=c;while(r<k&&!M[r][c])r++;if(r==k){puts("singular Gram matrix");exit(1);}if(r!=c)for(int j=0;j<k+V;j++)swap(M[r][j],M[c][j]);ull iv=inv(M[c][c]);for(int j=c;j<k+V;j++)M[c][j]=ml(M[c][j],iv);for(int i=0;i<k;i++)if(i!=c&&M[i][c]){ull q=M[i][c];for(int j=c;j<k+V;j++)if(M[c][j])M[i][j]=sb(M[i][j],ml(q,M[c][j]));}}
  static ull Pm[X][X];for(int a=0;a<V;a++)for(int b=a;b<V;b++){ull t=0;for(int i=0;i<k;i++)t=ad(t,ml(S.b[i][a],M[i][k+b]));Pm[a][b]=Pm[b][a]=t;}
  Key K{0,0};for(auto&g:G){ull q1=0,q2=0;for(int a=0;a<V;a++){ull t1=0,t2=0;for(int b=0;b<V;b++){t1=ad(t1,ml(Pm[a][b],R1[g[b]]));t2=ad(t2,ml(Pm[a][b],R2[g[b]]));}q1=ad(q1,ml(t1,R1[g[a]]));q2=ad(q2,ml(t2,R2[g[a]]));}K.first+=mix(q1);K.second+=mix(q2+12345);}return K;}
static long nodes; static vector<Sp> out;
static void rec(const Sp&S){nodes++;if(nodes%1000000==0)fprintf(stderr,"  %ld nodes, %zu solutions\n",nodes,out.size());const Vec&y=S.b[0];
  vector<Form> best;size_t bn=1e9;bool any=false;vector<Form> cur;
  auto tryl=[&](const vector<Form>&eq){cur.clear();for(auto&e:eq){if(!quick(S,e))continue;cur.push_back(e);if(cur.size()>=bn)return;}bn=cur.size();best=cur;};
  auto par=[&](const vector<Form>&v,bool pm){static thread_local vector<pair<ull,int>> t;t.clear();for(size_t i=0;i<v.size();i++){ull a=ev(v[i],y);if(pm){a=cn(a);if(!a)continue;}t.push_back({a,(int)i});}sort(t.begin(),t.end());vector<int> o;for(size_t i=0;i<t.size();){size_t j=i;while(j<t.size()&&t[j].first==t[i].first)j++;if((j-i)&1)o.push_back(t[i].second);i=j;}
    if(o.empty())return;any=true;for(int a:o){vector<Form> eq;if(pm)eq.push_back(v[a]);for(int b:o)if(b!=a){eq.push_back(comb(v[a],1,v[b],-1));if(pm)eq.push_back(comb(v[a],1,v[b],1));}tryl(eq);if(!bn)return;}};
  par(sm,false);if(any&&!bn)return;par(rfl,false);if(any&&!bn)return;
  if(useG){vector<tuple<ull,int,int>> t;for(int w=0;w<2;w++)for(size_t i=0;i<len[w].size();i++)t.push_back({cn(ev(len[w][i],y)),w,(int)i});sort(t.begin(),t.end());vector<pair<int,int>> o;
    for(size_t i=0;i<t.size();){size_t j=i;int c=0;while(j<t.size()&&get<0>(t[j])==get<0>(t[i])){c+=get<1>(t[j])?-1:1;j++;}if(c){int w=c<0;for(size_t q=i;q<j;q++)if(get<1>(t[q])==w){o.push_back({w,get<2>(t[q])});break;}}i=j;}
    if(!o.empty()){any=true;for(auto&a:o){vector<Form> eq;for(auto&b:o)if(b.first!=a.first){eq.push_back(comb(len[a.first][a.second],1,len[b.first][b.second],-1));eq.push_back(comb(len[a.first][a.second],1,len[b.first][b.second],1));}tryl(eq);if(!bn)return;}}
    if(s){par(sp,true);if(any&&!bn)return;}}
  if(!any){out.push_back(S);return;}
  for(auto&e:best){Sp T;if(!cut(S,e,T))continue;if(!sn.insert(fp(T)).second)continue;rec(T);}}
static bool doubled(const Sp&S){map<pair<ull,ull>,int> c;for(auto&e:E){ull a=S.b[0][e.first],b=S.b[0][e.second];c[{min(a,b),max(a,b)}]++;}for(auto&x:c)if(x.second&1)return false;return true;}
static string show(const Sp&S){if(S.k!=2)return "dimension "+to_string(S.k-1);Vec y=S.b[0],z=S.b[1];// remove the shift
  // the shift (1..1,0..0) lies in the space: y-y0*shift
  ull y0=y[0];for(int i=0;i<2*l;i++)y[i]=sb(y[i],y0);int f=0;while(!y[f])f++;ull iv=inv(y[f]);for(int i=0;i<V;i++)y[i]=ml(y[i],iv);
  for(long D=1;D<20000;D++){vector<long> z;bool ok=true;for(int i=0;i<V;i++){ull q=ml(y[i],D);long w=q<p/2?(long)q:-(long)(p-q);if(labs(w)>4000000){ok=false;break;}z.push_back(w);}if(!ok)continue;
    long g=0;for(long w:z)g=__gcd(g,labs(w));for(long&w:z)w/=g;string b;
    for(int h=0;h<4;h++){vector<long> q=z;if(h&1)for(long&w:q)w=-w;long mn=*min_element(q.begin(),q.begin()+2*l);vector<pair<long,long>> R[2],Q[2];for(int i=0;i<2*l;i++){long a=q[E[i].first]-mn,c=q[E[i].second]-mn;R[(i^(h>>1))&1].push_back({min(a,c),max(a,c)});}
      if(useG)for(int k=0;k<2*s;k++){long t[3]={labs(q[so(k)]),labs(q[so(k)+1]),labs(q[so(k)]+q[so(k)+1])};sort(t,t+3);Q[(k^(h>>1))&1].push_back({t[0],t[1]});}
      string o;for(int w=0;w<2;w++){sort(R[w].begin(),R[w].end());sort(Q[w].begin(),Q[w].end());o+=w?" | blue":"red";for(auto&e:R[w])o+=" "+to_string(e.first)+"-"+to_string(e.second);for(auto&e:Q[w])o+=" ("+to_string(e.first)+","+to_string(e.second)+")";}
      if(b.empty()||o<b)b=o;}
    return b;}
  return "?";}
int main(int c,char**v){l=atoi(v[1]);s=atoi(v[2]);int mode=atoi(v[3]);const char*only=c>4?v[4]:0;for(int i=0;i<X;i++)R1[i]=rng()%p,R2[i]=rng()%p;
  vector<vector<int>> parts;function<void(int,int,vector<int>)> pt=[&](int r,int m,vector<int> a){if(!r){parts.push_back(a);return;}for(int k=min(r,m);k>=2;k--){auto b=a;b.push_back(k);pt(r-k,k,b);}};pt(l,l,{});
  set<string> iso,fin;auto t0=clock();auto sec=[&]{return (double)(clock()-t0)/CLOCKS_PER_SEC;};
  for(auto&P:parts){string nm;for(int k:P)nm+=(nm.empty()?"":"+")+to_string(2*k);if(only&&nm!=only)continue;
    V=2*l;E.clear();int o=0;vector<int> off;for(int k:P){off.push_back(o);for(int i=0;i<2*k;i++)E.push_back({o+i,o+(i+1)%(2*k)});o+=2*k;}
    vector<vector<int>> gen;vector<int> id(X);iota(id.begin(),id.end(),0);for(size_t j=0;j<P.size();j++){int k=2*P[j];auto g=id;for(int i=0;i<k;i++)g[off[j]+i]=off[j]+(i+2)%k;gen.push_back(g);g=id;for(int i=0;i<k;i++)g[off[j]+i]=off[j]+(k+1-i)%k;gen.push_back(g);
      if(j&&P[j]==P[j-1]){g=id;for(int i=0;i<k;i++){g[off[j]+i]=off[j-1]+i;g[off[j-1]+i]=off[j]+i;}gen.push_back(g);}}
    {auto g=id;for(size_t j=0;j<P.size();j++)for(int i=0;i<2*P[j];i++)g[off[j]+i]=off[j]+(i+1)%(2*P[j]);gen.push_back(g);}
    set<vector<int>> grp{id};vector<vector<int>> q{id};for(size_t a=0;a<q.size();a++)for(auto&g:gen){vector<int> h(X);for(int i=0;i<X;i++)h[i]=g[q[a][i]];if(grp.insert(h).second)q.push_back(h);}G=q;
    useG=mode==1;setup();sn.clear();out.clear();nodes=0;Sp A;A.k=V;for(int i=0;i<V;i++){A.b[i].fill(0);for(int j=0;j<V;j++)A.b[i][j]=rng()%p;}rec(A);vector<Sp> L=out;long d=0;for(auto&S:L)d+=doubled(S);map<int,int> dm;for(auto&S:L)dm[S.k-1]++;
    printf("cycles %s: group %zu, nodes %ld, long parts %zu (doubled %ld), dimensions",nm.c_str(),G.size(),nodes,L.size(),d);for(auto&x:dm)printf(" %d:%d",x.first,x.second);printf(", %.0fs\n",sec());fflush(stdout);
    for(auto&S:L)if(!doubled(S)){auto t=show(S);if(iso.insert(t).second)printf("   long part %s\n",t.c_str());}fflush(stdout);
    if(mode==0&&s>0){G={id};long nd=0;int V0=2*l;for(auto&S:L)if(!doubled(S)){V=2*l+4*s;useG=true;setup();sn.clear();out.clear();nodes=0;Sp T;T.k=S.k+4*s;for(int i=0;i<T.k;i++){T.b[i].fill(0);for(int j=0;j<S.k;j++){ull r=rng()%p;for(int q=0;q<V0;q++)T.b[i][q]=ad(T.b[i][q],ml(r,S.b[j][q]));}for(int q=V0;q<V;q++)T.b[i][q]=rng()%p;}rec(T);nd+=nodes;for(auto&U:out){auto t=show(U);if(fin.insert(t).second)printf("   COMPLETE %s\n",t.c_str());}V=V0;useG=false;}printf("   completions: %ld nodes, %.0fs\n",nd,sec());fflush(stdout);}}
  printf("l=%d s=%d mode %d: complete solutions %zu\n",l,s,mode,fin.size());}
