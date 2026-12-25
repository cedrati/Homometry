// Pairs obtained by moving a part X = x0 + {0,a,b} of A = X u Y: B = (X+s) u Y.
// Homometric <=> U T° = U° T, with T = 1+z^a+z^b, Y = z^y0 U, deg U = d, and s = 2y0 + d - 2x0 - b.
// Usage: ./moved b_max d_max        (gcd(a,b)=1), or with a third argument: gcd(a,b)>1 only.
// All U (0/1, U(0)=1, deg d) are generated coefficient by coefficient; then every placement x0 is tried. m = unmatched triples.
#include <bits/stdc++.h>
using namespace std; static int a,b,d,T[64],Tr[64],U[128]; static map<int,long> cnt[200]; static long nU=0;
static int mcount(const vector<int>&A,const vector<int>&B){static int M[256][256];int N=0;for(int x:A)N=max(N,x);for(int x:B)N=max(N,x);vector<pair<int,int>> touched;
 for(int s=0;s<2;s++){const vector<int>&X=s?B:A;int n=X.size();for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){int p=X[j]-X[i],q=X[k]-X[j];if(p>q)swap(p,q);M[p][q]+=s?-1:1;touched.push_back({p,q});}}
 int m=0;for(auto&t:touched){int v=M[t.first][t.second];if(v>0)m+=v;M[t.first][t.second]=0;if(v<0){}}return m;}
static set<pair<vector<int>,vector<int>>> seenp;
static void leaf(){nU++;vector<int> Y;for(int i=0;i<=d;i++)if(U[i])Y.push_back(i);
 for(int x0=-b-d-2;x0<=d+b+2;x0++){int s=d-2*x0-b;if(!s)continue;set<int> X={x0,x0+a,x0+b},Xs={x0+s,x0+a+s,x0+b+s};bool ok=true;for(int x:X)if(x>=0&&x<=d&&U[x])ok=false;for(int x:Xs)if(x>=0&&x<=d&&U[x])ok=false;if(!ok)continue;
  vector<int> A(Y),B(Y);for(int x:X)A.push_back(x);for(int x:Xs)B.push_back(x);sort(A.begin(),A.end());sort(B.begin(),B.end());int mA=A[0],mB=B[0];for(int&x:A)x-=mA;for(int&x:B)x-=mB;
  int NA=A.back();if(B.back()!=NA)continue; vector<int> Br(B);for(int&x:Br)x=NA-x;sort(Br.begin(),Br.end());if(A==B||A==Br)continue;
  auto key=make_pair(min(A,min(B,Br)),max(A,min(B,Br)));vector<int> Ar(A);for(int&x:Ar)x=NA-x;sort(Ar.begin(),Ar.end());auto key2=make_pair(min(Ar,min(B,Br)),max(Ar,min(B,Br)));key=min(key,key2);
  if(!seenp.insert(key).second)continue;int m=mcount(A,B);int n=A.size();cnt[min(n,199)][m]++;if(m<=9&&n>=10){printf("m=%d n=%d tile {0,%d,%d} A=",m,n,a,b);for(int x:A)printf("%d ",x);printf("B=");for(int x:B)printf("%d ",x);puts("");}}}
// coefficient k of U*Tr - U°*T, where U°_j = U[d-j]
static void rec(int k){ // U[0..k-1] and U[d-k+1..d] are set
 if(2*k>d){for(int c=0;c<=d+b;c++){int v=0;for(int j=0;j<=b;j++){if(c-j<0||c-j>d)continue;v+=U[c-j]*Tr[j]-U[d-(c-j)]*T[j];}if(v)return;}leaf();return;}
 for(int u=0;u<2;u++){U[k]=u;int v=0;for(int j=1;j<=b&&j<=k;j++)v+=U[k-j]*Tr[j]-U[d-(k-j)]*T[j];v+=U[k];// = U[d-k]*T0
  int r=v;if(2*k==d){if(r!=U[k])continue;rec(k+1);continue;} if(r<0||r>1)continue;U[d-k]=r;rec(k+1);}
 U[k]=0;U[d-k]=0;}
int main(int c,char**v){int bmax=atoi(v[1]),dmax=atoi(v[2]);for(b=3;b<=bmax;b++)for(a=1;a<b;a++){if(2*a==b)continue;if((__gcd(a,b)==1)!=(c<=3))continue;memset(T,0,sizeof T);memset(Tr,0,sizeof Tr);T[0]=T[a]=T[b]=1;Tr[0]=Tr[b-a]=Tr[b]=1;
  for(d=1;d<=dmax;d++){memset(U,0,sizeof U);U[0]=1;U[d]=1;rec(1);}}
 fprintf(stderr,"U found %ld, pairs %zu\n",nU,seenp.size());for(int n=0;n<200;n++)if(cnt[n].size()){fprintf(stderr,"n=%d:",n);int k=0;for(auto&x:cnt[n]){if(k++<8)fprintf(stderr," m%d:%ld",x.first,x.second);}fprintf(stderr,"\n");}}
