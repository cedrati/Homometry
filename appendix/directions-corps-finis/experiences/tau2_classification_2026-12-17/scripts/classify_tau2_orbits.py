"""Classify the 80 p=11, n=1, |A|=4, tau=2 cases.

Input: ../p11_exhaustive_output.txt, produced by pr16_p11_exhaustive.cpp.
Equivalence group: (t,x) -> (alpha*t+beta, gamma*x), alpha,gamma in F_11^*, beta in F_11.
After choosing one active line (w_b,a_b) as the distinguished line and renormalizing it to x=t,
all remaining lines (w,a) and X transform to
    (w/w_b, gamma*(a-(w/w_b)*a_b)).
The script enumerates b and gamma; alpha,beta are fixed by the normalization.
"""
P = 11

def parse(path):
    out = []
    with open(path) as f:
        for line in f:
            if not line.startswith("TAU2 "):
                continue
            z = line.split()
            M = []
            for token in z[1:]:
                if token == "X":
                    break
                M.append(tuple(map(int, token.split(","))))
            X = tuple(map(int, z[z.index("X") + 1].split(",")))
            out.append((tuple(sorted(M)), X))
    return out

def transform(config, base_index, gamma):
    M, X = config
    wb, ab = M[base_index]
    inv_wb = pow(wb, -1, P)
    def tr(line):
        w, a = line
        wn = (w * inv_wb) % P
        an = (gamma * (a - wn * ab)) % P
        return (wn, an)
    M2 = tuple(sorted([tr(line) for i, line in enumerate(M) if i != base_index] + [(1, 0)]))
    return M2, tr(X)

rows = parse("/mnt/data/pr16_archive2/p11_exhaustive_output.txt")
rowset = set(rows)
unseen = set(rowset)
orbits = []
while unseen:
    seed = min(unseen)
    orbit = set()
    stack = [seed]
    while stack:
        q = stack.pop()
        if q in orbit:
            continue
        orbit.add(q)
        for b in range(4):
            for gamma in range(1, P):
                z = transform(q, b, gamma)
                if z in rowset and z not in orbit:
                    stack.append(z)
    orbits.append((seed, orbit))
    unseen -= orbit

print(f"cases={len(rows)} distinct={len(rowset)} orbits={len(orbits)} sizes={[len(o) for _,o in orbits]}")
for i, (seed, orbit) in enumerate(sorted(orbits, key=lambda x: x[0]), 1):
    print(f"orbit_{i}_representative={seed}")