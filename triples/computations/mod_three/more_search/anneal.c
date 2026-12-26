/* Simulated annealing on (P,Q), ends 1, minimising |F|_1 off axes + LAM * |F|_1 on axes and centre.
   usage: ./anneal seed seconds dpmax dqmax cmax forbid start
   forbid 0: |w| = 9 forbidden;  forbid 1: "both trinomials 1+y^a+y^N" forbidden (weight 9 allowed otherwise)
   start 0: random; 1: known m=7 pairs; 2: trinomial pairs with m<=6
   Reports every visited state with empty axes and |F|_1 <= 168. */
#include "core.h"
#include <time.h>
static int dpm, dqm, cm, forbid;
static int trinom(const Poly *p) { int n = 0; for (int i = 0; i <= p->d; i++) { if (p->c[i] && p->c[i] != 1) return 0; n += p->c[i] != 0; } return n == 3; }
static int admissible(const Poly *p, const Poly *q) {
  if (issym(p) || issym(q)) return 0;
  long w = weight(p)*weight(q);
  if (forbid == 0 && labs(w) == 9) return 0;
  if (forbid == 1 && trinom(p) && trinom(q)) return 0;
  return 1; }
static double energy(const Poly *p, const Poly *q, Res *out) { Res r = eval(p, q, 0, 0); *out = r; return (r.N - r.Nax) + 6.0*r.Nax; }
static void randpoly(Poly *p, int dmax) { p->d = 2 + rnd() % (dmax-1); memset(p->c, 0, sizeof p->c); p->c[0] = p->c[p->d] = 1;
  int k = 1 + rnd() % 3; for (int t = 0; t < k; t++) { int i = 1 + rnd() % (p->d-1); p->c[i] = (int)(rnd() % (2*cm+1)) - cm; } }
static void setp(Poly *p, const int *c, int d) { p->d = d; memset(p->c, 0, sizeof p->c); for (int i = 0; i <= d; i++) p->c[i] = c[i]; }
static void mutate(Poly *p, int dmax) {
  double u = urand();
  if (u < 0.08 && p->d < dmax) { /* extend */ int old = p->d; p->d++; p->c[p->d] = 1; p->c[old] = (int)(rnd() % 3) - 1; return; }
  if (u < 0.16 && p->d > 2) { int old = p->d; p->d--; p->c[p->d] = 1; p->c[old] = 0; return; }
  if (u < 0.22 && p->d > 2) { /* shift start */ memmove(p->c, p->c+1, sizeof(int)*p->d); p->d--; p->c[0] = 1; return; }
  if (u < 0.30) { /* move a term */ int i = 1 + rnd() % (p->d-1), j = 1 + rnd() % (p->d-1); int t = p->c[i]; p->c[i] = p->c[j]; p->c[j] = t; return; }
  int i = 1 + rnd() % (p->d-1); int v = p->c[i] + ((rnd() & 1) ? 1 : -1); if (v > cm) v = cm; if (v < -cm) v = -cm; p->c[i] = v;
}
int main(int ac, char **av) {
  long seed = atol(av[1]); double secs = atof(av[2]); dpm = atoi(av[3]); dqm = atoi(av[4]); cm = atoi(av[5]); forbid = atoi(av[6]); int start = atoi(av[7]);
  rs ^= seed * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 10; i++) rnd();
  int K1p[] = {1,1,0,0,0,1}, K1q[] = {1,0,0,1,0,0,1,0,0,0,0,0,1};
  int K2p[] = {1,0,-1,1}, K2q[] = {1,1,1,1,0,0,0,1,1,1};
  int K3p[] = {1,0,1,0,0,0,0,0,0,0,1}, K3q[] = {1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1};
  clock_t t0 = clock(); long it = 0, restarts = 0; double best = 1e18;
  while ((double)(clock()-t0)/CLOCKS_PER_SEC < secs) {
    Poly p, q;
    do {
      if (start == 1) { int k = restarts % 3; if (k == 0) { setp(&p, K1p, 5); setp(&q, K1q, 12); } else if (k == 1) { setp(&p, K2p, 3); setp(&q, K2q, 9); } else { setp(&p, K3p, 10); setp(&q, K3q, 24); }
        for (int t = 0; t < 1 + (int)(rnd()%3); t++) { if (rnd()&1) mutate(&p, dpm > p.d ? dpm : p.d); else mutate(&q, dqm > q.d ? dqm : q.d); } }
      else if (start == 2) { p.d = 3 + rnd()%(dpm-2); memset(p.c,0,sizeof p.c); p.c[0]=p.c[p.d]=1; do p.c[1+rnd()%(p.d-1)] = 1; while (issym(&p) && (memset(p.c+1,0,sizeof(int)*(p.d-1)),1));
        q.d = 3 + rnd()%(dqm-2); memset(q.c,0,sizeof q.c); q.c[0]=q.c[q.d]=1; do q.c[1+rnd()%(q.d-1)] = 1; while (issym(&q) && (memset(q.c+1,0,sizeof(int)*(q.d-1)),1));
        mutate(&p, dpm); mutate(&q, dqm); }
      else { randpoly(&p, dpm); randpoly(&q, dqm); }
    } while (!admissible(&p, &q));
    int dpl = p.d > dpm ? p.d : dpm, dql = q.d > dqm ? q.d : dqm;
    Res r; double E = energy(&p, &q, &r); double T0 = 60, T1 = 2; long steps = 60000;
    for (long s = 0; s < steps; s++, it++) {
      double T = T0 * pow(T1/T0, (double)s/steps);
      Poly p2 = p, q2 = q; int nm = 1 + (urand() < 0.3);
      for (int t = 0; t < nm; t++) { if (rnd() & 1) mutate(&p2, dpl); else mutate(&q2, dql); }
      if (!admissible(&p2, &q2)) continue;
      Res r2; double E2 = energy(&p2, &q2, &r2);
      if (E2 <= E || urand() < exp((E-E2)/T)) { p = p2; q = q2; E = E2; r = r2;
        if (r.Nax == 0 && r.N <= 168) { Res rr = eval(&p, &q, 0, 1); report(&p, &q, rr, rr.N <= 144 ? (labs(rr.w) != 9 ? "***COUNTEREXAMPLE" : "low9") : "m7"); }
        if (E < best) best = E; }
    }
    restarts++;
  }
  fprintf(stderr, "seed %ld: %ld steps, %ld restarts, best energy %.0f, %ld reports, %.0fs\n", seed, it, restarts, best, nrep, (double)(clock()-t0)/CLOCKS_PER_SEC);
}
