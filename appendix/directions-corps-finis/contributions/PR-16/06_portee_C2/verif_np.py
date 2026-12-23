# Vérification autonome du « contre-exemple n = p » (ChatGPT) : p = 5, V = F_5, A = {t, 1+t, 2t, 2+3t}, X = 2+t.
import itertools
p=5; V=list(range(p)); inv=[0]+[pow(x,p-2,p) for x in range(1,p)]
A=[(1,0),(1,1),(2,0),(3,2)]; X=(1,2); nom=["Y1=t","Y2=1+t","Y3=2t","Y4=2+3t"]
meet=lambda L1,L2: None if L1[0]==L2[0] else ((L2[1]-L1[1])*inv[(L1[0]-L2[0])%p])%p
def ev(S, avec_passives=True):
    ls=([(f"h{v}",(0,v)) for v in V] if avec_passives else [])+[(nom[i],A[i]) for i in S]; e={}
    for (k1,L1),(k2,L2) in itertools.combinations(ls,2):
        t=meet(L1,L2)
        if t is not None: e.setdefault(t,[]).append((k1,k2))
    return e
Hx=lambda S:{meet((0,v),X) for v in V}|{t for i in S if (t:=meet(A[i],X)) is not None}
full=range(4)
E=ev(full); print("T(A) =",sorted(E))
for t in sorted(E): print(f"  t={t}: {len(E[t])} paires témoins :",E[t])
print("Pins :",{t:[y for y in nom if all(y in pr for pr in E[t])] for t in E})
print("Avec les seules paires actif-actif (erreur supposée) :",{t:v for t,v in sorted(ev(full,False).items())})
for i in full:
    S=[j for j in full if j!=i]
    print(f"retrait de {nom[i]} : T = {sorted(ev(S))}, X libre : {Hx(S)<=set(ev(S))}  (sans passives : T = {sorted(ev(S,False))})")
libres=[S for k in range(5) for S in itertools.combinations(full,k) if Hx(S)<=set(ev(S))]
print("parties sur lesquelles X est libre :",libres)
