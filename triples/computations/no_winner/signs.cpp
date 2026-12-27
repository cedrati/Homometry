// For every pair of twins (sets of integers) up to a given diameter: how many times does the
// difference of the sums of exp(-t p), then of exp(-(t p)^2), change sign? p = ab(a+b).
// The sign is read on 400 widths, in long double. A value too close to 0 is ignored.
// So the counts are lower bounds, not proofs.   ./signs 27
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <utility>
#include <vector>
using namespace std;
typedef unsigned long long u64;

int changes(const vector<pair<long, int>>& v, bool bell) {
  auto x = [&](long p) { return bell ? (long double)p * p : (long double)p; };
  long double lo = x(v.front().first), hi = x(v.back().first), a = 1e-4L / hi, b = 1e3L / lo;
  int count = 0, last = 0;
  for (int k = 0; k < 400; k++) {
    long double t = a * powl(b / a, k / 399.L), d = 0, size = 0;
    for (auto& [p, c] : v) {
      long double w = c * expl(-t * (x(p) - lo));
      d += w, size += fabsl(w);
    }
    int s = fabsl(d) < 3e-17L * size ? 0 : d > 0 ? 1 : -1;
    if (s && last && s != last) count++;
    if (s) last = s;
  }
  return count;
}

int main(int, char** arg) {
  int max_diameter = atoi(arg[1]);
  long pairs = 0, same = 0;
  map<int, long> h[2];
  for (int D = 3; D <= max_diameter; D++) {
    vector<pair<u64, unsigned>> w;
    for (u64 b = 0; b < (1ull << (D - 1)); b++) {
      unsigned s = 1u | (unsigned)(b << 1) | (1u << D), r = 0;
      for (int i = 0; i <= D; i++) r = r << 1 | (s >> i & 1);
      if (s > r) continue;
      u64 key = 0;
      for (int d = 1; d <= D; d++) key = (key ^ __builtin_popcount(s & (s >> d))) * 0x9E3779B97F4A7C15ull, key ^= key >> 29;
      w.push_back({key, s});
    }
    sort(w.begin(), w.end());
    for (size_t i = 0; i < w.size(); i++)
      for (size_t j = i + 1; j < w.size() && w[j].first == w[i].first; j++) {
        unsigned x = w[i].second, y = w[j].second;
        bool twins = true;
        for (int d = 1; d <= D; d++) twins &= __builtin_popcount(x & (x >> d)) == __builtin_popcount(y & (y >> d));
        if (!twins) continue;
        pairs++;
        map<long, int> c;
        for (int a = 1; a < D; a++)
          for (int b = 1; a + b <= D; b++)
            c[(long)a * b * (a + b)] += __builtin_popcount(x & (x >> a) & (x >> (a + b))) - __builtin_popcount(y & (y >> a) & (y >> (a + b)));
        vector<pair<long, int>> v;
        for (auto& q : c) if (q.second) v.push_back(q);
        if (v.empty()) { same++; continue; }
        for (int e = 0; e < 2; e++) h[e][changes(v, e)]++;
      }
  }
  printf("pairs of twins: %ld, pairs with the same products: %ld\n", pairs, same);
  for (int e = 0; e < 2; e++) {
    printf("changes of sign found, %s:", e ? "exp(-(t p)^2)" : "exp(-t p)");
    for (auto& q : h[e]) printf("  %d: %ld", q.first, q.second);
    puts("");
  }
}
