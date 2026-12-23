/* Moteur d'appariements [Calc] — classification des paires homométriques à k points de Z (k <= 8).
   Convention : A et B étiquetés dans l'ordre croissant (a_0<...<a_{k-1}, b_0<...<b_{k-1}). Toutes les différences
   a_j-a_i (i<j) sont alors > 0, et un appariement est une BIJECTION sigma : paires de A -> paires de B, sans signe.
   Le diamètre est unique et maximal des deux côtés : sigma(0,k-1) = (0,k-1) imposé [D].
   Parcours en profondeur ; à chaque nœud, échelonnement EXACT (entiers 64 bits, contrôle de débordement 128 bits).
   Coupes (sûres, toutes sur Q) :
     RANG   : rang = 2k-2  -> noyau = translations seules -> aucune paire ;
     COLL   : e_i - e_j (A ou B) dans l'espace des lignes -> collision identique ;
     FEUILLE: rang = 2k-3  -> noyau = translations + une direction X ; X calculé exactement, testé
              (croissance stricte de A et B au même signe, homométrie directe, non-trivialité) puis coupe.
     TRIV   : (v4) si le noyau est contenu dans T1 (b_i-a_i constant) ou T2 (b_i+a_{k-1-i} constant), toute
              complétion est triviale : coupe sûre (test : les formes définissant T1/T2 sont dans l'espace des lignes).
     (v4) le test de collision n'est refait que si le rang vient d'augmenter (sinon espace des lignes inchangé).
     ORDRE  : si [i,j] ⊊ [k,l] dans A (intervalles d'étiquettes), alors a_j-a_i < a_l-a_k ; l'image ne peut donc pas
              vérifier sigma([k,l]) ⊊ sigma([i,j]) dans B (coupe sûre, v2).
   Fin de profondeur avec rang < 2k-3 : FAMILLE, base du noyau imprimée pour post-traitement.
   Sortie : lignes "PAIRE a.. | b..", "FAMILLE r=.. <vecteurs>", et compteurs par motif et par profondeur. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef long long ll; typedef __int128 i128;
int MODM=1, MODR=0;
int K, N, NC; int PA[64][2]; ll R[32][16]; int piv[32]; int rk = 0;
long long cnt_ordre=0, cnt_triv=0; int last_inc=1; long long cnt_node=0, cnt_rang=0, cnt_coll=0, cnt_feuille=0, cnt_feuille_ok=0, cnt_fam=0, cnt_rejet_feuille=0;
long long by_depth_rang[64], by_depth_coll[64], by_depth_feuille[64];
int usedB[64]; int sigma[64];
static ll gcdll(ll a, ll b){ if(a<0)a=-a; if(b<0)b=-b; while(b){ll t=a%b;a=b;b=t;} return a; }
static void norm(ll *v){ ll g=0; for(int c=0;c<NC;c++) g=gcdll(g,v[c]); if(g>1) for(int c=0;c<NC;c++) v[c]/=g; }
static void die(const char*s){ fprintf(stderr,"ERREUR %s\n",s); exit(2); }
/* réduit v contre les lignes échelonnées ; renvoie 1 si v devient nul */
static int reduce(ll *v){
  for(int r=0;r<rk;r++){ int c=piv[r]; if(!v[c]) continue; ll a=R[r][c], b=v[c];
    for(int j=0;j<NC;j++){ i128 t=(i128)v[j]*a-(i128)R[r][j]*b; if(t>INT64_MAX||t<-INT64_MAX) die("debordement"); v[j]=(ll)t; }
    norm(v); }
  for(int j=0;j<NC;j++) if(v[j]) return 0; return 1; }
static int addrow(ll *v){ /* renvoie 1 si rang augmente */
  if(reduce(v)) return 0; int c=0; while(!v[c]) c++;
  memcpy(R[rk],v,sizeof(ll)*NC); piv[rk]=c; rk++; return 1; }
static int trivial_force(void){
  ll v[16];
  for(int T=0;T<2;T++){ int all=1;
    for(int i=1;i<K && all;i++){ memset(v,0,sizeof v);
      if(T==0){ v[K+i]+=1; v[i]-=1; v[K]-=1; v[0]+=1; }          /* (b_i-a_i)-(b_0-a_0) */
      else    { v[K+i]+=1; v[K-1-i]+=1; v[K]-=1; v[K-1]-=1; }   /* (b_i+a_{k-1-i})-(b_0+a_{k-1}) */
      if(!reduce(v)) all=0; }
    if(all) return 1; }
  return 0; }
