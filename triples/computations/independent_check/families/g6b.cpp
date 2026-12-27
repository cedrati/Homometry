// g6: exact list of F1/F2 configurations. Step 1: side matchings up to isomorphism
// (bipartite cubic multigraph A-types/B-types + choice of the "sum" edge at every vertex).
// Step 2: per matching, exact cone {x_e>=0, sum=p+q at each vertex} (extreme rays), then
// branching on the parity rule. All arithmetic is integer; overflow aborts.
#include <bits/stdc++.h>
#include <immintrin.h>
using namespace std; typedef long long ll; typedef unsigned u32;
int m,T,E,NF; u32 ALL;
const int MAXR=1024;
struct Cone{ int R,d; alignas(32) int x[18][MAXR]; u32 s[MAXR]; };
#define DIE(s) do{fprintf(stderr,"ABORT %s\n",s);exit(1);}while(0)
static inline ll g_(ll a,ll b){ while(b){ll t=a%b;a=b;b=t;} return a<0?-a:a; }
// cut C by f=0 ; returns false if no strictly positive point is left
bool cut(const Cone&C,const int*f,Cone&O){
  static int P[MAXR],N[MAXR]; int np=0,nn=0,R=C.R,k=0; 
  for(int r=0;r<R;r++){ if(f[r]>0)P[np++]=r; else if(f[r]<0)N[nn++]=r; else { for(int e=0;e<E;e++)O.x[e][k]=C.x[e][r]; O.s[k++]=C.s[r]; } }
  if(!np&&!nn){ O.R=k; O.d=C.d; return true; }
  if(!np||!nn){ O.R=k; O.d=2; u32 S=0; for(int i=0;i<k;i++)S|=O.s[i]; return S==ALL; } // face: d=2 is a safe lower bound
  for(int i=0;i<np;i++)for(int j=0;j<nn;j++){ int u=P[i],v=N[j]; u32 U=C.s[u]|C.s[v]; if(E-__builtin_popcount(U)<C.d-2)continue;
    bool ok=true; __m256i nu=_mm256_set1_epi32(~U),z=_mm256_setzero_si256(); int c=0;
    for(int w=0;w<R;w+=8){ __m256i q=_mm256_cmpeq_epi32(_mm256_and_si256(_mm256_loadu_si256((__m256i*)(C.s+w)),nu),z); int mk=_mm256_movemask_ps(_mm256_castsi256_ps(q)); if(R-w<8)mk&=(1<<(R-w))-1; c+=__builtin_popcount(mk); if(c>2){ok=false;break;} }
    if(!ok)continue; if(k>=MAXR-8)DIE("MAXR");
    ll a=f[u],b=-(ll)f[v]; ll t=g_(a,b);a/=t;b/=t; ll y[18],g=0; for(int e=0;e<E;e++){ y[e]=a*C.x[e][v]+b*C.x[e][u]; if(y[e]&&g!=1) g=g_(g,y[e]); }
    for(int e=0;e<E;e++){ ll q=y[e]/g; if(q>(1<<28))DIE("overflow"); O.x[e][k]=(int)q; } O.s[k++]=U; }
  O.R=k; O.d=max(2,C.d-1); u32 S=0; for(int i=0;i<k;i++)S|=O.s[i]; return S==ALL; }
int ps[12],qs[12],hs[12]; // edges at each vertex
bool common(const Cone&C){ for(int i=0;i<m;i++)for(int j=m;j<T;j++){ int a=ps[i],b=qs[i],c=ps[j],d=qs[j]; bool x=true,y=true;
    for(int r=0;r<C.R&&(x||y);r++){ int A=C.x[a][r],B=C.x[b][r],c1=C.x[c][r],d1=C.x[d][r]; if(A!=c1||B!=d1)x=false; if(A!=d1||B!=c1)y=false; } if(x||y)return true; } return false; }
