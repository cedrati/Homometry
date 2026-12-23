/* Axe 2 — certificat INDÉPENDANT (langage C, aucun code partagé avec exceptions_H_F1.py) des exceptions à (H) pour F1.
   Définitions formelles reprises de zéro :
     F_U = T(y) = 1 - y^2 + y^3   (support (0,0),(2,0),(3,0)), réflexion étiquetée s -> (3,0) - s ;
     G_U = S(y,z) = 1+y+y^2+y^3+z+yz+y^2z (7 termes, coefficients 1).
   Produits universels indexés par les 21 couples (s,t) ; un GROUPE = classe des couples de même exposant dans Z^2
   (y compris les groupes de coefficient total nul, qui sont conservés tels quels).
   (H1) pi_(u,c) injective sur supp F_U et sur supp G_U ; (H2) la partition des 21 couples induite par les exposants
   spécialisés (i u + j c) est IDENTIQUE à la partition universelle, pour F·G et pour F#·G.
   Méthode A (symbolique) : toutes les différences de deux éléments distincts (supports, valeurs de groupes) -> rapports.
   Méthode B (énumération) : pour 1 <= u <= U, |c| <= C, pgcd(u,c) = 1, on compare directement les partitions.
   Admissibilité : 7 points distincts dans A et B, et B non équivalent à A par translation/réflexion. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int TFi[3]={0,2,3}, TFc[3]={1,-1,1};
static int SGi[7]={0,1,2,3,0,1,2}, SGj[7]={0,0,0,0,1,1,1};
static int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
/* exposant universel du couple (s,t) dans le produit (refl = 0 : F·G ; 1 : F#·G) */
static void expo(int s,int t,int refl,int*i,int*j){ int si = refl? 3-TFi[s] : TFi[s]; *i = si + SGi[t]; *j = SGj[t]; }
/* partition : lab[k] = indice du premier couple de même exposant */
static void part_univ(int refl,int lab[21]){ int I[21],J[21];
  for(int k=0;k<21;k++) expo(k/7,k%7,refl,&I[k],&J[k]);
  for(int k=0;k<21;k++){ lab[k]=k; for(int m=0;m<k;m++) if(I[m]==I[k]&&J[m]==J[k]){lab[k]=lab[m];break;} } }
static void part_spec(int refl,int u,int c,int lab[21]){ long E[21]; int I,J;
  for(int k=0;k<21;k++){ expo(k/7,k%7,refl,&I,&J); E[k]=(long)I*u+(long)J*c; }
  for(int k=0;k<21;k++){ lab[k]=k; for(int m=0;m<k;m++) if(E[m]==E[k]){lab[k]=lab[m];break;} } }
static int cmpi(const void*a,const void*b){ return *(int*)a-*(int*)b; }
static int admissible(int u,int c){
  int A[7]={0,u,3*u,6*u,c,c+u,c+5*u}, B[7]={0,3*u,5*u,6*u,c,c+4*u,c+5*u};
  qsort(A,7,sizeof(int),cmpi); qsort(B,7,sizeof(int),cmpi);
  for(int i=0;i<6;i++) if(A[i]==A[i+1]||B[i]==B[i+1]) return 0;
  int same=1, refl=1;
  for(int i=0;i<7;i++){ if(B[i]-B[0]!=A[i]-A[0]) same=0; if(B[i]-B[0]!=A[6]-A[6-i]) refl=0; }
  return !(same||refl); }
/* rapports en fractions réduites (num/den, den>0) */
typedef struct { int n,d; } Q;
static Q mk(int n,int d){ if(d<0){n=-n;d=-d;} int g=gcd(n,d); if(!g) g=1; Q q={n/g,d/g}; return q; }
static Q R[4096]; static int nR=0;
static void addR(Q q){ for(int i=0;i<nR;i++) if(R[i].n==q.n&&R[i].d==q.d) return; R[nR++]=q; }
int main(int argc,char**argv){
  int U=atoi(argv[1]), C=atoi(argv[2]);
  /* Méthode A */
  int vi[64],vj[64],nv;
  /* supports */
  for(int a=0;a<3;a++) for(int b=a+1;b<3;b++){ int di=TFi[a]-TFi[b]; (void)di; /* j-différence nulle : u=0 seulement */ }
  for(int a=0;a<7;a++) for(int b=a+1;b<7;b++){ int di=SGi[a]-SGi[b], dj=SGj[a]-SGj[b]; if(dj) addR(mk(-di,dj)); }
  for(int refl=0;refl<2;refl++){ nv=0; for(int k=0;k<21;k++){ int I,J; expo(k/7,k%7,refl,&I,&J); int seen=0;
      for(int m=0;m<nv;m++) if(vi[m]==I&&vj[m]==J) seen=1; if(!seen){vi[nv]=I;vj[nv]=J;nv++;} }
    printf("méthode A : produit %s : %d groupes (y compris coefficient nul)\n", refl?"F#G":"FG", nv);
    for(int a=0;a<nv;a++) for(int b=a+1;b<nv;b++){ int di=vi[a]-vi[b], dj=vj[a]-vj[b]; if(dj) addR(mk(-di,dj)); } }
  printf("méthode A : %d rapports exceptionnels :", nR);
  for(int i=0;i<nR;i++) printf(" %d/%d%s", R[i].n, R[i].d, admissible(R[i].d,R[i].n)?"(ADM)":""); printf("\n");
  /* Méthode B */
  int lu0[21],lu1[21],ls[21]; part_univ(0,lu0); part_univ(1,lu1);
  long tot=0, adm=0, viol=0, viol_adm=0; Q RB[4096]; int nRB=0;
  for(int u=1;u<=U;u++) for(int c=-C;c<=C;c++){ if(gcd(u,c)!=1) continue; tot++;
    int a=admissible(u,c); adm+=a; int bad=0;
    int s7[7]; for(int t=0;t<7;t++) s7[t]=SGi[t]*u+SGj[t]*c;
    for(int x=0;x<7;x++) for(int y=x+1;y<7;y++) if(s7[x]==s7[y]) bad=1;          /* H1 sur G (H1 sur F : u != 0) */
    part_spec(0,u,c,ls); if(memcmp(ls,lu0,sizeof ls)) bad=1;
    part_spec(1,u,c,ls); if(memcmp(ls,lu1,sizeof ls)) bad=1;
    if(bad){ viol++; if(a) viol_adm++; Q q=mk(c,u); int f=0; for(int i=0;i<nRB;i++) if(RB[i].n==q.n&&RB[i].d==q.d) f=1; if(!f) RB[nRB++]=q; } }
  printf("méthode B : u<=%d |c|<=%d : couples=%ld admissibles=%ld violations=%ld violations admissibles=%ld\n",U,C,tot,adm,viol,viol_adm);
  printf("méthode B : rapports rencontrés :"); for(int i=0;i<nRB;i++) printf(" %d/%d",RB[i].n,RB[i].d); printf("\n");
  return 0; }
