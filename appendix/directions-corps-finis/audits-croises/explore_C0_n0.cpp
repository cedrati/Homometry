#include <bits/stdc++.h>
using namespace std;
int p,N,KMAX; struct Line{int a,w;}; vector<Line> lines; vector<vector<int>> itime;
long long checked=0,free_count=0,ret_count=0,bound_violations=0,cross_violations=0;
int max_tau=0; long long tau_hist[50]={0};
void evaluate(const vector<int>& A,int x){
 int k=A.size(); unsigned T=0,HX=0;
 for(int i=0;i<k;i++){int t=itime[x][A[i]];if(t>=0)HX|=1u<<t;for(int j=0;j<i;j++){t=itime[A[j]][A[i]];if(t>=0)T|=1u<<t;}}
 ++checked;if(HX&~T)return;++free_count;
 for(int d=0;d<k;d++){unsigned Tr=0,Hr=0;for(int i=0;i<k;i++)if(i!=d){int t=itime[x][A[i]];if(t>=0)Hr|=1u<<t;for(int j=0;j<i;j++)if(j!=d){t=itime[A[j]][A[i]];if(t>=0)Tr|=1u<<t;}}if((Hr&~Tr)==0)return;}
 ++ret_count;
 unsigned pin[16]={0},all=(1u<<k)-1;
 for(int t=0;t<p;t++){unsigned common=all;bool has=false;for(int i=0;i<k;i++)for(int j=0;j<i;j++)if(itime[A[j]][A[i]]==t){common&=(1u<<i)|(1u<<j);has=true;}if(has)pin[t]=common;}
 unsigned A1=0;vector<pair<int,int>> qedges;int U=0;
 for(int t=0;t<p;t++)if(T>>t&1u){int z=__builtin_popcount(pin[t]);if(z==1)A1|=pin[t];else if(z==2){int u=__builtin_ctz(pin[t]),v=__builtin_ctz(pin[t]&(pin[t]-1));qedges.push_back({u,v});}else if(z==0)U++;}
 vector<int> parent(k);iota(parent.begin(),parent.end(),0);
 function<int(int)> root=[&](int v){return parent[v]==v?v:parent[v]=root(parent[v]);};
 for(auto [u0,v0]:qedges){int u=root(u0),v=root(v0);if(u!=v)parent[u]=v;}
 vector<int> vertices(k,0),edges(k,0);for(int i=0;i<k;i++)vertices[root(i)]++;for(auto [u,v]:qedges)edges[root(u)]++;
 int tau=0;for(int i=0;i<k;i++)if(root(i)==i&&vertices[i]>=2&&vertices[i]==edges[i]+1){bool inA2=true;for(int j=0;j<k;j++)if(root(j)==i&&(A1>>j&1u))inA2=false;if(inA2)tau++;}
 tau_hist[tau]++;max_tau=max(max_tau,tau);
 if(k>__builtin_popcount(T)+1)bound_violations++;
 if(U<tau-1)cross_violations++;
}
void enumerate(vector<int>& A,int next,int k){if((int)A.size()==k){for(int x=0;x<N;x++)if(find(A.begin(),A.end(),x)==A.end())evaluate(A,x);return;}for(int i=next;i<=N-(k-(int)A.size());i++){A.push_back(i);enumerate(A,i+1,k);A.pop_back();}}
int main(int argc,char**argv){
 p=argc>1?atoi(argv[1]):5;KMAX=argc>2?atoi(argv[2]):p*(p-1)-1;
 for(int a=0;a<p;a++)for(int w=1;w<p;w++)lines.push_back({a,w});N=lines.size();
 itime.assign(N,vector<int>(N,-1));
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){if(lines[i].w==lines[j].w)continue;int num=(lines[j].a-lines[i].a)%p;if(num<0)num+=p;int den=(lines[i].w-lines[j].w)%p;if(den<0)den+=p;int inv=1;while((den*inv)%p!=1)inv++;itime[i][j]=(num*inv)%p;}
 for(int k=2;k<=min(KMAX,N-1);k++){vector<int>A;enumerate(A,0,k);}
 cout<<"p="<<p<<" |A|<="<<KMAX<<" checked="<<checked<<" free="<<free_count<<" RET="<<ret_count<<" C0 violations="<<bound_violations<<" |U|<tau-1 violations="<<cross_violations<<" max_tau="<<max_tau<<"\n";
 for(int t=0;t<=max_tau;t++)if(tau_hist[t])cout<<"tau="<<t<<" : "<<tau_hist[t]<<"\n";
 return (bound_violations||cross_violations)?1:0;
}
