// Cherche P,Q entiers non symetriques avec D=f_P f_Q invariant par x->zeta x (zeta d'ordre p) alors que PQ n'est pas dans y^k Z[y^p].
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long U;typedef unsigned __int128 W;static U M;
static U mul(U a,U b){return (W)a*b%M;}static U pw(U a,U e){U r=1;while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;}static U inv(U a){return pw(a,M-2);}
static bool pr(U n){for(U a:{2,3,5,7,11,13,17,19,23,29,31,37}){U d=n-1;int s=0;while(!(d&1))d>>=1,s++;U o=M;M=n;U x=pw(a,d);bool ok=x==1||x==n-1;for(int i=1;i<s&&!ok;i++){x=mul(x,x);ok=x==n-1;}M=o;if(!ok)return false;}return true;}
int main(int c,char**v){int p=atoi(v[1]),C=atoi(v[2]),Dm=atoi(v[3]);U q=(1ull<<60)/p*p+1;while(!pr(q))q+=p;M=q;U z=1;for(U g=2;z==1;g++)z=pw(g,(q-1)/p);
 mt19937_64 rg(5);const int K=2;U X[K][2][6];for(int k=0;k<K;k++){U x=rg()%q,y=rg()%q;for(int s=0;s<2;s++){U a=s?mul(x,z):x,b=y,e=inv(mul(a,b));U t[6]={a,b,e,inv(a),inv(b),mul(a,b)};memcpy(X[k][s],t,sizeof t);}}
 struct R{U a,b;int id;};vector<vector<signed char>> P;vector<R> r;long n=0,semi=0;
 for(int d=2;d<=Dm;d++){vector<int> a(d+1,-C);a[0]=1;auto adv=[&](){for(int i=1;i<=d;i++){if(++a[i]<=C)return true;a[i]=-C;}return false;};
  do{if(!a[d])continue;bool sy=true,an=true;for(int i=0;i<=d;i++){if(a[i]!=a[d-i])sy=false;if(a[i]!=-a[d-i])an=false;}if(sy||an)continue;n++;
   U w[K];bool bad=false;for(int k=0;k<K;k++){U f[2];for(int s=0;s<2;s++){U e[6];for(int i=0;i<6;i++){U t=0;for(int j=d;j>=0;j--)t=(mul(t,X[k][s][i])+(a[j]+(U)q))%q;e[i]=t;}f[s]=(mul(mul(e[0],e[1]),e[2])+q-mul(mul(e[3],e[4]),e[5]))%q;}if(!f[0]||!f[1])bad=true;else w[k]=mul(f[0],inv(f[1]));}
   if(bad)continue;if(w[0]==w[1]&&w[0]==1){semi++;continue;}
   r.push_back({w[0],w[1],(int)P.size()});P.emplace_back(a.begin(),a.end());}while(adv());}
 sort(r.begin(),r.end(),[](const R&x,const R&y){return tie(x.a,x.b)<tie(y.a,y.b);});long hit=0;
 for(auto&x:r){U A=inv(x.a),B=inv(x.b);auto it=lower_bound(r.begin(),r.end(),R{A,B,0},[](const R&x,const R&y){return tie(x.a,x.b)<tie(y.a,y.b);});
  for(;it!=r.end()&&it->a==A&&it->b==B;++it)if(x.id<=it->id){auto&a=P[x.id];auto&b=P[it->id];int d=a.size()+b.size()-2;vector<int> t(d+1);for(size_t i=0;i<a.size();i++)for(size_t j=0;j<b.size();j++)t[i+j]+=a[i]*b[j];bool ok=true;for(int i=0;i<=d;i++)if(i%p&&t[i])ok=false;
   if(ok)continue;hit++;{bool ab=true;vector<int> u(d+1);for(size_t i=0;i<a.size();i++)for(size_t j=0;j<b.size();j++)u[i+b.size()-1-j]+=a[i]*b[j];for(int i=0;i<=d;i++){if(t[i]!=0&&t[i]!=1)ab=false;if(u[i]!=0&&u[i]!=1)ab=false;}bool neg=true;for(int i=0;i<=d;i++){if(t[i]!=0&&t[i]!=-1)neg=false;if(u[i]!=0&&u[i]!=-1)neg=false;}if(ab||neg){printf("ENSEMBLES ");printf("CONTRE-EXEMPLE P=");for(int u:a)printf("%d ",u);printf(" Q=");for(int u:b)printf("%d ",u);puts("");}}}}
 printf("p=%d |coef|<=%d deg<=%d : %ld polynomes, semi-invariants %ld, contre-exemples %ld\n",p,C,Dm,n,semi,hit);}
