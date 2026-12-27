// Prints all pairs of twins (sets of integers, one bit per point) up to a given diameter.   ./pairs 27 > pairs.txt
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <utility>
#include <vector>
using namespace std;
typedef unsigned long long u64;

int main(int, char** arg) {
  int max_diameter = atoi(arg[1]);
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
        printf("%u %u\n", x, y);
      }
  }
}
