/* Note 30. P, Q: integer polynomials, first and last coefficient 1, not equal to +- their mirror image.
   F = (<P> - <P'>)(<Q> - <Q'>), P' the mirror image, <P> = P(x)P(y)P(z), xyz = 1.  m = |F|/24, weight = |P(1)Q(1)|.
   Lists the weights of the products with m <= 6, when F is empty on its axes and when it is not.
   usage: ./axes maximal_degree smallest_coefficient largest_coefficient */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define M 32
typedef struct { int d, w, p[12], n; short i[1100], j[1100]; int v[1100]; } Poly;
static Poly *L; static int nl;
static void add(const int *p, int d) {
  int s = 1, a = 1;
  for (int i = 0; i <= d; i++) { s &= p[i] == p[d-i]; a &= p[i] == -p[d-i]; }
  if (s || a) return;
  static int T[2*M][2*M]; memset(T, 0, sizeof T);
  for (int i = 0; i <= d; i++) if (p[i]) for (int j = 0; j <= d; j++) if (p[j]) for (int k = 0; k <= d; k++) if (p[k]) {
    int v = p[i]*p[j]*p[k]; T[i-k+M][j-k+M] += v; T[k-i+M][k-j+M] -= v; }
  Poly *q = L + nl++; q->d = d; q->w = q->n = 0;
  for (int i = 0; i <= d; i++) { q->p[i] = p[i]; q->w += p[i]; }
  for (int i = 0; i < 2*M; i++) for (int j = 0; j < 2*M; j++) if (T[i][j]) {
    if (q->n >= 1100) { puts("table too small"); exit(1); }
    q->i[q->n] = i-M; q->j[q->n] = j-M; q->v[q->n++] = T[i][j]; }
}
static void show(const Poly *q) { putchar('('); for (int i = 0; i <= q->d; i++) printf("%s%d", i ? " " : "", q->p[i]); putchar(')'); }
int main(int c, char **v) {
  if (c < 4) return 1;
  int dm = atoi(v[1]), lo = atoi(v[2]), hi = atoi(v[3]), p[12];
  if (dm > 11) return 1;
  L = malloc(sizeof(Poly) * 20000L);
  for (int d = 2; d <= dm; d++) { long t = 1; for (int i = 1; i < d; i++) t *= hi-lo+1;
    for (long m = 0; m < t; m++) { long x = m; p[0] = p[d] = 1;
      for (int i = 1; i < d; i++) { p[i] = lo + x % (hi-lo+1); x /= hi-lo+1; }
      if (nl >= 20000) { puts("too many polynomials"); return 1; }
      add(p, d); } }
  static int F[4*M][4*M]; static long cnt[2][1000]; long tot = 0, least[2] = {-1, -1};
  static int ex[1000][2];
  for (int a = 0; a < nl; a++) for (int b = a; b < nl; b++) {
    Poly *x = L+a, *y = L+b; int R = x->d + y->d; tot++;
    for (int i = -R; i <= R; i++) memset(&F[i+2*M][2*M-R], 0, sizeof(int)*(2*R+1));
    for (int s = 0; s < x->n; s++) for (int t = 0; t < y->n; t++) F[x->i[s]+y->i[t]+2*M][x->j[s]+y->j[t]+2*M] += x->v[s]*y->v[t];
    long N = 0; int ax = 0;
    for (int i = -R; i <= R; i++) for (int j = -R; j <= R; j++) { int f = F[i+2*M][j+2*M];
      if (f) { N += abs(f); if (!i || !j || i == j) ax = 1; } }
    if (N % 24) { puts("not a multiple of 24"); return 1; }
    long m = N/24; int w = abs(x->w*y->w);
    if (m <= 6) { if (!cnt[ax][w]++ && ax) { ex[w][0] = a; ex[w][1] = b; } }
    if (w != 9 && (least[ax] < 0 || m < least[ax])) least[ax] = m; }
  printf("degree <= %d, coefficients %d to %d: %d polynomials, %ld products\n", dm, lo, hi, nl, tot);
  for (int a = 0; a < 2; a++) { printf("  axes %s: products with m <= 6, by weight:", a ? "not empty" : "empty");
    int any = 0; for (int w = 0; w < 1000; w++) if (cnt[a][w]) { printf(" %d (%ld times)", w, cnt[a][w]); any = 1; }
    printf("%s; smallest m when the weight is not 9: %ld\n", any ? "" : " none", least[a]); }
  for (int w = 0; w < 1000; w++) if (cnt[1][w] && w != 9) { printf("  weight %d, axes not empty, m <= 6: P = ", w); show(L+ex[w][0]); printf(", Q = "); show(L+ex[w][1]); puts(""); }
}
