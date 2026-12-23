#include <bits/stdc++.h>
using namespace std;

// Exact mixed homometry scan for 7-subsets of F_p.
// A profile is the sorted multiset of the 21 unoriented circular distances.
// For odd p, this is equivalent to the full oriented difference multiset:
// each unordered pair contributes the two residues +/-d.

struct Key {
    array<uint8_t, 21> d;
    bool operator==(Key const& o) const { return d == o.d; }
};
struct KeyHash {
    size_t operator()(Key const& k) const noexcept {
        uint64_t h = 1469598103934665603ULL;
        for (uint8_t x : k.d) { h ^= x; h *= 1099511628211ULL; }
        return static_cast<size_t>(h);
    }
};
struct Value {
    // 0 = only nonsymmetric sets seen; 1 = only symmetric sets seen;
    // 2 = both types seen for this exact distance profile.
    uint8_t state;
    uint64_t first_mask;
    uint64_t symmetric_mask;
    uint64_t nonsymmetric_mask;
};

static bool prime(int p) {
    if (p < 2) return false;
    for (int d = 2; d * d <= p; ++d)
        if (p % d == 0) return false;
    return true;
}

static bool has_involution_symmetry(uint64_t mask, int p) {
    // Test every affine involution x -> u-x.
    for (int u = 0; u < p; ++u) {
        bool ok = true;
        for (int x = 0; x < p; ++x) if (mask & (1ULL << x)) {
            int y = (u - x + p) % p;
            if (!(mask & (1ULL << y))) { ok = false; break; }
        }
        if (ok) return true;
    }
    return false;
}

static void print_set(uint64_t mask, int p) {
    cout << "{";
    bool first = true;
    for (int x = 0; x < p; ++x) if (mask & (1ULL << x)) {
        if (!first) cout << ",";
        cout << x;
        first = false;
    }
    cout << "}";
}

static void scan_prime(int p) {
    unordered_map<Key, Value, KeyHash> profiles;
    profiles.reserve(1u << 20);

    uint64_t total = 0, symmetric_sets = 0, mixed_profiles = 0;
    vector<pair<uint64_t, uint64_t>> examples;
    int a[7];

    function<void(int,int)> enumerate = [&](int depth, int start) {
        if (depth == 7) {
            ++total;
            uint64_t mask = 0;
            for (int i = 0; i < 7; ++i) mask |= 1ULL << a[i];

            bool symmetric = has_involution_symmetry(mask, p);
            if (symmetric) ++symmetric_sets;

            Key key;
            int z = 0;
            for (int i = 0; i < 7; ++i)
                for (int j = i + 1; j < 7; ++j) {
                    int delta = abs(a[i] - a[j]);
                    key.d[z++] = static_cast<uint8_t>(min(delta, p - delta));
                }
            sort(key.d.begin(), key.d.end());

            auto it = profiles.find(key);
            if (it == profiles.end()) {
                profiles.emplace(key, Value{
                    static_cast<uint8_t>(symmetric ? 1 : 0),
                    mask,
                    symmetric ? mask : 0,
                    symmetric ? 0 : mask
                });
            } else {
                Value& v = it->second;
                if (v.state != 2 &&
                    ((v.state == 1 && !symmetric) ||
                     (v.state == 0 && symmetric))) {
                    v.state = 2;
                    if (symmetric) v.symmetric_mask = mask;
                    else v.nonsymmetric_mask = mask;
                    ++mixed_profiles;
                    if (examples.size() < 12)
                        examples.emplace_back(v.symmetric_mask, v.nonsymmetric_mask);
                }
            }
            return;
        }

        for (int x = start; x <= p - (7 - depth); ++x) {
            a[depth] = x;
            enumerate(depth + 1, x + 1);
        }
    };

    enumerate(0, 0);
    cout << "p=" << p
         << " total=" << total
         << " symmetric_sets=" << symmetric_sets
         << " distinct_profiles=" << profiles.size()
         << " mixed_profiles=" << mixed_profiles << "\n";

    for (auto [s, n] : examples) {
        cout << "  symmetric="; print_set(s, p);
        cout << " nonsymmetric="; print_set(n, p);
        cout << "\n";
    }
}

int main() {
    for (int p : {11, 13, 17, 19, 23, 29, 31, 37, 41, 43})
        if (prime(p)) scan_prime(p);
    return 0;
}
