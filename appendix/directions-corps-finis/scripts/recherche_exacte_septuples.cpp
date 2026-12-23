#include <bits/stdc++.h>
using namespace std;
using u128=__uint128_t;
int ps[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
uint64_t masks[24]; int chosen[7];
u128 best=0; unsigned long long cnt=0,nodes=0,ties=0; vector<array<int,7>> winners;
u128 numerator(){u128 n=1;for(int i=0;i<24;i++){int p=ps[i],nu=__builtin_popcountll(masks[i]); n*= (unsigned)(p-nu);}return n;}
string str(u128 x){if(!x)return "0";string s;while(x){s.push_back('0'+x%10);x/=10;}reverse(s.begin(),s.end());return s;}
void dfs(int depth,int start){nodes++;if(depth==7){cnt++;u128 n=numerator();if(n>best){best=n;ties=0;winners.clear();}if(n==best){ties++;array<int,7>a;copy(chosen,chosen+7,a.begin());winners.push_back(a);}return;}
 int remain=7-depth;for(int i=start;i<=100-remain+1;i++){int h=2*i;uint64_t old[24];for(int j=0;j<24;j++){old[j]=masks[j];masks[j]|=1ULL<<(h%ps[j]);}bool ok=true;for(int j=0;j<3;j++)if(__builtin_popcountll(masks[j])==ps[j])ok=false;if(ok){chosen[depth]=h;dfs(depth+1,i+1);}for(int j=0;j<24;j++)masks[j]=old[j];}}
int main(){for(int j=0;j<24;j++)masks[j]=1;chosen[0]=0;dfs(1,1);cout<<"admissible="<<cnt<<" nodes="<<nodes<<" max_numerator="<<str(best)<<" ties="<<ties<<"\n";for(auto a:winners){for(int x:a)cout<<x<<" ";cout<<"\n";} }