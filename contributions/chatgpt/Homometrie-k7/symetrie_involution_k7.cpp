// Exhaustive audit of 7-point subsets with an affine involution x -> u-x.
// After translating the unique center to 0, every such set is {0, +/-a, +/-b, +/-c}.
// The three antipodal classes are distinct in F_p^*/{+/-1}.
// For odd prime p, the 21 circular distances determine the ordered difference multiset.
// Exact key: all 21 sorted distances stored as uint16_t (p <= 431).
#include <bits/stdc++.h>
using namespace std;

int main() {
    constexpr int N = 431;
    vector<bool> prime(N + 1, true);
    prime[0] = prime[1] = false;
    for (int i = 2; i * i <= N; ++i)
        if (prime[i])
            for (int j = i * i; j <= N; j += i) prime[j] = false;

    long long total = 0, total_profiles = 0, collisions = 0;
    for (int p = 11; p <= N; ++p) if (prime[p]) {
        const int h = (p - 1) / 2;
        unordered_set<string> profiles;
        profiles.reserve(static_cast<size_t>(h) * h * h / 8 + 16);
        long long count = 0, local_collisions = 0;

        for (int a = 1; a <= h - 2; ++a)
            for (int b = a + 1; b <= h - 1; ++b)
                for (int c = b + 1; c <= h; ++c) {
                    const int s[7] = {0, a, p-a, b, p-b, c, p-c};
                    uint16_t d[21];
                    int q = 0;
                    for (int i = 0; i < 7; ++i)
                        for (int j = i + 1; j < 7; ++j) {
                            int x = abs(s[i] - s[j]);
                            if (x > p - x) x = p - x;
                            d[q++] = static_cast<uint16_t>(x);
                        }
                    sort(d, d + 21);
                    string key(reinterpret_cast<const char*>(d), sizeof(d));
                    if (!profiles.insert(std::move(key)).second)
                        ++local_collisions;
                    ++count;
                }

        total += count;
        total_profiles += static_cast<long long>(profiles.size());
        collisions += local_collisions;
        cout << "p=" << p
             << " configurations=" << count
             << " distinct_profiles=" << profiles.size()
             << " collisions=" << local_collisions << '\n';
    }
    cout << "TOTAL configurations=" << total
         << " distinct_profiles=" << total_profiles
         << " collisions=" << collisions << '\n';
    return collisions == 0 ? 0 : 1;
}
