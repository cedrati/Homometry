/* Structured families for Conjecture 3: P, Q built from trinomials, symmetric cofactors (cyclotomic etc.),
   products of asymmetric factors, quotients by cyclotomic polynomials, dilations.
   usage: ./struct family seconds      Reports all pairs with empty axes and |F|_1 <= 168. */
#include "core.h"
#include <time.h>
typedef struct { Poly *a; long n, cap; } List;
static void mul(const Poly *a, const Poly *b, Poly *c) { c->d = a->d + b->d; memset(c->c, 0, sizeof c->c);
  for (int i = 0; i <= a->d; i++) if (a->c[i]) for (int j = 0; j <= b->d; j++) c->c[i+j] += a->c[i]*b->c[j]; }
static int divexact(const Poly *a, const Poly *b, Poly *q) { /* b monic-ish: lead +-1 */
  if (a->d < b->d) return 0; int r[MAXD+1]; memcpy(r, a->c, sizeof r); q->d = a->d - b->d; memset(q->c, 0, sizeof q->c); int lb = b->c[b->d];
  for (int i = q->d; i >= 0; i--) { int t = r[i + b->d] * lb; q->c[i] = t; if (abs(t) > 1000) return 0; for (int j = 0; j <= b->d; j++) r[i+j] -= t*b->c[j]; }
  for (int i = 0; i < b->d; i++) if (r[i]) return 0; return 1; }
static Poly cyc[40];
static void mkcyc(void) { for (int k = 1; k < 40; k++) { Poly a; a.d = k; memset(a.c, 0, sizeof a.c); a.c[0] = -1; a.c[k] = 1;
  for (int d = 1; d < k; d++) if (k % d == 0) { Poly q; divexact(&a, &cyc[d], &q); a = q; } cyc[k] = a; } }
static int add(List *L, Poly p, int dmax, int cmax) {
  if (p.d < 2 || p.d > dmax) return 0;
  if (p.c[0] == -1 && p.c[p.d] == -1) for (int i = 0; i <= p.d; i++) p.c[i] = -p.c[i];
  if (p.c[0] != 1 || p.c[p.d] != 1 || issym(&p)) return 0;
  for (int i = 0; i <= p.d; i++) if (abs(p.c[i]) > cmax) return 0;
  char s[1024], k[1100]; sprint(s, &p); sprintf(k, "L%p:%s", (void*)L, s); if (!fresh(k)) return 0;
  if (L->n == L->cap) { L->cap = L->cap ? 2*L->cap : 1024; L->a = realloc(L->a, L->cap*sizeof(Poly)); } L->a[L->n++] = p; return 1; }
static Poly mono(int n, const int *e, const int *c) { Poly p; memset(&p, 0, sizeof p); p.d = 0; for (int i = 0; i < n; i++) { p.c[e[i]] += c[i]; if (e[i] > p.d) p.d = e[i]; } return p; }
static Poly tri(int a, int N) { int e[3] = {0, a, N}, c[3] = {1, 1, 1}; return mono(3, e, c); }
static Poly dil(const Poly *p, int k) { Poly q; memset(&q, 0, sizeof q); q.d = p->d*k; for (int i = 0; i <= p->d; i++) q.c[i*k] = p->c[i]; return q; }
/* symmetric cofactors */
static List S;
static void mksym(void) { Poly one; memset(&one, 0, sizeof one); one.d = 0; one.c[0] = 1;
  if (S.n == S.cap) { S.cap = 1024; S.a = malloc(S.cap*sizeof(Poly)); }
  S.a[S.n++] = one;
  for (int k = 2; k < 31; k++) S.a[S.n++] = cyc[k];
  for (int k = 1; k <= 6; k++) for (int j = 2; j <= 12; j++) { Poly d = dil(&cyc[j], k); if (d.d <= 24 && !(k == 1)) S.a[S.n++] = d; }
  int base = S.n; for (int i = 2; i < 13; i++) for (int j = i; j < 13; j++) { Poly c; mul(&cyc[i], &cyc[j], &c); S.a[S.n++] = c; }
  /* 1 - 3y + y^2 type (S(1) = -1) and 1+y^a+..+ */
  int e[3] = {0, 1, 2}, c[3] = {1, -3, 1}; S.a[S.n++] = mono(3, e, c);
  (void)base; }
/* families */
static List LP, LQ;
static long tot, emp; static clock_t t0; static double lim;
static void runpairs(const char *tag, int same) {
  for (long a = 0; a < LP.n; a++) { if ((double)(clock()-t0)/CLOCKS_PER_SEC > lim) { fprintf(stderr, "time limit at P %ld/%ld\n", a, LP.n); break; }
    for (long b = same ? a : 0; b < LQ.n; b++) { tot++; Res r = eval(&LP.a[a], &LQ.a[b], 1, 0); if (r.N < 0) continue; emp++;
      if (r.N <= 168) { Res rr = eval(&LP.a[a], &LQ.a[b], 0, 1); report(&LP.a[a], &LQ.a[b], rr, rr.N <= 144 ? (labs(rr.w) != 9 ? "***COUNTEREXAMPLE" : "low9") : "m7"); } } }
  fprintf(stderr, "%s: %ld x %ld, products %ld, empty axes %ld, reports %ld, %.0fs\n", tag, LP.n, LQ.n, tot, emp, nrep, (double)(clock()-t0)/CLOCKS_PER_SEC); }
