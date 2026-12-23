#include <bits/stdc++.h>
using namespace std; static int m=6;
typedef array<int,6> V; // B triples c*1024+a*32+b, sorted ; unused = INT_MAX
static const int E=INT_MAX;
struct Can{ int own[18],ro[18]; int nz; int zc[6],za[6],zb[6];
 // code of the component reached from A triple i with orientation h, free choices given by mask
 int walk(int i,int h,unsigned mask,int*code,int&len,int*order,int*ori,int&na,int off,unsigned&seenB){ int lab[6];fill(lab,lab+6,-1);na=0;len=0;int used=0;seenB=0;
  auto add=[&](int t,int o){lab[t]=na;order[na]=t;ori[na]=o;na++;};
  add(i,h); for(int x=0;x<na;x++){int t=order[x],o=ori[x];int sl[3]={3*t+o,3*t+1-o,3*t+2};for(int y=0;y<3;y++){int b=own[sl[y]];if(b<0||(seenB>>b&1))continue;seenB|=1u<<b;int oth[2];
    if(ro[sl[y]]==0){oth[0]=za[b];oth[1]=zb[b];if(mask>>used&1)swap(oth[0],oth[1]);used++;}else{oth[0]=zc[b];oth[1]=ro[sl[y]]==1?zb[b]:za[b];}
    for(int w=0;w<2;w++){int u=oth[w]/3,g=oth[w]%3;if(lab[u]<0){if(g==2){add(u,mask>>used&1);used++;}else add(u,g);}}}}
  auto mp=[&](int q){int u=q/3,g=q%3;return 3*lab[u]+(g==2?2:(g^ori[lab[u]]));};
  for(int b=0;b<nz;b++)if(seenB>>b&1){int c=mp(zc[b]),a=mp(za[b]),d=mp(zb[b]);if(a>d)swap(a,d);code[len++]=c*1024+a*32+d;}sort(code,code+len);return used;}
 V run(const V&z){fill(own,own+18,-1);nz=0;while(nz<6&&z[nz]!=E){int b=nz++;zc[b]=z[b]>>10;za[b]=z[b]>>5&31;zb[b]=z[b]&31;own[zc[b]]=b;ro[zc[b]]=0;own[za[b]]=b;ro[za[b]]=1;own[zb[b]]=b;ro[zb[b]]=2;}
  struct C{int na,len;int code[6];};vector<C> cs;unsigned done=0;
  for(int i=0;i<m;i++)if(!(done>>i&1)){ // component of i
    int code[6],len,ord[6],ori[6],na;unsigned sb;walk(i,0,0,code,len,ord,ori,na,0,sb);unsigned comp=0;for(int x=0;x<na;x++)comp|=1u<<ord[x];done|=comp;C best;best.na=na;best.len=len;bool f=true;if(!len){cs.push_back(best);continue;}
    for(int j=0;j<m;j++)if(comp>>j&1)for(int h=0;h<2;h++){int mx=0;for(unsigned mask=0;;mask++){int u=walk(j,h,mask,code,len,ord,ori,na,0,sb);mx=max(mx,u);if(f||lexicographical_compare(code,code+len,best.code,best.code+len)){f=false;copy(code,code+len,best.code);}if(mask+1>=(1u<<mx))break;}}
    cs.push_back(best);}
  sort(cs.begin(),cs.end(),[](const C&a,const C&b){if(a.len!=b.len)return a.len>b.len;if(a.na!=b.na)return a.na>b.na;return lexicographical_compare(a.code,a.code+a.len,b.code,b.code+b.len);});
  V r;r.fill(E);int o=0,k=0;for(auto&c:cs){for(int x=0;x<c.len;x++)r[k++]=c.code[x]+3*o*(1024+32+1);o+=c.na;}sort(r.begin(),r.end());return r;}};

static V act(const V&z,const int*p,int b){V y;y.fill(E);for(int k=0;k<6;k++)if(z[k]!=E){auto g=[&](int s){int u=s/3,h=s%3;return 3*p[u]+(h==2?2:h^(b>>u&1));};int c=g(z[k]>>10),a=g(z[k]>>5&31),d=g(z[k]&31);if(a>d)swap(a,d);y[k]=c*1024+a*32+d;}sort(y.begin(),y.end());return y;}
int main(){mt19937 R(1);vector<V> S;FILE*f=fopen("sys6.bin","rb");V z;while(fread(&z,sizeof z,1,f)==1)S.push_back(z);long inv=0,badi=0,orb=0,bado=0;
 for(int t=0;t<300000;t++){V y=S[R()%S.size()];int p[6]={0,1,2,3,4,5};shuffle(p,p+6,R);V w=act(y,p,R()%64);Can k;inv++;if(k.run(w)!=y)badi++;
  if(t<400){int q[6]={0,1,2,3,4,5};bool ok=false;V c=k.run(w);do for(int b=0;b<64&&!ok;b++)ok=act(w,q,b)==c;while(!ok&&next_permutation(q,q+6));orb++;bado+=!ok;}}
 // random partial or complete systems, not only the feasible ones
 for(int t=0;t<400;t++){int s[18];iota(s,s+18,0);shuffle(s,s+18,R);V y;y.fill(E);int n=1+R()%6;for(int k=0;k<n;k++){int a=s[3*k+1],d=s[3*k+2];if(a>d)swap(a,d);y[k]=s[3*k]*1024+a*32+d;}sort(y.begin(),y.end());Can k;V c=k.run(y);int q[6]={0,1,2,3,4,5};bool ok=false;do for(int b=0;b<64&&!ok;b++)ok=act(y,q,b)==c;while(!ok&&next_permutation(q,q+6));orb++;bado+=!ok;int p[6]={0,1,2,3,4,5};shuffle(p,p+6,R);inv++;badi+=k.run(act(y,p,R()%64))!=c;}
 printf("invariance %ld bad %ld ; canonical form in the orbit %ld bad %ld\n",inv,badi,orb,bado);}
