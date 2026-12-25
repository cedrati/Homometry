// Note 23. Lists every set of integers with the distances of A_n, by backtracking, without using the proof.
// Sets are counted up to a shift and a flip, so the expected answer is 2 (A and B).
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
#include <algorithm>
using namespace std;
static int N, D[512];
static vector<int> S;
static set<vector<int>> found;

static void search() {
    int m = N;                       // largest distance not yet used
    while (m && !D[m]) m--;
    if (!m) {
        vector<int> a = S, b;
        sort(a.begin(), a.end());
        for (int x : a) b.push_back(N - x);
        sort(b.begin(), b.end());
        found.insert(min(a, b));
        return;
    }
    for (int side = 0; side < 2; side++) {   // it must start from 0 or from N
        int x = side ? N - m : m;
        if (side && x == m) break;
        size_t i = 0;
        bool ok = true;
        for (; i < S.size(); i++) {
            int d = abs(S[i] - x);
            if (d == 0 || D[d] == 0) { ok = false; break; }
            D[d]--;
        }
        if (ok) { S.push_back(x); search(); S.pop_back(); }
        for (size_t j = 0; j < i; j++) D[abs(S[j] - x)]++;
    }
}

int main() {
    for (int n = 10; n <= 40; n++) {
        N = n + 5;
        set<int> A = {0, 1, n - 1, n, n + 1, n + 5};
        for (int i = 3; i <= n - 4; i++) A.insert(i);
        for (int &d : D) d = 0;
        for (int a : A) for (int b : A) if (a < b) D[b - a]++;
        S = {0, N}; D[N]--; found.clear();
        search();
        printf("n = %d: %zu sets\n", n, found.size());
    }
}
