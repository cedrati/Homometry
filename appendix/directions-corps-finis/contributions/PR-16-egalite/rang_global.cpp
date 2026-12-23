// PR-16 — Rang global r(X) = min{|S| : X libre sur S, S actifs ≠ X} sur F_p (Claude, 17/12/2026).
// Extrait de egalite.cpp (mêmes fonctions freeOn / globalRank). X normalisé en (1,0) par affinité du temps.
// usage : ./rang_global p cap
// --- en-tête d'origine :
// PR-16 — Énumérateur du cas d'égalité |A| = ℓ′(A) + 1 (Claude, 17/12/2026). Moteur neuf.
// Il ne reprend ni cplus.cpp, ni general.py, ni premisses.py. Il réutilise seulement les définitions de
// 04_audit_L §0.
//
// Pour chaque (V, A, X), avec X libre sur A :
//   * classes de minimalité, distinguées et non confondues :
//       RET     : X non libre sur A∖{Y} pour tout Y ;
//       INC     : aucune partie propre de A n'est libre. Avec M = A, cette notion COÏNCIDE avec
//                 « aucune partie de cardinal < |A| » (MIN_A, le « MIN » de cplus.cpp) ;
//       MINglob : aucun ensemble d'actifs (≠ X) de cardinal < |A| sur lequel X est libre, dans l'univers
//                 de TOUTES les droites actives de F_p (rang global).
//     On a MINglob ⇒ INC ⇒ RET.
//   * égalité : |A| = |T(A)| − n + 1 ;
//   * branche B : Q = ∅. Branche « paire unique » (PU) : un instant de T(A) a une seule paire témoin.
//     On a Q ≠ ∅ ⇒ PU.
//   * côté dual : P = {(0,v)} ∪ {(w,a)} ; on calcule directement |D(P)| et [verticale ∈ D(P)], et on
//     contrôle |T| = |D(P)| − [vert].
//   * structure prédite en branche B (égalité, |A| ≥ 2) :
//       (S1) chaque Y épingle seul exactement un instant π(Y) ;
//       (S2) π(Y) ∈ D_Y ;
//       (S3) D_Y = U ⊔ {π(Y)}, et donc |U| = n − 1 ;
//       (S4) les croisements entre actifs ont lieu dans U ;
//       (S5) T(A) = U ⊔ {π(Y)}.
//     Un échec de S1–S5 est compté (attendu : 0).
// Normalisation : (1,0) ∈ A (affinité du temps) ; 0 ∈ V, et 1 ∈ V si n ≥ 2 (affinité des valeurs).
// usage : ./egalite p nmin nmax kmin kmax [nb_exemples]
#include <bits/stdc++.h>
using namespace std;
int P, INV[64];
int md(long long x){ x %= P; return x < 0 ? x + P : x; }
struct L { int w, a; };
int meet(const L& x, const L& y){ if (x.w == y.w) return -1; return md((long long)(y.a - x.a) * INV[md(x.w - y.w)]); }
vector<L> ACT;
map<pair<vector<int>, int>, pair<int,int>> rcache;   // (V, indice de X) -> (rang trouvé ou -1, plafond exploré)

// X est-il libre sur l'ensemble d'actifs S ?
bool freeOn(const vector<int>& V, const L& X, const vector<L>& S){
  uint64_t T = 0, H = 0;
  for (auto& s : S){ for (int v : V) T |= 1ULL << meet({0, v}, s); }
  for (size_t i = 0; i < S.size(); i++) for (size_t j = i + 1; j < S.size(); j++){ int t = meet(S[i], S[j]); if (t >= 0) T |= 1ULL << t; }
  for (int v : V) H |= 1ULL << meet({0, v}, X);
  for (auto& s : S){ int t = meet(s, X); if (t >= 0) H |= 1ULL << t; }
  return (H & ~T) == 0;
}
// rang global : plus petit cardinal d'un ensemble libre, exploré jusqu'à cap (renvoie cap+1 si aucun)
int globalRank(const vector<int>& V, int xi, int cap){
  auto key = make_pair(V, xi);
  auto it = rcache.find(key);
  if (it != rcache.end()){ if (it->second.first >= 0) return it->second.first <= cap ? it->second.first : cap + 1; if (it->second.second >= cap) return cap + 1; }
  const L& X = ACT[xi];
  if (V.empty()){ rcache[key] = {0, cap}; return 0; }
  vector<int> pool; for (int i = 0; i < (int)ACT.size(); i++) if (i != xi) pool.push_back(i);
  for (int s = 1; s <= cap; s++){
    vector<int> id(s); iota(id.begin(), id.end(), 0); int N = pool.size();
    while (true){
      vector<L> S; for (int i : id) S.push_back(ACT[pool[i]]);
      if (freeOn(V, X, S)){ rcache[key] = {s, cap}; return s; }
      int j = s - 1; while (j >= 0 && id[j] == N - s + j) j--; if (j < 0) break; id[j]++; for (int t = j + 1; t < s; t++) id[t] = id[t - 1] + 1;
    }
  }
  rcache[key] = {-1, cap}; return cap + 1;
}

int main(int c, char** v){
  P = atoi(v[1]); int cap = atoi(v[2]);
  for (int x = 1; x < P; x++) for (int y = 1; y < P; y++) if (x * y % P == 1) INV[x] = y;
  for (int w = 1; w < P; w++) for (int a = 0; a < P; a++) ACT.push_back({w, a});
  int xi = 0; // (1,0)
  map<pair<int,int>, long long> dist; // (n, rang) -> nombre de V (non normalisés)
  for (int mask = 0; mask < (1 << P); mask++){
    vector<int> V; for (int i = 0; i < P; i++) if (mask >> i & 1) V.push_back(i);
    int r = globalRank(V, xi, cap); dist[{(int)V.size(), r}]++; }
  printf("p=%d, X=(1,0), tous les V ⊆ F_p ; rang global (cap=%d ; cap+1 signifie > cap)\n", P, cap);
  for (auto& kv : dist) printf("  n=%d rang=%d : %lld ensembles V\n", kv.first.first, kv.first.second, kv.second);
}
