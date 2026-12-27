// Reads pairs of twins (from ./pairs) and checks the ladder of note 35 on each of them.
// c(p) = number of triples with product p in the first set, minus the same for the second set.
// P: sum of c p^s;  E, B: sums of c exp(-t p) and c exp(-(t p)^2);  N: running sum of c;
// G: integral of N in ln p.  Signs are read in long double, on grids for P, E, B: the numbers of
// changes of P, E, B are lower bounds.   ./ladder pairs.txt
#include <cmath>
#include <cstdio>
#include <map>
#include <vector>
using namespace std;
typedef long double R;
struct Term { R p, c; };

int changes(const vector<R>& v, R tiny) {
  int count = 0, last = 0;
  for (R x : v) {
    int s = fabsl(x) <= tiny ? 0 : x > 0 ? 1 : -1;
    if (s && last && s != last) count++;
    if (s) last = s;
  }
  return count;
}
// sum of c exp(e(p)), divided by the sum of the sizes; 0 if it is only rounding error
template <class F> R relative(const vector<Term>& v, F e) {
  R top = -INFINITY, d = 0, size = 0;
  for (auto& x : v) top = max(top, e(x.p));
  for (auto& x : v) { R w = x.c * expl(e(x.p) - top); d += w, size += fabsl(w); }
  return fabsl(d) < 3e-17L * size ? 0 : d / size;
}
int main(int, char** arg) {
  FILE* f = fopen(arg[1], "r");
  unsigned x, y;
  long total = 0, tight = 0, wrong[7] = {};
  map<int, long> hP, hG, hN;
  while (fscanf(f, "%u %u", &x, &y) == 2) {
    map<long, int> m;
    for (int a = 1; a < 31; a++)
      for (int b = 1; a + b < 32; b++)
        m[(long)a * b * (a + b)] += __builtin_popcount(x & (x >> a) & (x >> (a + b))) - __builtin_popcount(y & (y >> a) & (y >> (a + b)));
    vector<Term> v;
    for (auto& q : m) if (q.second) v.push_back({(R)q.first, (R)q.second});
    vector<R> list, N, G, P, P1, P2, E[2];
    R n = 0, g = 0, second = 0;
    for (size_t i = 0; i < v.size(); i++) {
      if (i) g += n * logl(v[i].p / v[i - 1].p);
      n += v[i].c;
      list.push_back(v[i].c), N.push_back(n), G.push_back(g);
      R l = logl(v[i].p / v[0].p);
      second += v[i].c * l * l;
    }
    // powers: s from -300 to 300; near 0 the sum is like s^2 times "second"
    auto power = [&](R s) {
      R r = relative(v, [&](R p) { return s * logl(p); });
      P.push_back(r);
      if (s < 1) P1.push_back(r);
      if (s < 2) P2.push_back(r);
    };
    for (int k = 0; k < 500; k++) power(-300 * powl(1e-4L, k / 499.L));
    P.push_back(second), P1.push_back(second), P2.push_back(second);
    for (int k = 499; k >= 0; k--) power(300 * powl(1e-4L, k / 499.L));
    for (int k = 0; k < 400; k++) {
      R t = 1e-4L / v.back().p * powl(1e7L * v.back().p / v[0].p, k / 399.L);
      E[0].push_back(relative(v, [&](R p) { return -t * p; }));
      E[1].push_back(relative(v, [&](R p) { return -t * p * t * p; }));
    }
    int cl = changes(list, .5), cN = changes(N, .5), cG = changes(G, 1e-13L), cP = changes(P, 0);
    int c1 = changes(P1, 0), c2 = changes(P2, 0), cE = changes(E[0], 0), cB = changes(E[1], 0);
    total++;
    hP[cP]++, hG[cG]++, hN[cN]++;
    tight += 1 + c1 == cE;
    wrong[0] += 1 + c1 > cE, wrong[1] += 1 + c2 > cB, wrong[2] += cE > cB, wrong[3] += cB > cN;
    wrong[4] += cN > cl - 1, wrong[5] += cP > cG, wrong[6] += cG > cN - 1;
  }
  auto print = [](const char* name, map<int, long>& h) {
    printf("%s", name);
    for (auto& q : h) printf("  %d: %ld", q.first, q.second);
    puts("");
  };
  printf("pairs %ld\n", total);
  print("changes of P:", hP), print("changes of G:", hG), print("changes of N:", hN);
  printf("failures: 1+P(s<1)<=E %ld, 1+P(s<2)<=B %ld, E<=B %ld, B<=N %ld, N<=list-1 %ld, P<=G %ld, G<=N-1 %ld\n",
         wrong[0], wrong[1], wrong[2], wrong[3], wrong[4], wrong[5], wrong[6]);
  printf("equality 1+P(s<1)=E: %ld\n", tight);
}
