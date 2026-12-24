// All subsets of the 3x3x3 grid, up to the 48 symmetries. Pairs that are not congruent (reflections allowed) with the same
// distances / triangles / 4-point shapes / 5-point shapes. Additive 64-bit hashes of multisets of shapes.
#include <bits/stdc++.h>
using namespace std;  typedef unsigned long long ull;typedef ull U; static int X[64][3],D[64][64]; static U tab[48][8][256]; static ull h2[64][64],h3[64][64][64]; static vector<ull> h4v;
static ull rnd(ull x){x+=0x9e3779b97f4a7c15ull;x=(x^x>>30)*0xbf58476d1ce4e5b9ull;x=(x^x>>27)*0x94d049bb133111ebull;return x^x>>31;}
static ull shape(vector<int> q){sort(q.begin(),q.end());int k=q.size();vector<int> b;bool f=true;do{vector<int> x;for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)x.push_back(D[q[i]][q[j]]);if(f||x<b){b=x;f=false;}}while(next_permutation(q.begin(),q.end()));ull h=k;for(int v:b)h=rnd(h*31+v);return h;}
static ull&H4(int a,int b,int c,int d){return h4v[((a*64+b)*64+c)*64+d];}
static vector<int> pts(U s){vector<int> p;for(;s;s&=s-1)p.push_back(__builtin_ctzll(s));return p;}
static ull k3(U s){int p[64],n=0;for(;s;s&=s-1)p[n++]=__builtin_ctzll(s);ull h=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)h+=h3[p[i]][p[j]][p[k]];return h;}
static ull k2(U s){auto p=pts(s);ull h=0;for(size_t i=0;i<p.size();i++)for(size_t j=i+1;j<p.size();j++)h+=h2[p[i]][p[j]];return h;}
static ull k4(U s){auto p=pts(s);int n=p.size();ull h=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)for(int l=k+1;l<n;l++)h+=H4(p[i],p[j],p[k],p[l]);return h;}
static bool iso(U s,U t){auto a=pts(s),b=pts(t);int n=a.size();auto prof=[&](vector<int>&p){vector<ull> r;for(int x:p){ull h=0;for(int y:p)if(x!=y)h+=rnd(D[x][y]);r.push_back(h);}return r;};auto pa=prof(a),pb=prof(b);auto u=pa,v=pb;sort(u.begin(),u.end());sort(v.begin(),v.end());if(u!=v)return false;vector<int> m(n);vector<char> us(n,0);
 function<bool(int)> go=[&](int i){if(i==n)return true;for(int j=0;j<n;j++)if(!us[j]&&pa[i]==pb[j]){bool ok=true;for(int k=0;k<i&&ok;k++)ok=D[a[k]][a[i]]==D[b[m[k]]][b[j]];if(ok){us[j]=1;m[i]=j;if(go(i+1))return true;us[j]=0;}}return false;};return go(0);}
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]);for(int i=0;i<64;i++){X[i][0]=i/16;X[i][1]=i/4%4;X[i][2]=i%4;}for(int i=0;i<64;i++)for(int j=0;j<64;j++){D[i][j]=0;for(int c=0;c<3;c++)D[i][j]+=(X[i][c]-X[j][c])*(X[i][c]-X[j][c]);}
 int g=0,pm[3]={0,1,2};do for(int f=0;f<8;f++,g++){int im[64];for(int i=0;i<64;i++){int y[3];for(int c=0;c<3;c++){y[c]=X[i][pm[c]];if(f>>c&1)y[c]=3-y[c];}im[i]=y[0]*16+y[1]*4+y[2];}for(int w=0;w<8;w++)for(int b=0;b<256;b++){U r=0;for(int k=0;k<8;k++)if(b>>k&1)r|=1ull<<im[w*8+k];tab[g][w][b]=r;}}while(next_permutation(pm,pm+3));
 h4v.assign(64*64*64*64,0);for(int i=0;i<64;i++)for(int j=i+1;j<64;j++){h2[i][j]=rnd(D[i][j]);for(int k=j+1;k<64;k++){h3[i][j][k]=shape({i,j,k});for(int l=k+1;l<64;l++)H4(i,j,k,l)=shape({i,j,k,l});}}
 U face[3]={0,0,0};for(int i=0;i<64;i++)for(int c=0;c<3;c++)if(!X[i][c])face[c]|=1ull<<i;
 for(int n=n0;n<=n1;n++){vector<pair<ull,U>> H;U s=(1ull<<n)-1;while(true){ if((s&face[0])&&(s&face[1])&&(s&face[2])){ // touches the three faces: every shape has such a placement
     bool ok=true;for(int q=1;q<48&&ok;q++){U r=0;for(int w=0;w<8;w++)r|=tab[q][w][s>>(8*w)&255];if(r<s&&(r&face[0])&&(r&face[1])&&(r&face[2]))ok=false;}if(ok)H.push_back({k3(s),s});}
    U a=s&-s,b=s+a;if(b==0||b<s)break;s=b|(((b^s)/a)>>2);if(!s)break;}
  sort(H.begin(),H.end());long p3=0,p4=0;for(size_t i=0;i<H.size();){size_t j=i;while(j<H.size()&&H[j].first==H[i].first)j++;if(j-i>1){vector<U> R;for(size_t q=i;q<j;q++){bool nw=true;for(U r:R)if(iso(r,H[q].second)){nw=false;break;}if(nw)R.push_back(H[q].second);}
    for(size_t x=0;x<R.size();x++)for(size_t y=x+1;y<R.size();y++){p3++;if(n>4&&k4(R[x])==k4(R[y])){p4++;printf("4-DECK A=");for(int w=0;w<2;w++){for(int z:pts(w?R[y]:R[x]))printf("%d%d%d ",X[z][0],X[z][1],X[z][2]);if(!w)printf("B=");}puts("");}}}i=j;}
  printf("4x4x4 n=%d sets %zu same triangles %ld same 4-point shapes %ld\n",n,H.size(),p3,p4);fflush(stdout);}}