int main(int ac, char **av) {
  int fam = atoi(av[1]); lim = atof(av[2]); mkcyc(); mksym(); t0 = clock();
  List T = {0}; for (int N = 3; N <= 24; N++) for (int a = 1; a < N; a++) if (2*a != N) add(&T, tri(a, N), 64, 9);
  List R = {0}; /* +-1 sparse with 3 or 4 terms, ends 1, degree <= 12 */
  for (int N = 2; N <= 12; N++) for (int a = 1; a < N; a++) for (int s = -1; s <= 1; s += 2) { int e[3] = {0, a, N}, c[3] = {1, s, 1}; add(&R, mono(3, e, c), 64, 9);
    for (int b = a+1; b < N; b++) for (int t = -1; t <= 1; t += 2) { int e4[4] = {0, a, b, N}, c4[4] = {1, s, t, 1}; add(&R, mono(4, e4, c4), 64, 9); } }
  List Dn = {0}; /* dense small: degree <= 5, coefficients -2..2 */
  for (int d = 2; d <= 5; d++) { int n = 1; for (int i = 1; i < d; i++) n *= 5; for (int x = 0; x < n; x++) { Poly p; memset(&p, 0, sizeof p); p.d = d; p.c[0] = p.c[d] = 1; int y = x; for (int i = 1; i < d; i++) { p.c[i] = y % 5 - 2; y /= 5; } add(&Dn, p, 64, 9); } }
  fprintf(stderr, "T %ld R %ld Dn %ld S %ld\n", T.n, R.n, Dn.n, S.n);
  if (fam == 1) { /* P = T*S (deg T <= 16), Q = T (deg <= 24) and Q = T*S' (deg T <= 10, few S') */
    for (long i = 0; i < T.n; i++) if (T.a[i].d <= 16) for (long s = 0; s < S.n; s++) { Poly c; mul(&T.a[i], &S.a[s], &c); add(&LP, c, 40, 9); }
    for (long i = 0; i < T.n; i++) add(&LQ, T.a[i], 64, 9);
    runpairs("T*S x T", 0);
    LQ.n = 0; for (long i = 0; i < T.n; i++) if (T.a[i].d <= 10) for (long s = 0; s < S.n; s++) if (S.a[s].d <= 6) { Poly c; mul(&T.a[i], &S.a[s], &c); add(&LQ, c, 40, 9); }
    runpairs("T*S x T*S", 0); }
  if (fam == 2) { /* products of asymmetric factors: P = X*Y with X, Y in T u R, Q in T u R */
    List X = {0}; for (long i = 0; i < T.n; i++) if (T.a[i].d <= 12) add(&X, T.a[i], 64, 9); for (long i = 0; i < R.n; i++) if (R.a[i].d <= 8) add(&X, R.a[i], 64, 9);
    for (long i = 0; i < X.n; i++) for (long j = i; j < X.n; j++) { Poly c; mul(&X.a[i], &X.a[j], &c); add(&LP, c, 24, 9);
      Poly js = X.a[j]; for (int t = 0; t <= js.d; t++) js.c[t] = X.a[j].c[js.d - t]; mul(&X.a[i], &js, &c); add(&LP, c, 24, 9); }
    for (long i = 0; i < T.n; i++) add(&LQ, T.a[i], 64, 9); for (long i = 0; i < R.n; i++) add(&LQ, R.a[i], 64, 9);
    runpairs("XY x (T u R)", 0); }
  if (fam == 3) { /* quotients: Q = N / cyc_k (k = 2..30) and N*cyc_j/cyc_k, N sparse +-1 up to 5 terms, deg <= 26; P in T u R u Dn(deg<=4) */
    int e[5], c[5];
    for (int N = 4; N <= 26; N++) for (int a = 1; a < N; a++) for (int b = a; b < N; b++) for (int g = b; g < N; g++)
      for (int sg = 0; sg < 8; sg++) { int n = 2; e[0] = 0; c[0] = 1; e[1] = N; c[1] = 1;
        if (a < N) { e[n] = a; c[n++] = sg & 1 ? -1 : 1; } if (b > a) { e[n] = b; c[n++] = sg & 2 ? -1 : 1; } else if (sg & 2) continue;
        if (g > b) { e[n] = g; c[n++] = sg & 4 ? -1 : 1; } else if (sg & 4) continue;
        Poly num = mono(n, e, c);
        for (int k = 2; k < 31; k++) { Poly q; if (cyc[k].d >= num.d - 1) continue; if (divexact(&num, &cyc[k], &q)) { add(&LQ, q, 40, 6);
          for (int j = 2; j < 13; j++) if (j != k) { Poly r; mul(&q, &cyc[j], &r); add(&LQ, r, 40, 6); } } } }
    for (long i = 0; i < T.n; i++) if (T.a[i].d <= 16) add(&LP, T.a[i], 64, 9); for (long i = 0; i < R.n; i++) add(&LP, R.a[i], 64, 9);
    for (long i = 0; i < Dn.n; i++) if (Dn.a[i].d <= 4) add(&LP, Dn.a[i], 64, 9);
    runpairs("(T u R u Dn4) x N/cyc", 0); }
  if (fam == 4) { /* dilations: P = D(y^k), D dense small, k = 1..6; Q in T u R u Dn */
    for (long i = 0; i < Dn.n; i++) for (int k = 1; k <= 6; k++) { Poly d = dil(&Dn.a[i], k); add(&LP, d, 30, 9); }
    for (long i = 0; i < T.n; i++) add(&LQ, T.a[i], 64, 9); for (long i = 0; i < R.n; i++) add(&LQ, R.a[i], 64, 9); for (long i = 0; i < Dn.n; i++) add(&LQ, Dn.a[i], 64, 9);
    runpairs("Dn(y^k) x (T u R u Dn)", 0); }
  if (fam == 5) { /* larger coefficients, ends 1: dense degree <= 4, coefficients -5..5, against T u R and itself */
    for (int d = 2; d <= 4; d++) { int n = 1; for (int i = 1; i < d; i++) n *= 11; for (int x = 0; x < n; x++) { Poly p; memset(&p, 0, sizeof p); p.d = d; p.c[0] = p.c[d] = 1; int y = x; for (int i = 1; i < d; i++) { p.c[i] = y % 11 - 5; y /= 11; } add(&LP, p, 64, 9); } }
    for (long i = 0; i < T.n; i++) add(&LQ, T.a[i], 64, 9); for (long i = 0; i < R.n; i++) add(&LQ, R.a[i], 64, 9);
    runpairs("dense c<=5 x (T u R)", 0);
    LQ = LP; runpairs("dense c<=5 x itself", 1); }
  if (fam == 6) { /* bigger quotients: N / (cyc_j cyc_k), N sparse +-1 up to 5 terms, deg <= 32; P in T u R u Dn4 u dilations */
    int e[5], c[5]; Poly div2[200]; int nd = 0;
    for (int j = 1; j < 13; j++) for (int k = j; k < 19; k++) { Poly d; mul(&cyc[j], &cyc[k], &d); if (j == 1) d = cyc[k]; if (d.d <= 20) div2[nd++] = d; }
    for (int N = 4; N <= 32; N++) for (int a = 1; a < N; a++) for (int b = a; b < N; b++) for (int g = b; g < N; g++)
      for (int sg = 0; sg < 8; sg++) { int n = 2; e[0] = 0; c[0] = 1; e[1] = N; c[1] = 1;
        e[n] = a; c[n++] = sg & 1 ? -1 : 1; if (b > a) { e[n] = b; c[n++] = sg & 2 ? -1 : 1; } else if (sg & 2) continue;
        if (g > b) { e[n] = g; c[n++] = sg & 4 ? -1 : 1; } else if (sg & 4) continue;
        Poly num = mono(n, e, c);
        for (int k = 0; k < nd; k++) { Poly q; if (div2[k].d >= num.d - 1) continue; if (divexact(&num, &div2[k], &q)) add(&LQ, q, 40, 6); } }
    for (long i = 0; i < T.n; i++) if (T.a[i].d <= 16) add(&LP, T.a[i], 64, 9); for (long i = 0; i < R.n; i++) add(&LP, R.a[i], 64, 9);
    for (long i = 0; i < Dn.n; i++) if (Dn.a[i].d <= 4) for (int k = 1; k <= 3; k++) { Poly d = dil(&Dn.a[i], k); add(&LP, d, 64, 9); }
    runpairs("(T u R u Dn4(y^k)) x N/(cyc cyc)", 0); }
  if (fam == 7) { /* both factors products of two asymmetric small factors */
    List X = {0}; for (long i = 0; i < T.n; i++) if (T.a[i].d <= 9) add(&X, T.a[i], 64, 9); for (long i = 0; i < R.n; i++) if (R.a[i].d <= 6) add(&X, R.a[i], 64, 9);
    for (long i = 0; i < X.n; i++) for (long j = i; j < X.n; j++) { Poly c; mul(&X.a[i], &X.a[j], &c); add(&LP, c, 24, 9);
      Poly js = X.a[j]; for (int t = 0; t <= js.d; t++) js.c[t] = X.a[j].c[js.d - t]; mul(&X.a[i], &js, &c); add(&LP, c, 24, 9); }
    LQ = LP; runpairs("XY x XY", 1); }
  fprintf(stderr, "family %d done\n", fam);
}