static int collision(void){
  ll v[16];
  for(int side=0;side<2;side++) for(int i=0;i<K;i++) for(int j=i+1;j<K;j++){
    memset(v,0,sizeof v); v[side*K+i]=1; v[side*K+j]=-1; if(reduce(v)) return 1; }
  return 0; }
/* noyau exact : élimination complète sur une copie (fractions entières), vecteurs pour chaque colonne libre */
static int kernel(ll ker[][16]){
  ll M[32][16]; int pv[32]; int n=rk; memcpy(M,R,sizeof(ll)*16*32); memcpy(pv,piv,sizeof pv);
  for(int r=0;r<n;r++) for(int s=0;s<n;s++) if(s!=r && M[s][pv[r]]){ ll a=M[r][pv[r]], b=M[s][pv[r]];
      for(int j=0;j<NC;j++){ i128 t=(i128)M[s][j]*a-(i128)M[r][j]*b; if(t>INT64_MAX||t<-INT64_MAX) die("debordement noyau"); M[s][j]=(ll)t; }
      norm(M[s]); }
  int ispiv[16]={0}; for(int r=0;r<n;r++) ispiv[pv[r]]=1;
  int nk=0;
  for(int f=0;f<NC;f++) if(!ispiv[f]){
    i128 L=1; for(int r=0;r<n;r++) if(M[r][f]){ ll a=M[r][pv[r]]; if(a<0)a=-a; ll g=gcdll((ll)L,a); L=L/g*a; if(L>INT64_MAX) die("lcm"); }
    for(int j=0;j<NC;j++) ker[nk][j]=0; ker[nk][f]=(ll)L;
    for(int r=0;r<n;r++) if(M[r][f]){ i128 t=-(i128)M[r][f]*L; if(t%M[r][pv[r]]) die("division"); ker[nk][pv[r]]=(ll)(t/M[r][pv[r]]); }
    norm(ker[nk]); nk++; }
  return nk; }
static int cmpll(const void*a,const void*b){ ll x=*(ll*)a,y=*(ll*)b; return (x>y)-(x<y); }
static void feuille(int depth){
  cnt_feuille++; by_depth_feuille[depth]++;
  ll ker[16][16]; int nk=kernel(ker); if(nk!=3) die("noyau != 3");
  /* projeter hors translations : choisir combinaison X avec a_0 = b_0 = 0 */
  ll X[16]; int found=0;
  for(int t=0;t<3 && !found;t++){ /* vecteur du noyau non constant par blocs */
    ll *v=ker[t]; int nonconst=0; for(int i=1;i<K;i++) if(v[i]-v[0]!=0 || v[K+i]-v[K]!=0) nonconst=1;
    if(nonconst){ for(int i=0;i<K;i++){ X[i]=v[i]-v[0]; X[K+i]=v[K+i]-v[K]; } found=1; } }
  if(!found) die("pas de direction");
  for(int s=0;s<2;s++){ ll sg = s? -1:1; int ok=1;
    for(int i=0;i+1<K;i++){ if(sg*X[i+1] <= sg*X[i]) ok=0; if(sg*X[K+i+1] <= sg*X[K+i]) ok=0; }
    if(!ok) continue;
    ll a[8],b[8]; for(int i=0;i<K;i++){ a[i]=sg*X[i]-sg*X[0]; b[i]=sg*X[K+i]-sg*X[K]; }
    ll g=0; for(int i=0;i<K;i++){ g=gcdll(g,a[i]); g=gcdll(g,b[i]); } for(int i=0;i<K;i++){ a[i]/=g; b[i]/=g; }
    ll dA[64],dB[64]; int m=0; for(int i=0;i<K;i++) for(int j=i+1;j<K;j++){ dA[m]=a[j]-a[i]; dB[m]=b[j]-b[i]; m++; }
    qsort(dA,m,sizeof(ll),cmpll); qsort(dB,m,sizeof(ll),cmpll);
    if(memcmp(dA,dB,sizeof(ll)*m)) { cnt_rejet_feuille++; return; }
    int triv1=1, triv2=1; for(int i=0;i<K;i++){ if(b[i]!=a[i]) triv1=0; if(b[i]!=a[K-1]-a[K-1-i]) triv2=0; }
    if(triv1||triv2){ cnt_rejet_feuille++; return; }
    cnt_feuille_ok++; printf("PAIRE"); for(int i=0;i<K;i++) printf(" %lld",a[i]); printf(" |"); for(int i=0;i<K;i++) printf(" %lld",b[i]); printf("\n");
    return; }
  cnt_rejet_feuille++; }
