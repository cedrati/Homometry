// Reads pairs of twins (from ./pairs). For each pair: a = unmatched products p = ab(a+b) of the first set,
// b = those of the second. Keeps the pairs where the sum of p^s seems to have the same winner for all s
// (1000 values of s) but where the test on partial products fails. Then takes all products of N terms of
// each list, N = 2, 3, ..., and looks for the first N for which the test succeeds.
// The test is made in long double, then again in __float128 when a value is below 1e-9.   ./copies pairs.txt 5
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <quadmath.h>
#include <vector>
using namespace std;
typedef long double R;
typedef vector<pair<long long, long long>> List;  // product, multiplicity
const size_t LIMIT = 60000000;

List clean(List v) {
  sort(v.begin(), v.end());
  List r;
  for (auto& [p, c] : v)
    if (!r.empty() && r.back().first == p) r.back().second += c; else r.push_back({p, c});
  return r;
}
List times(const List& x, const List& y) {
  List r;
  r.reserve(x.size() * y.size());
  for (auto& [p, c] : x) for (auto& [q, d] : y) r.push_back({p * q, c * d});
  return clean(r);
}
// 1 if the test succeeds for one order of the two lists. T = long double, then __float128 when a value is small.
int small_seen = 0, undecided = 0;
long double ln(long long p, long double) { return logl(p); }
__float128 ln(long long p, __float128) { return logq(p); }
template <class T> bool test_with(const List& a, const List& b, T tiny) {
  size_t i = 0, j = 0;
  T g = 0, last = 0;
  long long n = 0;
  bool up = false, down = false, first = true;
  small_seen = 0;
  while (i < a.size() || j < b.size()) {
    long long p = j == b.size() || (i < a.size() && a[i].first <= b[j].first) ? a[i].first : b[j].first;
    if (n || first) {
      T x = ln(p, T(0));
      if (!first) g += n * (x - last);
      last = x;
    } else last = ln(p, T(0));
    bool first_term = first;
    first = false;
    T size = g < 0 ? -g : g;
    if (size > tiny) (g > 0 ? up : down) = true;
    else if (size > 0 && !first_term && i + j + 1 < a.size() + b.size()) small_seen++;  // not at the ends
    if (up && down) return false;
    if (i < a.size() && a[i].first == p) n += a[i++].second;
    if (j < b.size() && b[j].first == p) n -= b[j++].second;
  }
  return true;
}
bool test(const List& a, const List& b) {
  if (!test_with<long double>(a, b, 1e-9L)) return false;
  if (!small_seen) return true;
  // a value below 1e-20 that is not at the ends is not decided: the test is then counted as failed
  if (!test_with<__float128>(a, b, 1e-20Q)) return false;
  if (small_seen) undecided++;
  return !small_seen;
}
int powers(const List& a, const List& b) {  // 0 if both signs are seen
  R lo = logl(min(a[0].first, b[0].first)), hi = logl(max(a.back().first, b.back().first));
  int seen = 0;
  for (int k = 0; k < 1000; k++) {
    R s = 300 * powl(1e-4L, (k / 2) / 499.L) * (k % 2 ? 1 : -1), d = 0, z = 0, m = s > 0 ? hi : lo;
    for (auto& [p, c] : a) { R w = c * expl(s * (logl(p) - m)); d += w; z += w; }
    for (auto& [p, c] : b) { R w = c * expl(s * (logl(p) - m)); d -= w; z += w; }
    if (fabsl(d) > 1e-17L * z) seen |= d > 0 ? 1 : 2;
  }
  return seen == 3 ? 0 : seen;
}
int main(int, char** arg) {
  FILE* f = fopen(arg[1], "r");
  int nmax = atoi(arg[2]);
  unsigned x, y;
  long all = 0, direct = 0, one = 0;
  map<int, long> h;
  while (fscanf(f, "%u %u", &x, &y) == 2) {
    all++;
    map<long, int> c;
    for (int a = 1; a < 31; a++)
      for (int b = 1; a + b < 32; b++)
        c[(long)a * b * (a + b)] += __builtin_popcount(x & (x >> a) & (x >> (a + b))) - __builtin_popcount(y & (y >> a) & (y >> (a + b)));
    List a, b;
    for (auto& [p, m] : c) if (m > 0) a.push_back({p, m}); else if (m < 0) b.push_back({p, -m});
    if (test(a, b)) { direct++; continue; }
    if (!powers(a, b)) continue;
    one++;
    List A = a, B = b;
    int found = 0;
    for (int N = 2; N <= nmax && !found; N++) {
      if (A.size() * a.size() > LIMIT || B.size() * b.size() > LIMIT) break;
      A = times(A, a), B = times(B, b);
      if (test(A, B)) found = N;
    }
    h[found]++;
    if (one <= 6 || (found != 2 && h[found] <= 2)) {
      printf("N = %d:", found);
      for (unsigned s : {x, y}) { printf(" {"); for (int t = 0; t < 32; t++) if (s >> t & 1) printf(" %d", t); printf(" }"); }
      puts("");
    }
  }
  printf("pairs %ld, test succeeds at once %ld, one winner seen but test fails %ld\nfirst N that works (0: not found):", all, direct, one);
  for (auto& q : h) printf("  %d: %ld", q.first, q.second);
  printf("\ntests not decided: %d\n", undecided);
}
