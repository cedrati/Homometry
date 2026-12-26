/* Conjecture 3, devil's advocate: shared evaluation code.  P,Q: int arrays c[0..d], ends 1. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define MAXD 64
typedef struct { int d; int c[MAXD+1]; } Poly;
typedef struct { long N, Nax, NU, NV, D; long w; int ok_axes; } Res;

static int G[4*MAXD+3][4*MAXD+3];
/* triple map of X minus that of Y (each with mirror), into G centred at R; returns sum |G| off axes, axes */
static void tripmap(const int *X, const int *Y, int R, long *off, long *ax) {
  int W = 2*R+1;
  for (int i = 0; i < W; i++) memset(G[i], 0, sizeof(int)*W);
  int ix[2*MAXD+2], n;
  for (int s = 0; s < 2; s++) {
    const int *Z = s ? Y : X; int sg = s ? -1 : 1; n = 0;
    for (int i = 0; i <= R; i++) if (Z[i]) ix[n++] = i;
    for (int a = 0; a < n; a++) { int i = ix[a]; for (int b = 0; b < n; b++) { int j = ix[b]; int u = sg*Z[i]*Z[j];
      for (int c = 0; c < n; c++) { int k = ix[c]; int w = u*Z[k];
        G[i-k+R][j-k+R] += w; G[k-i+R][k-j+R] += w; } } }
  }
  long o = 0, x = 0;
  for (int i = 0; i < W; i++) for (int j = 0; j < W; j++) { int v = abs(G[i][j]); if (!v) continue;
    if (i == R || j == R || i == j) x += v; else o += v; }
  *off = o; *ax = x;
}
static int issym(const Poly *p) { for (int i = 0; i <= p->d; i++) if (p->c[i] != p->c[p->d-i]) return 0; return 1; }
static long weight(const Poly *p) { long s = 0; for (int i = 0; i <= p->d; i++) s += p->c[i]; return s; }
static long normU(const Poly *p) { int R = p->d, W = 2*R+1; static int H[2*MAXD+3][2*MAXD+3];
  for (int i = 0; i < W; i++) memset(H[i], 0, sizeof(int)*W);
  for (int i = 0; i <= R; i++) if (p->c[i]) for (int j = 0; j <= R; j++) if (p->c[j]) for (int k = 0; k <= R; k++) if (p->c[k]) {
    int w = p->c[i]*p->c[j]*p->c[k]; H[i-k+R][j-k+R] += w; H[k-i+R][k-j+R] -= w; }
  long s = 0; for (int i = 0; i < W; i++) for (int j = 0; j < W; j++) s += abs(H[i][j]); return s; }
/* full evaluation; if fast, return early (N=-1) when axes not empty */
static int AA[2*MAXD+2], BB[2*MAXD+2];
static Res eval(const Poly *p, const Poly *q, int fast, int extras) {
  Res r; memset(&r, 0, sizeof r); int R = p->d + q->d;
  memset(AA, 0, sizeof(int)*(R+1)); memset(BB, 0, sizeof(int)*(R+1));
  for (int i = 0; i <= p->d; i++) if (p->c[i]) for (int j = 0; j <= q->d; j++) { AA[i+j] += p->c[i]*q->c[j]; BB[i+j] += p->c[i]*q->c[q->d-j]; }
  r.w = weight(p)*weight(q);
  if (fast) { long s = 0; for (int i = 0; i <= R; i++) s += (long)AA[i]*AA[i]*AA[i] - (long)BB[i]*BB[i]*BB[i];
    if (s) { r.N = -1; return r; }
    for (int d = 1; d <= R; d++) { long g = 0; for (int i = 0; i+d <= R; i++) g += (long)AA[i]*AA[i+d]*(AA[i]+AA[i+d]) - (long)BB[i]*BB[i+d]*(BB[i]+BB[i+d]);
      if (g) { r.N = -1; return r; } } }
  long o, x; tripmap(AA, BB, R, &o, &x); r.N = o + x; r.Nax = x; r.ok_axes = (x == 0);
  if (extras) { r.NU = normU(p); r.NV = normU(q);
    int dp[MAXD+1], dq[MAXD+1]; for (int i = 0; i <= p->d; i++) dp[i] = p->c[i]-p->c[p->d-i]; for (int i = 0; i <= q->d; i++) dq[i] = q->c[i]-q->c[q->d-i];
    long D = 0; for (int k = 0; k <= R; k++) { long s = 0; for (int i = 0; i <= p->d; i++) { int j = k-i; if (j >= 0 && j <= q->d) s += dp[i]*dq[j]; } D += labs(s); } r.D = D; }
  return r;
}
static void canon(const Poly *p, int *out) { /* lexicographically smaller of p, p* */
  int rev = 0; for (int i = 0; i <= p->d; i++) { int a = p->c[i], b = p->c[p->d-i]; if (a != b) { rev = b < a; break; } }
  for (int i = 0; i <= p->d; i++) out[i] = rev ? p->c[p->d-i] : p->c[i]; }
static void sprint(char *s, const Poly *p) { int c[MAXD+1]; canon(p, c); s[0] = 0; for (int i = 0; i <= p->d; i++) sprintf(s+strlen(s), "%d%s", c[i], i < p->d ? "," : ""); }
/* hash set of printed keys */
#define HS (1<<22)
static uint64_t *hset;
static uint64_t fnv(const char *s) { uint64_t h = 1469598103934665603ULL; while (*s) { h ^= (unsigned char)*s++; h *= 1099511628211ULL; } return h ? h : 1; }
static int fresh(const char *k) { if (!hset) hset = calloc(HS, 8); uint64_t h = fnv(k); size_t i = h & (HS-1);
  while (hset[i]) { if (hset[i] == h) return 0; i = (i+1) & (HS-1); } hset[i] = h; return 1; }
/* report: N tP tQ D w P Q  (P,Q ordered canonically) */
static long nrep = 0;
static void report(const Poly *p, const Poly *q, Res r, const char *tag) {
  char a[1024], b[1024], k[2100]; sprint(a, p); sprint(b, q);
  const char *x = a, *y = b; long nu = r.NU, nv = r.NV; if (strcmp(a, b) > 0) { x = b; y = a; nu = r.NV; nv = r.NU; }
  sprintf(k, "%s|%s", x, y); if (!fresh(k)) return; nrep++;
  printf("%s N=%ld m=%ld w=%ld tP=%ld tQ=%ld D=%ld P=%s Q=%s\n", tag, r.N, r.N/24, r.w, nu/12, nv/12, r.D, x, y); fflush(stdout);
}
static uint64_t rs = 88172645463325252ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double urand(void) { return (rnd() >> 11) * (1.0/9007199254740992.0); }
