// Note 22, section 6. Pairs A = PQ, B = P*Q of 0-1 sets, for all P of degree dl to dh with first and last coefficients 1
// and the others between -c and c, and all Q such that the diameter is at most DM (at most 63).
// Prints the number of pairs by level m <= LIM, from 10 points up (pairs are counted several times: mirror images, moved factors),
// and writes the pairs with m <= 11 to a file.
// usage: ./by_factors dl dh DM LIM maximal_nodes_per_P file [c]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u;
static int N,p[20],pr[20],q[80],DM,LIM;static long long nodes,leaves,capn;static long cnt[80][64];static FILE*out;static int stop;
static int level(u A,u B,int D){int m=0;for(int s=D;s>=2;s--){u a=A&(A>>s),b=B&(B>>s);for(int x=1;2*x<=s;x++){int d;if(2*x==s)d=__builtin_popcountll(a&(A>>x))-__builtin_popcountll(b&(B>>x));else d=__builtin_popcountll(a&(A>>x))+__builtin_popcountll(a&(A>>(s-x)))-__builtin_popcountll(b&(B>>x))-__builtin_popcountll(b&(B>>(s-x)));if(d>0){m+=d;if(m>LIM)return 99;}}}return m;}
static void leaf(int M,u A,u B){int D=N+M;for(int k=M+1;k<=D;k++){int a=0,b=0;for(int i=k-M;i<=N;i++){a+=p[i]*q[k-i];b+=pr[i]*q[k-i];}if((a|b)&~1)return;A|=(u)a<<k;B|=(u)b<<k;}
 int s=1;for(int i=0;i<=M;i++)if(q[i]!=q[M-i]){s=0;break;}if(s)return;leaves++;int m=level(A,B,D);if(m<=LIM){int n=__builtin_popcountll(A);if(n>=10)cnt[n][m]++;if(n>=10&&m<=11)fprintf(out,"%d %d %d %llu %llu\n",m,n,D,A,B);}}
static void dfs(int k,u A,u B){if(stop)return;if(++nodes>capn){stop=1;return;}int S=0,T=0;for(int i=1;i<=N&&i<=k;i++){S+=p[i]*q[k-i];T+=pr[i]*q[k-i];}
 for(int a=0;a<2;a++){int v=a-S,b=v+T;if(b&~1)continue;q[k]=v;u A2=A|(u)a<<k,B2=B|(u)b<<k;if(v==1&&k>=2)leaf(k,A2,B2);if(k+N<DM)dfs(k+1,A2,B2);}q[k]=0;}
int main(int c,char**v){int dl=atoi(v[1]),dh=atoi(v[2]);DM=atoi(v[3]);LIM=atoi(v[4]);capn=atoll(v[5]);out=fopen(v[6],"w");int cm=c>7?atoi(v[7]):1;long np=0,trunc=0;long long tn=0,tl=0;
 for(N=dl;N<=dh;N++){long t=1;for(int i=1;i<N;i++)t*=2*cm+1;for(long z=0;z<t;z++){long x=z;p[0]=p[N]=1;for(int i=1;i<N;i++){p[i]=x%(2*cm+1)-cm;x/=2*cm+1;}for(int i=0;i<=N;i++)pr[i]=p[N-i];int w=memcmp(p,pr,sizeof(int)*(N+1));if(w<=0)continue;np++;nodes=leaves=0;stop=0;memset(q,0,sizeof q);q[0]=1;dfs(1,1,1);tn+=nodes;tl+=leaves;if(stop){trunc++;}}
 fprintf(stderr,"deg %d: %ld P, %ld truncated, nodes %lld, pairs %lld\n",N,np,trunc,tn,tl);}
 for(int n=10;n<80;n++){int any=0;for(int m=0;m<=LIM;m++)any|=cnt[n][m]>0;if(any){printf("n=%d%s:",n,n%3?"":" (x3)");for(int m=0;m<=LIM;m++)if(cnt[n][m])printf(" %d(%ld)",m,cnt[n][m]);puts("");}}}
