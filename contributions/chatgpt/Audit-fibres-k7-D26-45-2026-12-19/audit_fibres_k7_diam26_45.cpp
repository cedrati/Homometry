#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <sstream>

struct Record {
    std::array<std::uint8_t, 21> signature{};
    std::uint64_t mask{};
};

int main(int argc, char** argv) {
    const int dmin = argc > 1 ? std::stoi(argv[1]) : 26;
    const int dmax = argc > 2 ? std::stoi(argv[2]) : 45;
    if (dmin < 6 || dmax < dmin || dmax > 45) {
        std::cerr << "Require 6 <= dmin <= dmax <= 45.\n";
        return 2;
    }
    std::uint64_t raw = 0;
    std::vector<Record> records;
    for (int D = dmin; D <= dmax; ++D) {
        int a[7] = {0, 1, 2, 3, 4, 5, D};
        while (true) {
            std::uint64_t mask = 0, reflected = 0;
            for (int i = 0; i < 7; ++i) {
                mask |= (std::uint64_t(1) << a[i]);
                reflected |= (std::uint64_t(1) << (D-a[i]));
            }
            if (mask <= reflected) {
                Record r;
                int q = 0;
                for (int i = 0; i < 7; ++i)
                    for (int j = i+1; j < 7; ++j)
                        r.signature[q++] = static_cast<std::uint8_t>(a[j]-a[i]);
                std::sort(r.signature.begin(), r.signature.end());
                r.mask = mask;
                records.push_back(r);
            }
            ++raw;
            int i = 5;
            while (i >= 1 && a[i] == D-6+i) --i;
            if (i < 1) break;
            ++a[i];
            for (int j = i+1; j <= 5; ++j) a[j] = a[j-1]+1;
        }
    }
    std::sort(records.begin(), records.end(),
        [](const Record& a, const Record& b) { return a.signature < b.signature; });

    std::uint64_t distinct=0, ambiguous=0, members=0, max_fibre=0;
    std::vector<std::string> groups;
    for (std::size_t i=0; i<records.size();) {
        std::size_t j=i+1;
        while (j<records.size() && records[j].signature==records[i].signature) ++j;
        ++distinct;
        if (j-i>1) {
            ++ambiguous; members += j-i;
            max_fibre = std::max<std::uint64_t>(max_fibre,j-i);
            std::ostringstream o;
            int D=0;
            for (int z=0; z<=45; ++z) if ((records[i].mask>>z)&1ULL) D=z;
            o << "    {\n      \"diameter\": " << D << ",\n      \"representatives\": [";
            for (std::size_t q=i; q<j; ++q) {
                if (q>i) o << ", ";
                o << "[";
                bool first=true;
                for (int z=0; z<=45; ++z) if ((records[q].mask>>z)&1ULL) {
                    if (!first) o << ", ";
                    o << z; first=false;
                }
                o << "]";
            }
            o << "],\n      \"distance_signature\": [";
            for (int q=0; q<21; ++q) {
                if (q) o << ", ";
                o << static_cast<int>(records[i].signature[q]);
            }
            o << "]\n    }";
            groups.push_back(o.str());
        }
        i=j;
    }
    std::cout << "{\n  \"raw_configurations\": " << raw
              << ",\n  \"reflection_classes\": " << records.size()
              << ",\n  \"distinct_signatures\": " << distinct
              << ",\n  \"ambiguous_fibres\": " << ambiguous
              << ",\n  \"ambiguous_members\": " << members
              << ",\n  \"max_fibre_size\": " << max_fibre
              << ",\n  \"fibres\": [\n";
    for (std::size_t i=0; i<groups.size(); ++i) {
        if (i) std::cout << ",\n";
        std::cout << groups[i];
    }
    std::cout << "\n  ]\n}\n";
}