static void famille(void){
  cnt_fam++; ll ker[16][16]; int nk=kernel(ker);
  printf("FAMILLE r=%d", nk); for(int t=0;t<nk;t++){ printf(" ["); for(int j=0;j<NC;j++) printf("%s%lld", j?",":"", ker[t][j]); printf("]"); }
  printf(" sigma"); for(int p=0;p<N;p++) printf(" %d", sigma[p]); printf("\n"); }
static int contient(int p,int q){ /* intervalle de la paire p contient strictement celui de q */
  return PA[p][0]<=PA[q][0] && PA[q][1]<=PA[p][1] && (PA[p][0]!=PA[q][0]||PA[p][1]!=PA[q][1]); }
static int ordre_ok(int depth,int q){
  for(int e=0;e<depth;e++){ int pq=sigma[e];
    if(contient(depth,e) && contient(pq,q)) return 0;   /* A: e ⊊ depth ; B: sigma(depth) ⊊ sigma(e) */
    if(contient(e,depth) && contient(q,pq)) return 0; }
  return 1; }
static void dfs(int depth){
  cnt_node++;
  if(rk==2*K-2){ cnt_rang++; by_depth_rang[depth]++; return; }
  if(last_inc){ if(collision()){ cnt_coll++; by_depth_coll[depth]++; return; }
                if(trivial_force()){ cnt_triv++; return; } }
  if(rk==2*K-3){ feuille(depth); return; }
  if(depth==N){ famille(); return; }
  int i=PA[depth][0], j=PA[depth][1];
  for(int q=0;q<N;q++) if(!usedB[q]){
    if(depth==1 && (q%MODM)!=MODR) continue;   /* (v4b) découpage du niveau 1 pour parallélisme */
    if(!ordre_ok(depth,q)){ cnt_ordre++; continue; }
    int k=PA[q][0], l=PA[q][1];
    ll v[16]={0}; v[j]+=1; v[i]-=1; v[K+l]-=1; v[K+k]+=1;
    int saverk=rk; ll save[16]; int inc=addrow(v); (void)save;
    usedB[q]=1; sigma[depth]=q; last_inc=inc; dfs(depth+1); usedB[q]=0;
    if(depth==1){ fprintf(stderr,"  [niveau 1] q=%d noeuds=%lld paires=%lld familles=%lld\n",q,cnt_node,cnt_feuille_ok,cnt_fam); fflush(stderr); fflush(stdout); }
    if(inc) rk=saverk; }
}

int main(int argc,char**argv){
  K=atoi(argv[1]); if(argc>3){ MODM=atoi(argv[2]); MODR=atoi(argv[3]); } NC=2*K; N=0;
  /* ordre des paires de A : diamètre d'abord, puis par écart décroissant (rang qui monte vite) */
  for(int gap=K-1;gap>=1;gap--) for(int i=0;i+gap<K;i++){ PA[N][0]=i; PA[N][1]=i+gap; N++; }
  /* sigma(diamètre) = diamètre : la paire 0 (0,K-1) est imposée */
  ll v[16]={0}; v[K-1]=1; v[0]=-1; v[2*K-1]=-1; v[K]=1; addrow(v); usedB[0]=1; sigma[0]=0;
  dfs(1);
  fprintf(stderr,"k=%d paires=%d noeuds=%lld coupes_rang=%lld coupes_collision=%lld feuilles=%lld (paires=%lld, rejetées=%lld) familles=%lld coupes_ordre=%lld coupes_triviales=%lld\n",
    K,N,cnt_node,cnt_rang,cnt_coll,cnt_feuille,cnt_feuille_ok,cnt_rejet_feuille,cnt_fam,cnt_ordre,cnt_triv);
  fprintf(stderr,"profondeur: rang/collision/feuille\n");
  for(int d=0;d<=N;d++) if(by_depth_rang[d]||by_depth_coll[d]||by_depth_feuille[d]) fprintf(stderr,"  %2d: %lld / %lld / %lld\n",d,by_depth_rang[d],by_depth_coll[d],by_depth_feuille[d]);
  return 0; }