struct NG{int i,j,s;}; NG ng[4000]; int nng=0;
ll nodes=0,leaves=0,dead=0,ngk=0,comk=0,dcount[40]; FILE*fo; Cone*st; int EST=0;
void leaf(const Cone&C){ leaves++; fprintf(fo,"%d",C.R); for(int r=0;r<C.R;r++){ for(int t=0;t<T;t++)fprintf(fo," %d %d",C.x[ps[t]][r],C.x[qs[t]][r]); fprintf(fo," |"); } fprintf(fo,"\n"); fflush(fo); }
struct alignas(32) Rows{ int f[36][MAXR]; }; Rows*rw;
// sign summary of f_i - s f_j over rays: 1 pos,2 neg
static inline int feas(const Cone&C,const int*a,const int*b,int s){ int R=C.R; int hp=0,hn=0; u32 zs=0;
  for(int w=0;w<R;w+=8){ __m256i x=_mm256_load_si256((__m256i*)(a+w)),y= b?_mm256_load_si256((__m256i*)(b+w)):_mm256_setzero_si256(); if(s<0)y=_mm256_sub_epi32(_mm256_setzero_si256(),y);
    int mk=R-w<8?(1<<(R-w))-1:255; int p=_mm256_movemask_ps(_mm256_castsi256_ps(_mm256_cmpgt_epi32(x,y)))&mk, n=_mm256_movemask_ps(_mm256_castsi256_ps(_mm256_cmpgt_epi32(y,x)))&mk;
    hp|=p; hn|=n; if(hp&&hn) return 1; int zz=mk&~(p|n); while(zz){int q=__builtin_ctz(zz);zz&=zz-1;zs|=C.s[w+q];} }
  return zs==ALL; }
