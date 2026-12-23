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
  P = atoi(v[1]); int nmin = atoi(v[2]), nmax = atoi(v[3]), kmin = atoi(v[4]), kmax = atoi(v[5]); int NEX = c > 6 ? atoi(v[6]) : 4;
  for (int x = 1; x < P; x++) for (int y = 1; y < P; y++) if (x * y % P == 1) INV[x] = y;
  for (int w = 1; w < P; w++) for (int a = 0; a < P; a++) ACT.push_back({w, a});
  map<string, long long> st; map<string, vector<string>> ex; long long fails = 0, dualFail = 0;
  for (int n = nmin; n <= nmax; n++){
    vector<vector<int>> Vs;
    if (n == 0) Vs = {{}};
    else if (n == 1) Vs = {{0}};
    else { vector<int> idx(n - 2); iota(idx.begin(), idx.end(), 2);
      while (true){ vector<int> V = {0, 1}; for (int x : idx) V.push_back(x); Vs.push_back(V);
        if (n == 2) break; int j = n - 3; while (j >= 0 && idx[j] == P - (n - 2) + j) j--; if (j < 0) break; idx[j]++; for (int t = j + 1; t < n - 2; t++) idx[t] = idx[t - 1] + 1; } }
    for (int k = kmin; k <= kmax; k++) for (auto& V : Vs){
      vector<int> oth; for (int i = 0; i < (int)ACT.size(); i++) if (!(ACT[i].w == 1 && ACT[i].a == 0)) oth.push_back(i);
      int m = k - 1, N = oth.size(); vector<int> id(m); iota(id.begin(), id.end(), 0);
      while (true){
        vector<L> A = {{1, 0}}; vector<int> Aidx = {0}; for (int i : id){ A.push_back(ACT[oth[i]]); Aidx.push_back(oth[i]); }
        int S = 1 << k; vector<uint64_t> Tm(S, 0);
        for (int s = 0; s < S; s++){ uint64_t T = 0;
          for (int i = 0; i < k; i++) if (s >> i & 1){ for (int vv : V) T |= 1ULL << meet({0, vv}, A[i]);
            for (int j = i + 1; j < k; j++) if (s >> j & 1){ int t = meet(A[i], A[j]); if (t >= 0) T |= 1ULL << t; } }
          Tm[s] = T; }
        // témoins par instant, sur A entier
        vector<vector<pair<int,int>>> wit(P);   // (i, j) ; j = -1 - v pour une passive
        for (int i = 0; i < k; i++){ for (int vv : V) wit[meet({0, vv}, A[i])].push_back({i, -1 - vv});
          for (int j = i + 1; j < k; j++){ int t = meet(A[i], A[j]); if (t >= 0) wit[t].push_back({i, j}); } }
        int Tc = __builtin_popcountll(Tm[S - 1]);
        for (int xi = 0; xi < (int)ACT.size(); xi++){
          const L& X = ACT[xi]; bool inA = false; for (int ai : Aidx) if (ai == xi) inA = true; if (inA) continue;
          uint64_t DX = 0; for (int vv : V) DX |= 1ULL << meet({0, vv}, X);
          auto fr = [&](int s){ uint64_t H = DX; for (int i = 0; i < k; i++) if (s >> i & 1){ int t = meet(A[i], X); if (t >= 0) H |= 1ULL << t; } return (H & ~Tm[s]) == 0; };
          if (!fr(S - 1)) continue;
          bool ret = true; for (int i = 0; i < k; i++) if (fr((S - 1) ^ (1 << i))){ ret = false; break; }
          if (!ret) continue;
          bool inc = true; for (int s = 0; s < S - 1; s++) if (fr(s)){ inc = false; break; }
          bool eq = (k == Tc - n + 1);
          if (k > Tc - n + 1) st["VIOLATION borne generale"]++;
          // pins
          int nQ = 0, nU = 0; bool PU = false; vector<int> solo(k, 0); vector<int> soloT(k, -1);
          vector<int> pinOf(P, -2); vector<pair<int,int>> E;   // -2 : hors de T ; -1 : U ; i : solo ; -3 : Q
          for (int t = 0; t < P; t++){ if (wit[t].empty()) continue;
            if (wit[t].size() == 1) PU = true;
            vector<int> who; for (int y = 0; y < k; y++){ bool all = true; for (auto& pr : wit[t]) if (pr.first != y && pr.second != y){ all = false; break; } if (all) who.push_back(y); }
            if (who.empty()){ nU++; pinOf[t] = -1; } else if (who.size() == 1){ solo[who[0]]++; soloT[who[0]] = t; pinOf[t] = who[0]; } else { nQ++; pinOf[t] = -3; E.push_back({who[0], who[1]}); } }
          // côté dual
          set<int> dirs; bool vert = false; vector<pair<int,int>> pts; for (int vv : V) pts.push_back({0, vv}); for (auto& q : A) pts.push_back({q.w, q.a});
          for (size_t i = 0; i < pts.size(); i++) for (size_t j = i + 1; j < pts.size(); j++){
            if (pts[i].first == pts[j].first) vert = true; else dirs.insert(md((long long)(pts[j].second - pts[i].second) * INV[md(pts[j].first - pts[i].first)])); }
          int Dp = dirs.size() + (vert ? 1 : 0);
          if (Tc != (int)dirs.size()) dualFail++;
          string cls = inc ? "INC" : "RET-seul";
          int rg = -1;
          if (eq && inc){ rg = globalRank(V, xi, k - 1); if (rg >= k) cls = "MINglob"; else cls = "INC-nonMINglob"; }
          int tau = 0; { vector<int> par(k); iota(par.begin(), par.end(), 0); function<int(int)> f = [&](int x){ return par[x] == x ? x : par[x] = f(par[x]); };
            for (auto& e : E) par[f(e.first)] = f(e.second);
            map<int, vector<int>> comp; for (int y = 0; y < k; y++) comp[f(y)].push_back(y);
            for (auto& cc : comp){ if (cc.second.size() < 2) continue; int ne = 0; for (auto& e : E) if (f(e.first) == cc.first) ne++;
              bool a2 = true; for (int y : cc.second) if (solo[y]) a2 = false; if (a2 && ne == (int)cc.second.size() - 1) tau++; } }
          string br = (k == 1) ? "|A|=1" : (nQ ? "Q!=0" : (PU ? "Q=0,PU" : "Q=0,sansPU"));
          st[string("supports ") + (inc ? "INC" : "RET-seul") + " (tous, egalite ou non)"]++;
          if (eq){
            string key = "EGALITE n=" + to_string(n) + " |A|=" + to_string(k) + " [" + br + "] tau=" + to_string(tau) + " " + cls + (Tc == P ? " T=F_p" : " T<F_p");
            st[key]++;
            // contrôles géométriques en présence de PU
            if (PU && (int)pts.size() >= 3 && !(Dp == (int)pts.size() && vert)) st["ANOMALIE : egalite+PU sans (|D|=|P| et verticale)"]++;
            // structure prédite en branche B
            if (k >= 2 && nQ == 0){
              bool ok = true; uint64_t Umask = 0; for (int t = 0; t < P; t++) if (pinOf[t] == -1) Umask |= 1ULL << t;
              for (int y = 0; y < k && ok; y++){
                if (solo[y] != 1) ok = false;                                          // S1
                uint64_t Dy = 0; for (int vv : V) Dy |= 1ULL << meet({0, vv}, A[y]);
                if (ok && !(Dy >> soloT[y] & 1)) ok = false;                           // S2
                if (ok && Dy != (Umask | (1ULL << soloT[y]))) ok = false;              // S3
                for (int z = y + 1; z < k && ok; z++){ int t = meet(A[y], A[z]); if (t >= 0 && !(Umask >> t & 1)) ok = false; }   // S4
              }
              uint64_t Pi = 0; for (int y = 0; y < k; y++) if (soloT[y] >= 0) Pi |= 1ULL << soloT[y];
              if (ok && Tm[S - 1] != (Umask | Pi)) ok = false;                         // S5
              if (ok && __builtin_popcountll(Umask) != n - 1) ok = false;
              if (!ok) fails++;
            }
            if ((int)ex[key].size() < NEX){ ostringstream o; o << "V={"; for (int x : V) o << x << " "; o << "} A="; for (auto& q : A) o << "(" << q.w << "," << q.a << ")";
              o << " X=(" << X.w << "," << X.a << ") |T|=" << Tc << " |U|=" << nU << " |Q|=" << nQ << " |D(P)|=" << Dp << (vert ? " vert" : "") << " rg_glob" << (rg >= k ? ">=" : "=") << (rg < 0 ? 0 : min(rg, k)); ex[key].push_back(o.str()); }
          }
        }
        if (m == 0) break; int j = m - 1; while (j >= 0 && id[j] == N - m + j) j--; if (j < 0) break; id[j]++; for (int t = j + 1; t < m; t++) id[t] = id[t - 1] + 1;
      }
    }
  }
  printf("p=%d n=%d..%d |A|=%d..%d\n", P, nmin, nmax, kmin, kmax);
  for (auto& kv : st) printf("  %s : %lld\n", kv.first.c_str(), kv.second);
  printf("  echecs structure branche B (S1-S5, |U|=n-1) : %lld ; echecs |T| = |D(P)|-[vert] : %lld\n", fails, dualFail);
  for (auto& kv : ex){ printf("  -- %s\n", kv.first.c_str()); for (auto& s : kv.second) printf("     %s\n", s.c_str()); }
}
