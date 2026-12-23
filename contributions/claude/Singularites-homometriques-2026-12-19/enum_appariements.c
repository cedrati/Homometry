/* Contrôle indépendant par ÉNUMÉRATION EXHAUSTIVE de tous les appariements σ d'une paire (A,B) (k ≤ 10).
   Pour chaque σ : M_σ (C(k,2) x 2k), forme échelonnée réduite modulo p (deux premiers p1, p2), rang, et empreinte
   64 bits de la forme réduite (identifie l'espace des lignes, donc K_σ = ker M_σ, modulo p).
   Sorties : histogramme des rangs (mod p1 et p2), nombre de sous-espaces K_σ distincts (empreintes mod p1) par rang,
   et effectif de chacun. Usage : ./enum_appariements k a_0 .. a_{k-1} b_0 .. b_{k-1}
   Limite : calcul modulo p (le rang sur Q est ≥ rang mod p ; concordance des deux premiers et du calcul exact
   rationnel de branches.py exigée par test_automatiques.py). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXK 10
#define MAXE 45
static int k, A[MAXK], B[MAXK], ne, nl;
static int lenv[64], cls_m[64], clsA[64][MAXE][2], clsB[64][MAXE][2];
static int perm[64][MAXE];
static const int64_t P1 = 1000000007LL, P2 = 998244353LL;
static int64_t pw(int64_t a, int64_t e, int64_t p){ int64_t r = 1; a %= p; if (a < 0) a += p; while (e){ if (e & 1) r = r*a%p; a = a*a%p; e >>= 1;} return r; }
typedef struct { uint64_t h; int rang; long long n; } Ent;
static Ent *tab; static long long ntab = 0, cap = 1 << 20;
static long long hist1[2*MAXK+1], hist2[2*MAXK+1], total = 0;
static int rref_mod(int64_t M[MAXE][2*MAXK], int rows, int cols, int64_t p, uint64_t *h){
  int r = 0;
  for (int c = 0; c < cols && r < rows; c++){
    int piv = -1; for (int i = r; i < rows; i++) if (M[i][c] % p){ piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < cols; j++){ int64_t t = M[r][j]; M[r][j] = M[piv][j]; M[piv][j] = t; }
    int64_t inv = pw(M[r][c], p - 2, p);
    for (int j = 0; j < cols; j++){ M[r][j] = ((M[r][j] % p + p) % p) * inv % p; }
    for (int i = 0; i < rows; i++) if (i != r){ int64_t f = (M[i][c] % p + p) % p; if (f) for (int j = 0; j < cols; j++) M[i][j] = ((M[i][j] - f*M[r][j]) % p + p) % p; }
    r++;
  }
  if (h){ uint64_t x = 1469598103934665603ULL; for (int i = 0; i < r; i++) for (int j = 0; j < cols; j++){ x ^= (uint64_t)((M[i][j] % p + p) % p) + 0x9e3779b97f4a7c15ULL; x *= 1099511628211ULL; x ^= x >> 29; } *h = x ^ (uint64_t)r; }
  return r;
}
static void enregistre(uint64_t h, int rang){
  long long i = (long long)(h % (uint64_t)cap);
  while (tab[i].n){ if (tab[i].h == h && tab[i].rang == rang){ tab[i].n++; return; } i = (i + 1) % cap; }
  tab[i].h = h; tab[i].rang = rang; tab[i].n = 1; ntab++;
  if (ntab * 2 > cap){ fprintf(stderr, "table pleine\n"); exit(2); }
}
static void traite(void){
  int64_t M1[MAXE][2*MAXK], M2[MAXE][2*MAXK]; int row = 0;
  memset(M1, 0, sizeof M1);
  for (int c = 0; c < nl; c++) for (int x = 0; x < cls_m[c]; x++){
    int i = clsA[c][x][0], j = clsA[c][x][1], kk = clsB[c][perm[c][x]][0], l = clsB[c][perm[c][x]][1];
    M1[row][j] += 1; M1[row][i] -= 1; M1[row][k+l] -= 1; M1[row][k+kk] += 1; row++;
  }
  memcpy(M2, M1, sizeof M1);
  uint64_t h; int r1 = rref_mod(M1, ne, 2*k, P1, &h); int r2 = rref_mod(M2, ne, 2*k, P2, NULL);
  hist1[r1]++; hist2[r2]++; total++; enregistre(h, r1);
}
static void rec(int c){            /* produit des permutations des classes (algorithme de Heap itératif par classe) */
  if (c == nl){ traite(); return; }
  int m = cls_m[c]; int *a = perm[c]; int cnt[MAXE]; for (int i = 0; i < m; i++){ a[i] = i; cnt[i] = 0; }
  rec(c + 1);
  int i = 1;
  while (i < m){
    if (cnt[i] < i){ int j = (i % 2 == 0) ? 0 : cnt[i]; int t = a[j]; a[j] = a[i]; a[i] = t; rec(c + 1); cnt[i]++; i = 1; }
    else { cnt[i] = 0; i++; }
  }
}
int main(int argc, char **argv){
  if (argc < 2) return 1; k = atoi(argv[1]); if (argc != 2 + 2*k) return 1;
  for (int i = 0; i < k; i++){ A[i] = atoi(argv[2+i]); B[i] = atoi(argv[2+k+i]); }
  tab = calloc(cap, sizeof(Ent)); ne = k*(k-1)/2; nl = 0;
  for (int i = 0; i < k; i++) for (int j = i+1; j < k; j++){
    int d = A[j]-A[i], c; for (c = 0; c < nl; c++) if (lenv[c] == d) break;
    if (c == nl){ lenv[nl] = d; cls_m[nl] = 0; nl++; }
    clsA[c][cls_m[c]][0] = i; clsA[c][cls_m[c]][1] = j; cls_m[c]++;
  }
  int cntB[64] = {0};
  for (int i = 0; i < k; i++) for (int j = i+1; j < k; j++){
    int d = B[j]-B[i], c; for (c = 0; c < nl; c++) if (lenv[c] == d) break;
    if (c == nl){ fprintf(stderr, "non homométriques\n"); return 3; }
    clsB[c][cntB[c]][0] = i; clsB[c][cntB[c]][1] = j; cntB[c]++;
  }
  for (int c = 0; c < nl; c++) if (cntB[c] != cls_m[c]){ fprintf(stderr, "multiplicités différentes\n"); return 3; }
  rec(0);
  printf("{\"k\": %d, \"appariements\": %lld, \"hist_rang_p1\": {", k, total);
  int first = 1; for (int r = 0; r <= 2*k; r++) if (hist1[r]){ printf("%s\"%d\": %lld", first ? "" : ", ", r, hist1[r]); first = 0; }
  printf("}, \"hist_rang_p2\": {"); first = 1; for (int r = 0; r <= 2*k; r++) if (hist2[r]){ printf("%s\"%d\": %lld", first ? "" : ", ", r, hist2[r]); first = 0; }
  printf("}, \"K_distincts_p1\": %lld, \"effectifs_par_rang\": {", ntab);
  first = 1;
  for (int r = 0; r <= 2*k; r++){ int any = 0; for (long long i = 0; i < cap; i++) if (tab[i].n && tab[i].rang == r){ any = 1; break; }
    if (!any) continue; printf("%s\"%d\": [", first ? "" : ", ", r); first = 0; int f2 = 1;
    /* effectifs triés croissants */
    long long *v = malloc(sizeof(long long) * ntab); long long nv = 0; for (long long i = 0; i < cap; i++) if (tab[i].n && tab[i].rang == r) v[nv++] = tab[i].n;
    for (long long a = 0; a < nv; a++) for (long long b = a+1; b < nv; b++) if (v[b] < v[a]){ long long t = v[a]; v[a] = v[b]; v[b] = t; }
    for (long long a = 0; a < nv; a++){ printf("%s%lld", f2 ? "" : ", ", v[a]); f2 = 0; } printf("]"); free(v); }
  printf("}}\n"); return 0;
}