void dfs(int dep){ Cone&C=st[dep]; nodes++; dcount[dep]++; int R=C.R; auto&F=rw[dep].f; int R8=(R+7)&~7;
  if(common(C)){comk++;return;}
  int flip[36]; bool zero[36]; unsigned h[36];
  for(int t=0;t<T;t++){ const int*p=C.x[ps[t]],*q=C.x[qs[t]]; int*a=F[3*t],*b=F[3*t+1],*c=F[3*t+2]; for(int r=0;r<R8;r++){ a[r]=2*p[r]+q[r]; b[r]=p[r]+2*q[r]; c[r]=p[r]-q[r]; } }
  for(int k=0;k<nng;k++){ const int*a=F[ng[k].i]; bool id=true; if(ng[k].j<0){ for(int r=0;r<R;r++)if(a[r]){id=false;break;} } else { const int*b=F[ng[k].j]; int s=ng[k].s; for(int r=0;r<R;r++)if(a[r]!=s*b[r]){id=false;break;} } if(id){ngk++;return;} }
  for(int i=0;i<NF;i++){ flip[i]=1; zero[i]=false; if(i%3==2){ int r=0; while(r<R&&!F[i][r])r++; if(r==R)zero[i]=true; else if(F[i][r]<0){ flip[i]=-1; for(int k=0;k<R8;k++)F[i][k]=-F[i][k]; } } unsigned z=0; for(int r=0;r<R;r++)z=z*1000003u+F[i][r]; h[i]=z; }
  int cls[36],rep[36],sz[36]; bool allD[36]; int nc=0;
  for(int i=0;i<NF;i++){ if(zero[i]){cls[i]=-1;continue;} int c=0; for(;c<nc;c++) if(h[rep[c]]==h[i]&&!memcmp(F[rep[c]],F[i],4*R))break; if(c==nc){rep[nc]=i;sz[nc]=0;allD[nc]=true;nc++;} cls[i]=c; sz[c]++; if(i%3!=2)allD[c]=false; }
  int od[36],no=0; for(int c=0;c<nc;c++)if(sz[c]&1)od[no++]=c;
  if(!no){ leaf(C); return; }
  if(R==1){dead++;return;}
  static thread_local unsigned char bad[36][36]; static unsigned char zb[36]; for(int a=0;a<nc;a++){memset(bad[a],0,nc);zb[a]=0;}
  for(int k=0;k<nng;k++){ int a=cls[ng[k].i]; if(ng[k].j<0){ if(a>=0)zb[a]=1; continue; } int b=cls[ng[k].j]; if(a<0||b<0)continue; int s=ng[k].s*flip[ng[k].i]*flip[ng[k].j]; int bt=s>0?1:2; bad[a][b]|=bt; bad[b][a]|=bt; }
  bool mx[36]; for(int i=0;i<no;i++){ int c=od[i]; mx[i]=false; if(allD[c]) for(int r=0;r<R;r++)if(F[rep[c]][r]<0){mx[i]=true;break;} }
  unsigned char ed[36][36]; int dg[36]; unsigned char zf[36];
  for(int i=0;i<no;i++){ dg[i]=0; zf[i]=0; }
  for(int i=0;i<no;i++){ int a=od[i]; if(allD[a]&&!zb[a]&&feas(C,F[rep[a]],0,1)){zf[i]=1;dg[i]++;}
    ed[i][i]=0; for(int j=i+1;j<no;j++){ int b=od[j]; int v=0; if(!(bad[a][b]&1)&&feas(C,F[rep[a]],F[rep[b]],1))v|=1; if((mx[i]||mx[j])&&!(bad[a][b]&2)&&feas(C,F[rep[a]],F[rep[b]],-1))v|=2; ed[i][j]=ed[j][i]=v; int c=(v&1)+(v>>1); dg[i]+=c; dg[j]+=c; }
    if(!dg[i]){dead++;return;} }
  int b=0; ll bv=-1; for(int i=0;i<no;i++) if(dg[i]<=dg[b]){ ll v=0; for(int r=0;r<R;r++)v+=F[rep[od[i]]][r]; if(dg[i]<dg[b]||v<bv||bv<0){b=i;bv=v;} }
  int x=rep[od[b]]; int save=nng; alignas(32) int f[MAXR];
  int oj[80],os[80],nop=0; if(zf[b]){oj[nop]=-1;os[nop++]=1;} for(int j=0;j<no;j++){ if(ed[b][j]&1){oj[nop]=j;os[nop++]=1;} if(ed[b][j]&2){oj[nop]=j;os[nop++]=-1;} }
  reverse(oj,oj+nop);reverse(os,os+nop); for(int o=0;o<nop;o++){ const int*a=F[x]; int y=oj[o]<0?-1:rep[od[oj[o]]]; for(int r=0;r<R;r++)f[r]=a[r]-(y<0?0:os[o]*F[y][r]);
    if(cut(C,f,st[dep+1])) dfs(dep+1); else DIE("feas/cut mismatch");
    if(nng>=3990)DIE("ng"); ng[nng++]={x,y,y<0?1:os[o]*flip[x]*flip[y]}; }
  nng=save; }
// ---- step 1 ----
typedef vector<int> Mat; // m*m
Mat canon(const Mat&M){ Mat best; for(int tr=0;tr<2;tr++){ vector<int> pc(m); iota(pc.begin(),pc.end(),0); do{ vector<vector<int>> rows(m,vector<int>(m)); for(int i=0;i<m;i++)for(int j=0;j<m;j++)rows[i][j]=tr?M[pc[j]*m+i]:M[i*m+pc[j]]; sort(rows.rbegin(),rows.rend()); Mat K; for(auto&r:rows)K.insert(K.end(),r.begin(),r.end()); if(K>best)best=K; }while(next_permutation(pc.begin(),pc.end())); } return best; }
set<Mat> graphs; set<Mat> seen;
void gen(int i,Mat&M,vector<int>&cs,const vector<vector<int>>&rows,int from){ if(i==m){ graphs.insert(canon(M)); return; }
  for(int k=from;k<(int)rows.size();k++){ bool ok=true; for(int j=0;j<m;j++)if(cs[j]+rows[k][j]>3)ok=false; if(!ok)continue; 
    // light symmetry: a new column may only be opened after all the columns to its left are opened, with nonincreasing entries
    bool sy=true; for(int j=1;j<m;j++) if(cs[j]==0&&cs[j-1]==0&&rows[k][j]>rows[k][j-1])sy=false; if(!sy)continue;
    for(int j=0;j<m;j++){cs[j]+=rows[k][j];M[i*m+j]=rows[k][j];} gen(i+1,M,cs,rows,0); for(int j=0;j<m;j++)cs[j]-=rows[k][j]; } }
