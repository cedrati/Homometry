// Note 26, section 5: two different sets on a clock with 15120 = 7*135*16 positions. Random patterns of 5 to 8 points.
// The proof that patterns of at most 7 points see no difference is in Lean (Huit.lean). This is only a second check.
#include <bits/stdc++.h>
using namespace std;
int main(){const int N=15120;set<int>A;

 A={0, 1, 2, 3, 4, 5, 7, 26, 28, 29, 31, 32, 34, 42, 45, 48, 53, 55, 56, 58, 59, 61, 80, 82, 83, 85, 86, 87, 88, 90, 93, 107, 109, 110, 112, 113, 115, 132, 134};
 set<int>B={0,1,3,4,5,6,7,10};
 vector<char>X(N),Y(N);vector<int>LX;
 for(int t=0;t<N;t++){X[t]=t%7==0?A.count(t%135):B.count(t%16);Y[t]=t%7==0?A.count((135-t%135)%135):B.count(t%16);if(X[t])LX.push_back(t);}
 int cy=0;for(char c:Y)cy+=c;bool cong=0;for(int e:{1,-1})for(int s=0;s<N;s++){bool ok=1;for(int t=0;t<N&&ok;t++)if(X[t]!=Y[((e*t+s)%N+N)%N])ok=0;cong|=ok;}
 printf("sizes %zu %d congruent %d\n",LX.size(),cy,cong);
 mt19937 r(3);
 for(int k=5;k<=8;k++){int bad=0,n=0;for(int it=0;it<20000;it++){
   // patterns biased: half of the points in multiples of 7
   vector<int>P;for(int i=0;i<k;i++)P.push_back(i<k/2?7*(r()%(N/7)):r()%N);
   long s[2]={0,0};for(int v=0;v<2;v++){auto&Z=v?Y:X;for(int g=0;g<N;g++){bool o=1,q=1;for(int p:P){if(o&&!Z[(g+p)%N])o=0;if(q&&!Z[(g-p+N)%N])q=0;if(!o&&!q)break;}s[v]+=o+q;}}
   n++;bad+=s[0]!=s[1];}
  printf("k=%d patterns %d differ %d\n",k,n,bad);fflush(stdout);}}
