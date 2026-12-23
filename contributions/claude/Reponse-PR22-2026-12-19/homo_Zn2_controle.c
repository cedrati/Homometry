/* v2 : ne garde que le représentant canonique (S <= -S normalisé, ordre lexicographique des points triés),
   donc toute fibre de taille >= 2 est non triviale. [Calc] Paires homométriques à 7 points dans une boîte de Z^n (n=2,3), normalisées, vraiment n-dimensionnelles
   (rang affine n). Clé = multiensemble trié des 42 différences (codées). Sortie : fibres de taille >= 2 après
   quotient par ±, translation. Usage: homo_Zn W H L  (L=1 pour n=2). Groupement par clé EXACTE (tri puis comparaison). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define K 7
int W,H,L,NP; int P[64][3];
typedef struct { short d[42]; unsigned char s[K]; char neg; } Rec;
Rec *R; long nR=0, cap=0;
static int cmps(const void*a,const void*b){return *(short*)a-*(short*)b;}
static int cmpr(const void*a,const void*b){return memcmp(((Rec*)a)->d,((Rec*)b)->d,sizeof(short)*42);}
int rankn(unsigned char*s){ /* rang affine via élimination entière sur vecteurs p_i - p_0 */
  long M[K][3]; int r=0; for(int i=1;i<K;i++)for(int j=0;j<3;j++)M[i-1][j]=P[s[i]][j]-P[s[0]][j];
  int rows=K-1; for(int c=0;c<3&&r<rows;c++){int piv=-1;for(int i=r;i<rows;i++)if(M[i][c]){piv=i;break;} if(piv<0)continue;
    for(int j=0;j<3;j++){long t=M[r][j];M[r][j]=M[piv][j];M[piv][j]=t;}
    for(int i=r+1;i<rows;i++){long a=M[i][c],b=M[r][c];for(int j=0;j<3;j++)M[i][j]=M[i][j]*b-M[r][j]*a;} r++;}
  return r; }
static int cmp3(const void*a,const void*b){return memcmp(a,b,3*sizeof(int));}
int canon_ok(unsigned char*s){ int X[K][3],Y[K][3],mx[3]={-99,-99,-99};
  for(int i=0;i<K;i++)for(int j=0;j<3;j++){X[i][j]=P[s[i]][j]; if(X[i][j]>mx[j])mx[j]=X[i][j];}
  for(int i=0;i<K;i++)for(int j=0;j<3;j++)Y[i][j]=mx[j]-X[i][j];
  qsort(X,K,sizeof(X[0]),cmp3); qsort(Y,K,sizeof(Y[0]),cmp3);
  return memcmp(X,Y,sizeof(X))<=0; }
int main(int argc,char**argv){W=atoi(argv[1]);H=atoi(argv[2]);L=atoi(argv[3]); int n=(L>1)?3:2; if(getenv("RANG"))n=atoi(getenv("RANG"));
  for(int c=0;c<L;c++)for(int b=0;b<H;b++)for(int a=0;a<W;a++){P[NP][0]=a;P[NP][1]=b;P[NP][2]=c;NP++;}
  unsigned char s[K]; for(int i=0;i<K;i++)s[i]=i;
  while(1){ int mn[3]={99,99,99}; for(int i=0;i<K;i++)for(int j=0;j<3;j++)if(P[s[i]][j]<mn[j])mn[j]=P[s[i]][j];
    if(!mn[0]&&!mn[1]&&!mn[2]&&canon_ok(s)&&rankn(s)==n){
      if(nR==cap){cap=cap?2*cap:1<<20;R=realloc(R,cap*sizeof(Rec));}
      Rec*r=&R[nR++]; int t=0; for(int i=0;i<K;i++)for(int j=0;j<K;j++)if(i!=j){int*p=P[s[i]],*q=P[s[j]];
        r->d[t++]=(short)((p[0]-q[0]+16)*32+(p[1]-q[1]+16))*32+(p[2]-q[2]+16);}
      qsort(r->d,42,sizeof(short),cmps); memcpy(r->s,s,K); }
    int i=K-1; while(i>=0&&s[i]==NP-K+i)i--; if(i<0)break; s[i]++; for(int j=i+1;j<K;j++)s[j]=s[j-1]+1; }
  qsort(R,nR,sizeof(Rec),cmpr);
  fprintf(stderr,"boite %dx%dx%d : %ld ensembles normalises de rang %d\n",W,H,L,nR,n);
  for(long i=0;i<nR;){long j=i+1;while(j<nR&&!cmpr(&R[i],&R[j]))j++;
    if(j-i>=2){ for(long k=i;k<j;k++){for(int m=0;m<K;m++){int*p=P[R[k].s[m]];printf("%d,%d,%d ",p[0],p[1],p[2]);}printf("| ");} printf("\n"); }
    i=j;}
  return 0; }
