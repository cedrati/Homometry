// Do two lists of families cover each other? Random points of each family of one list must lie in a family of the other,
// up to the order of the triples, the order of the two gaps, and the exchange of A and B. Arithmetic modulo a prime: a test, not a proof.
// usage: ./compare m first_list second_list points_per_family
#include <bits/stdc++.h>
using namespace std;typedef long long ll;const ll P=2147483629LL;int m;
struct Fam{int d;vector<vector<ll>> r;vector<array<int,3>> piv;vector<vector<ll>> inv;}; // piv: coordinate indexes
ll pw(ll a,ll e){ll r=1;a%=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
bool prep(Fam&f){int d=f.r.size();f.d=d;// choose d independent coordinates, by types
 vector<int> co;vector<vector<ll>> M;auto rank=[&](vector<vector<ll>> A){int rk=0;for(size_t c=0;c<A[0].size()&&rk<(int)A.size();c++){int p=-1;for(size_t i=rk;i<A.size();i++)if(A[i][c]%P){p=i;break;}if(p<0)continue;swap(A[p],A[rk]);ll iv=pw((A[rk][c]%P+P)%P,P-2);for(size_t i=rk+1;i<A.size();i++){ll q=A[i][c]%P*iv%P;for(size_t j=c;j<A[0].size();j++)A[i][j]=((A[i][j]-q*A[rk][j])%P+P)%P;}rk++;}return rk;};
 // reduce rays to a basis first
 vector<vector<ll>> B;for(auto&v:f.r){B.push_back(v);if(rank(B)<(int)B.size())B.pop_back();}f.r=B;d=f.d=B.size();
 for(int c=0;c<4*m&&(int)co.size()<d;c++){vector<ll> col;for(auto&v:f.r)col.push_back(v[c]);M.push_back(col);if(rank(M)<(int)M.size())M.pop_back();else co.push_back(c);}
 f.piv.clear();for(int c:co)f.piv.push_back({c/2,c%2,c});
 vector<vector<ll>> A(d,vector<ll>(2*d));for(int i=0;i<d;i++){for(int j=0;j<d;j++)A[i][j]=(f.r[j][co[i]]%P+P)%P;A[i][d+i]=1;}
 for(int c=0;c<d;c++){int p=c;while(p<d&&!A[p][c])p++;if(p==d)return false;swap(A[p],A[c]);ll iv=pw(A[c][c],P-2);for(auto&x:A[c])x=x*iv%P;for(int i=0;i<d;i++)if(i!=c&&A[i][c]){ll q=A[i][c];for(int j=0;j<2*d;j++)A[i][j]=((A[i][j]-q*A[c][j])%P+P)%P;}}
 f.inv.assign(d,vector<ll>(d));for(int i=0;i<d;i++)for(int j=0;j<d;j++)f.inv[i][j]=A[i][d+j];return true;}
typedef vector<pair<ll,ll>> VT;
VT ty(const vector<ll>&x,int g){VT v;for(int i=0;i<m;i++){ll a=x[2*(i+g*m)],b=x[2*(i+g*m)+1];v.push_back({min(a,b),max(a,b)});}sort(v.begin(),v.end());return v;}
bool inside(const VT&A,const VT&B,const Fam&f){int d=f.d;set<int> tt;for(auto&p:f.piv)tt.insert(p[0]);vector<int> T(tt.begin(),tt.end());
 vector<array<ll,2>> asg(4*m);vector<int> used(2*m,0);bool ok=false;
 function<void(int)> go=[&](int k){if(ok)return;if(k==(int)T.size()){vector<ll> y(d),c(d,0);for(int i=0;i<d;i++)y[i]=asg[f.piv[i][0]][f.piv[i][1]]%P;for(int i=0;i<d;i++)for(int j=0;j<d;j++)c[i]=(c[i]+f.inv[i][j]*y[j])%P;
   vector<ll> x(4*m,0);const VT*S[2]={&A,&B};VT rest;for(int g=0;g<2;g++){VT v;for(int t=0;t<m;t++){ll e[2]={0,0};for(int z=0;z<2;z++)for(int j=0;j<d;j++)e[z]=(e[z]+c[j]*(f.r[j][2*(t+g*m)+z]%P+P))%P;v.push_back({min(e[0],e[1]),max(e[0],e[1])});if(!binary_search(S[g]->begin(),S[g]->end(),v.back()))return;}sort(v.begin(),v.end());if(v!=*S[g])return;}ok=true;return;}
  int t=T[k];const VT&S=t<m?A:B;int off=t<m?0:m;for(int i=0;i<m;i++)if(!used[off+i]){used[off+i]=1;for(int o=0;o<2;o++){asg[t]={o?S[i].second:S[i].first,o?S[i].first:S[i].second};go(k+1);}used[off+i]=0;}};
 go(0);return ok;}
int main(int c,char**v){m=atoi(v[1]);vector<Fam> X,Y;string l;{ifstream f(v[2]);while(getline(f,l)){istringstream s(l);int mm,d,n;s>>mm>>d>>n;Fam F;F.r.assign(n,vector<ll>(4*m));for(auto&r:F.r)for(int i=0;i<2*m;i++)s>>r[i];vector<int> b(2*m);for(auto&x:b)s>>x;for(auto&r:F.r)for(int i=0;i<2*m;i++){int t=b[i];r[2*m+i]=t%3==2?r[t/3*2]+r[t/3*2+1]:r[t/3*2+t%3];}X.push_back(F);}}
 {ifstream f(v[3]);while(getline(f,l)){istringstream s(l);int mm,d,n;s>>mm>>d>>n;Fam F;F.r.assign(n,vector<ll>(4*m));for(auto&r:F.r)for(auto&x:r)s>>x;Y.push_back(F);}}
 mt19937 g(7);int K=atoi(v[4]);
 auto pts=[&](vector<Fam>&U){vector<vector<vector<ll>>> R;for(auto&f:U){vector<vector<ll>> q;for(int k=0;k<K;k++){vector<ll> x(4*m,0);for(auto&r:f.r){ll a=g()%997+1;for(int i=0;i<4*m;i++)x[i]+=a*r[i];}q.push_back(x);}R.push_back(q);}return R;};
 auto px=pts(X),py=pts(Y);for(auto&f:X)prep(f);for(auto&f:Y)prep(f);
 auto cover=[&](vector<vector<vector<ll>>>&pp,vector<Fam>&U,const char*name){long tot=0,miss=0;vector<int> bad;for(size_t i=0;i<pp.size();i++){int b=0;for(auto&x:pp[i]){tot++;VT A=ty(x,0),B=ty(x,1);bool ok=false;for(auto&f:U)if(inside(A,B,f)||inside(B,A,f)){ok=true;break;}if(!ok)b++;}miss+=b;if(b)bad.push_back(i+1);}printf("%s: %zu families, %ld points, %ld not covered, families",name,pp.size(),tot,miss);for(size_t i=0;i<bad.size()&&i<20;i++)printf(" %d",bad[i]);puts("");fflush(stdout);};
 cover(px,Y,"first in second");cover(py,X,"second in first");}
