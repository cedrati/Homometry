// Independent exact k=7 homometry census in F_p.
// No hashing: all 21 circular distances are stored and compared exactly.
// Enumerates every 7-subset, groups equal profiles, then quotients each
// configuration by translations and reflection. Reports raw unordered pairs
// of distinct G-orbits (not quotienting by multiplicative scalars).
//
// Practical target: p <= 31. The uint8_t distance key is valid for p <= 63.

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <set>
#include <vector>

using namespace std;

static int p;

struct Record {
    array<uint8_t, 21> profile;
    uint64_t mask;
};

static array<uint8_t, 21> distance_profile(const array<int, 7>& s) {
    array<uint8_t, 21> key{};
    int n = 0;
    for (int i = 0; i < 7; ++i) {
        for (int j = i + 1; j < 7; ++j) {
            const int d = abs(s[i] - s[j]);
            key[n++] = static_cast<uint8_t>(min(d, p - d));
        }
    }
    sort(key.begin(), key.end());
    return key;
}

static array<uint8_t, 7> dihedral_canonical(const array<int, 7>& s) {
    array<uint8_t, 7> best{};
    bool first = true;
    for (int sign : {1, -1}) {
        array<int, 7> transformed{};
        for (int i = 0; i < 7; ++i)
            transformed[i] = (sign * s[i] % p + p) % p;

        for (int anchor = 0; anchor < 7; ++anchor) {
            array<uint8_t, 7> candidate{};
            const int base = transformed[anchor];
            for (int i = 0; i < 7; ++i)
                candidate[i] = static_cast<uint8_t>(
                    (transformed[i] - base + p) % p);
            sort(candidate.begin(), candidate.end());
            if (first || candidate < best) {
                best = candidate;
                first = false;
            }
        }
    }
    return best;
}

int main(int argc, char** argv) {
    if (argc != 2) {
        cerr << "usage: exact_k7_direct p (recommended p <= 31)\n";
        return 2;
    }
    p = atoi(argv[1]);
    if (p < 7 || p > 63) {
        cerr << "p must satisfy 7 <= p <= 63\n";
        return 2;
    }

    vector<Record> records;
    array<int, 7> s{};

    function<void(int, int)> enumerate = [&](int depth, int start) {
        if (depth == 7) {
            Record r{};
            r.profile = distance_profile(s);
            for (int x : s) r.mask |= (uint64_t(1) << x);
            records.push_back(r);
            return;
        }
        for (int x = start; x <= p - (7 - depth); ++x) {
            s[depth] = x;
            enumerate(depth + 1, x + 1);
        }
    };
    enumerate(0, 0);

    sort(records.begin(), records.end(),
         [](const Record& a, const Record& b) {
             return a.profile < b.profile;
         });

    uint64_t nontrivial_fibres = 0;
    uint64_t raw_orbit_pairs = 0;
    uint64_t fibres_with_more_than_two_orbits = 0;

    for (size_t i = 0; i < records.size();) {
        size_t j = i + 1;
        while (j < records.size() &&
               records[j].profile == records[i].profile)
            ++j;

        if (j - i > 1) {
            set<array<uint8_t, 7>> orbits;
            for (size_t t = i; t < j; ++t) {
                array<int, 7> current{};
                int k = 0;
                for (int x = 0; x < p; ++x)
                    if (records[t].mask & (uint64_t(1) << x))
                        current[k++] = x;
                orbits.insert(dihedral_canonical(current));
            }

            const uint64_t m = orbits.size();
            if (m > 1) {
                ++nontrivial_fibres;
                if (m > 2) ++fibres_with_more_than_two_orbits;
                raw_orbit_pairs += m * (m - 1) / 2;
            }
        }
        i = j;
    }

    cout << "p=" << p
         << " subsets=" << records.size()
         << " nontrivial_fibres=" << nontrivial_fibres
         << " raw_G_orbit_pairs=" << raw_orbit_pairs
         << " fibres_size_gt_2=" << fibres_with_more_than_two_orbits
         << "\n";
    return 0;
}