int main(int c,char**v){ m=atoi(v[1]); T=2*m;E=3*m;NF=6*m;ALL=(1u<<E)-1; int g0=0,g1=1<<30; if(c>3)g0=atoi(v[3]); if(c>4)g1=atoi(v[4]); ll samp=c>5?atoll(v[5]):1; // samp: 1 matching out of samp
  ll seed=c>6?atoll(v[6]):0; fo=fopen(v[2],"a"); st=(Cone*)aligned_alloc(32,sizeof(Cone)*40); rw=(Rows*)aligned_alloc(32,sizeof(Rows)*40);
  vector<vector<int>> rows; { vector<int> r(m); function<void(int,int)> go=[&](int j,int l){ if(j==m){ if(!l)rows.push_back(r); return;} for(int a=min(l,2);a>=0;a--){r[j]=a;go(j+1,l-a);} }; go(0,3);} 
  { char fn[99]; sprintf(fn,"graphs%d.txt",m); FILE*f=fopen(fn,"r"); if(f){ int a; Mat M; while(fscanf(f,"%d",&a)==1){M.push_back(a); if((int)M.size()==m*m){graphs.insert(M);M.clear();}} fclose(f);} else { Mat M(m*m); vector<int> cs(m,0); 
      // rows sorted only up to isomorphism: canon() handles the rest
      gen(0,M,cs,rows,0); f=fopen(fn,"w"); for(auto&K:graphs){for(int a:K)fprintf(f,"%d ",a);fprintf(f,"\n");} fclose(f);} }
  fprintf(stderr,"graphs %zu\n",graphs.size()); int gi=-1; ll totrep=0,totpos=0; int NS=1; for(int i=0;i<T;i++)NS*=3; vector<int> pw(T); pw[0]=1; for(int i=1;i<T;i++)pw[i]=pw[i-1]*3; double burn=0;
  mt19937_64 rg(seed+7);
  for(auto&M:graphs){ gi++; if(gi<g0||gi>=g1)continue; clock_t t0=clock(); ll n0=nodes,l0=leaves; // edges
    vector<int> ea,eb; vector<vector<int>> id(m,vector<int>(m,-1)); for(int i=0;i<m;i++)for(int j=0;j<m;j++)for(int k=0;k<M[i*m+j];k++){ if(!k)id[i][j]=ea.size(); ea.push_back(i);eb.push_back(m+j);} 
    vector<vector<int>> inc(T); for(int e=0;e<E;e++){inc[ea[e]].push_back(e);inc[eb[e]].push_back(e);} auto pos=[&](int w,int e){for(int k=0;k<3;k++)if(inc[w][k]==e)return k;DIE("pos");return -1;};
    // automorphisms -> action on (vertex,choice)
    vector<array<int,36>> G; vector<int> dbl; for(int e=0;e+1<E;e++)if(ea[e]==ea[e+1]&&eb[e]==eb[e+1])dbl.push_back(e);
    for(int tr=0;tr<2;tr++){ vector<int> pr(m); iota(pr.begin(),pr.end(),0); do{ // row i -> image vertex index pr[i] (on side tr)
        vector<int> pc(m,-1); vector<char> us(m,0); function<void(int)> rec=[&](int j){ if(j==m){ for(int sw=0;sw<(1<<dbl.size());sw++){ array<int,36> a; vector<int> im(E); for(int e=0;e<E;e++){ int i=ea[e],jj=eb[e]-m; int k=e-id[i][jj]; int bi=tr?id[pc[jj]][pr[i]]:id[pr[i]][pc[jj]]; im[e]=bi+k; }
                for(size_t q=0;q<dbl.size();q++)if(sw>>q&1)swap(im[dbl[q]],im[dbl[q]+1]);
                for(int w=0;w<T;w++){ int iw= w<m? (tr?m+pr[w]:pr[w]) : (tr?pc[w-m]:m+pc[w-m]); for(int k=0;k<3;k++)a[3*w+k]=pw[T-1-iw]*pos(iw,im[inc[w][k]]); } G.push_back(a);} return; }
            for(int y=0;y<m;y++)if(!us[y]){ bool ok=true; for(int i=0;i<m&&ok;i++) if(M[i*m+j]!=(tr?M[y*m+pr[i]]:M[pr[i]*m+y]))ok=false; if(!ok)continue; us[y]=1;pc[j]=y;rec(j+1);us[y]=0; } };
        rec(0); }while(next_permutation(pr.begin(),pr.end())); }
    vector<char> vis(NS,0); vector<Cone> S(T+1); S[0].R=E;S[0].d=E; for(int r=0;r<E;r++){for(int e=0;e<E;e++)S[0].x[e][r]=e==r;S[0].s[r]=1u<<r;} vector<int> last(T,-1); int okd=0; ll reps=0,posi=0,orbs=0; 
    int bad=T+1; // prefix length known infeasible
    for(int code=0;code<NS;code++){ if(vis[code])continue; int dg[12]; int q=code; for(int w=T-1;w>=0;w--){dg[w]=q%3;q/=3;} ll os=0; for(auto&a:G){ int im=0; for(int w=0;w<T;w++)im+=a[3*w+dg[w]]; if(!vis[im]){vis[im]=1;os++;} } if(!vis[code])DIE("group"); orbs+=os; reps++;
      int k=0; while(k<T&&last[k]==dg[k])k++; if(bad<=k)continue; bad=T+1; k=min(k,okd); for(int w=0;w<T;w++)last[w]=dg[w];
      alignas(32) int f[MAXR]; for(int w=0;w<T;w++){ hs[w]=inc[w][dg[w]]; ps[w]=inc[w][(dg[w]+1)%3]; qs[w]=inc[w][(dg[w]+2)%3]; }
      for(okd=k;okd<T;okd++){ Cone&A=S[okd]; for(int r=0;r<A.R;r++)f[r]=A.x[hs[okd]][r]-A.x[ps[okd]][r]-A.x[qs[okd]][r]; if(!cut(A,f,S[okd+1])){bad=okd+1;break;} }
      if(bad<=T)continue; if(common(S[T]))continue; posi++; if(samp>1&&rg()%samp)continue; 
      const Cone&A=S[T]; st[0].R=A.R;st[0].d=A.d; for(int e=0;e<E;e++)memcpy(st[0].x[e],A.x[e],4*A.R); memcpy(st[0].s,A.s,4*A.R); nng=0; dfs(0); }
    if(orbs!=NS)DIE("orbits"); totrep+=reps; totpos+=posi; double dt=(clock()-t0)/(double)CLOCKS_PER_SEC; burn+=dt;
    fprintf(stderr,"graph %d done aut %zu reps %lld positive %lld nodes %lld leaves %lld t %.1f cum %.1f\n",gi,G.size(),reps,posi,nodes-n0,leaves-l0,dt,burn); }
  fprintf(stderr,"DONE m=%d graphs[%d,%d) reps %lld positive %lld nodes %lld leaves %lld dead %lld ng %lld common %lld time %.1f samp %lld depth:",m,g0,g1,totrep,totpos,nodes,leaves,dead,ngk,comk,burn,samp); for(int i=0;i<20;i++)fprintf(stderr," %lld",dcount[i]); fprintf(stderr,"\n"); }
