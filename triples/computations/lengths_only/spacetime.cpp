// Square grids S x S: twins for the plane (t^2 + x^2) and for space-time (t^2 - x^2). Usage: ./mink S sign max_points
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;static int NP=0; typedef unsigned long long ull; static int X[27][3],D[27][27]; static U tab[48][3][512]; static ull h2[27][27],h3[27][27][27]; static vector<ull> h4v;
static ull rnd(ull x){x+=0x9e3779b97f4a7c15ull;x=(x^x>>30)*0xbf58476d1ce4e5b9ull;x=(x^x>>27)*0x94d049bb133111ebull;return x^x>>31;}
static ull shape(vector<int> q){sort(q.begin(),q.end());int k=q.size();vector<int> b;bool f=true;do{vector<int> x;for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)x.push_back(D[q[i]][q[j]]);if(f||x<b){b=x;f=false;}}while(next_permutation(q.begin(),q.end()));ull h=k;for(int v:b)h=rnd(h*31+v);return h;}
static ull&H4(int a,int b,int c,int d){return h4v[((a*27+b)*27+c)*27+d];}
static vector<int> pts(U s){vector<int> p;for(;s;s&=s-1)p.push_back(__builtin_ctz(s));return p;}
static ull k3(U s){int p[27],n=0;for(;s;s&=s-1)p[n++]=__builtin_ctz(s);ull h=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)h+=h3[p[i]][p[j]][p[k]];return h;}
static ull k2(U s){auto p=pts(s);ull h=0;for(size_t i=0;i<p.size();i++)for(size_t j=i+1;j<p.size();j++)h+=h2[p[i]][p[j]];return h;}
static ull k4(U s){auto p=pts(s);int n=p.size();ull h=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)for(int l=k+1;l<n;l++)h+=H4(p[i],p[j],p[k],p[l]);return h;}
static bool iso(U s,U t){auto a=pts(s),b=pts(t);int n=a.size();auto prof=[&](vector<int>&p){vector<ull> r;for(int x:p){ull h=0;for(int y:p)if(x!=y)h+=rnd(D[x][y]);r.push_back(h);}return r;};auto pa=prof(a),pb=prof(b);auto u=pa,v=pb;sort(u.begin(),u.end());sort(v.begin(),v.end());if(u!=v)return false;vector<int> m(n);vector<char> us(n,0);
 function<bool(int)> go=[&](int i){if(i==n)return true;for(int j=0;j<n;j++)if(!us[j]&&pa[i]==pb[j]){bool ok=true;for(int k=0;k<i&&ok;k++)ok=D[a[k]][a[i]]==D[b[m[k]]][b[j]];if(ok){us[j]=1;m[i]=j;if(go(i+1))return true;us[j]=0;}}return false;};return go(0);}
int main(int c,char**v){int S=atoi(v[1]),sg=atoi(v[2]),top=atoi(v[3]);NP=S*S;for(int i=0;i<NP;i++){X[i][0]=i/S;X[i][1]=i%S;X[i][2]=0;}
 for(int i=0;i<NP;i++)for(int j=0;j<NP;j++){int t=X[i][0]-X[j][0],x=X[i][1]-X[j][1];D[i][j]=t*t+sg*x*x;}
 h4v.assign(27*27*27*27,0);for(int i=0;i<NP;i++)for(int j=i+1;j<NP;j++){h2[i][j]=rnd((ull)(long long)D[i][j]);for(int k=j+1;k<NP;k++){h3[i][j][k]=shape({i,j,k});for(int l=k+1;l<NP;l++)H4(i,j,k,l)=shape({i,j,k,l});}}
 U f0=0,f1=0;for(int i=0;i<NP;i++){if(!X[i][0])f0|=1u<<i;if(!X[i][1])f1|=1u<<i;}
 vector<vector<pair<ull,U>>> by(NP+1);for(U s=1;s<1u<<NP;s++){int n=__builtin_popcount(s);if(n<3||n>top||!(s&f0)||!(s&f1))continue;by[n].push_back({k3(s),s});}
 for(int n=3;n<=top;n++){auto&H=by[n];sort(H.begin(),H.end());long p3=0,p4=0;pair<U,U> e;for(size_t i=0;i<H.size();){size_t j=i;while(j<H.size()&&H[j].first==H[i].first)j++;if(j-i>1){vector<U> R;for(size_t q=i;q<j;q++){bool nw=true;for(U r:R)if(iso(r,H[q].second)){nw=false;break;}if(nw)R.push_back(H[q].second);}
    for(size_t x=0;x<R.size();x++)for(size_t y=x+1;y<R.size();y++){if(!p3)e={R[x],R[y]};p3++;if(n>4&&k4(R[x])==k4(R[y])){if(!p4)e={R[x],R[y]};p4++;}}}i=j;}
  printf("%s n=%d same triangles %ld same 4-groups %ld",sg>0?"space    ":"spacetime",n,p3,p4);if(p3){printf(" A=");for(int x:pts(e.first))printf("(%d,%d)",X[x][0],X[x][1]);printf(" B=");for(int x:pts(e.second))printf("(%d,%d)",X[x][0],X[x][1]);}puts("");fflush(stdout);}}
