// Test of note 17 (identical ends) on every homometric non congruent pair, for each diameter N, in both orientations.
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef unsigned long long ull; typedef map<int,int> P;
static int N; static U rv(U s){U r=0;for(int i=0;i<=N;i++)if(s>>i&1)r|=1u<<(N-i);return r;}
static P mul(const P&a,const P&b,int c=1){P r;for(auto&x:a)for(auto&y:b)r[x.first+y.first]+=c*x.second*y.second;return r;}
static void add(P&a,const P&b,int c=1){for(auto&x:b)a[x.first]+=c*x.second;}
static bool nul(const P&a){for(auto&x:a)if(x.second)return false;return true;}
static int T[40][40];
static void tri(U s,int g){vector<int>e;for(int i=0;i<=N;i++)if(s>>i&1)e.push_back(i);int m=e.size();for(int i=0;i<m;i++)for(int j=i+1;j<m;j++)for(int k=j+1;k<m;k++)T[e[j]-e[i]][e[k]-e[j]]+=g;}
int main(int c,char**v){ull Z[40],x=88172645463325252ull;for(int i=0;i<40;i++){x^=x<<13;x^=x>>7;x^=x<<17;Z[i]=x|1;}
 long pairs=0,cas=0,sym=0,det=0,bad=0,cross=0;int maxsym=0;
 for(N=5;N<=atoi(v[1]);N++){vector<pair<ull,U>>a;for(U t=0;t<1u<<(N-1);t++){U s=1u|t<<1|1u<<N;if(rv(s)<s)continue;ull h=0;for(int d=1;d<=N;d++)h+=Z[d]*__builtin_popcount(s&s>>d);a.push_back({h,s});}
  sort(a.begin(),a.end());
  for(size_t i=0;i<a.size();){size_t j=i;while(j<a.size()&&a[j].first==a[i].first)j++;
   for(size_t p=i;p<j;p++)for(size_t q=p+1;q<j;q++){pairs++;for(int fl=0;fl<2;fl++){cas++;U A=a[p].second,B=fl?rv(a[q].second):a[q].second;
     memset(T,0,sizeof T);tri(A,1);tri(B,-1);
     auto un=[&](int l,int r){return T[l][r]+T[r][l];}; // unoriented excess, per orientation
     auto Tk=[&](int u){P r;for(int w=-N;w<=2*N;w++){int s=0;if(w>0&&w<u)s=un(w,u-w);else if(w>u&&w-u<=N&&w<=N)s=un(u,w-u);else if(w<0&&u-w<=N)s=un(-w,u);if(s)r[w]=s;}return r;};
     auto Sk=[&](int m){P r;for(int z=0;z<=m;z++)if(A>>z&1&&A>>(N-m+z)&1)r[-z]+=1;return r;};
     auto Sp=[&](int m){P r;for(int z=0;z<=m;z++)if(A>>(m-z)&1&&A>>(N-z)&1)r[-z]+=1;return r;};
     int J=0;while(((A>>J^B>>J)&1)==0&&((A>>(N-J)^B>>(N-J))&1)==0)J++;
     int K=1;while(K<=N&&((A>>K^A>>(N-K))&1)==0)K++;
     P E;for(int z=0;z<=N;z++){int e=(int)(A>>z&1)-(int)(B>>z&1);if(e)E[z]=e;}
     P T0=Tk(N);int cs=0;
     for(int m=1;m<min(J,K);m++)if((A>>m|A>>(N-m))&1){cs++;P d=Tk(N-m);if(nul(d))bad++;add(d,mul(Sk(m),T0),-1);if(!nul(d))bad++;sym++;}
     maxsym=max(maxsym,cs);
     if(K<J){det++;int sg=(A>>K&1)?1:-1;P l;for(auto&e:E){l[e.first-K]+=sg*e.second;l[e.first]-=sg*e.second;}P r=Tk(N-K);add(r,mul(Sp(K),T0),-1);add(l,r,-1);if(!nul(l))bad++;
       for(int m=K+1;m<J;m++){cross++;P sd=Sk(m);add(sd,Sp(m),-1);P L=mul(sd,E);P R=Tk(N-m);add(R,mul(Sp(m),T0),-1);add(L,R,-1);if(!nul(L))bad++;}}
   }}i=j;}
  printf("diameter<=%d pairs %ld (both orientations %ld) symmetric positions %ld (max per pair %d) asymmetry first %ld later slices %ld violations %ld\n",N,pairs,cas,sym,maxsym,det,cross,bad);fflush(stdout);}}
