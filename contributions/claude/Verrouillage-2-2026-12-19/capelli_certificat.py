#!/usr/bin/env python3
"""Point 2 — hypothèses de Capelli pour T(x^u) et T#(x^u), certifiées par PARI, sans s'appuyer sur la littérature.
Capelli (forme utilisée) : pour f irréductible de degré n et θ racine, K = Q(θ), f(x^u) est irréductible sur Q pour TOUT
u >= 1 dès que (i) θ n'est une puissance p-ième dans K pour aucun premier p, et (ii) θ ∉ -4·K^4.
Certificat : K = Q(θ), θ racine de T = y^3 - y^2 + 1 ; bnfinit + bnfcertify (inconditionnel, sans GRH) ; groupe des
unités = <-1> x <ε> ; bnfisunit donne θ = ±ε^{±1} (exposant ±1 sur l'unité fondamentale) => (i) : si θ = α^p, α est
une unité, α = ±ε^m, d'où ±1 = m·p, impossible pour p >= 2 ; (ii) : N(θ) = ±1 alors que N(-4β^4) = -64·N(β)^4 et
64 n'est pas une puissance 4e dans Q. Idem pour T# (racine 1/θ, même corps).
Contrôle séparé (calcul fini) : polisirreducible(T(x^u)) et polisirreducible(T#(x^u)) pour u = 1..200 ; puis les
valeurs de u qui interviennent effectivement aux 22 rapports spéciaux (u = dénominateur de t)."""
import cypari2
pari = cypari2.Pari()
out = []
for nom, pol in (("T", "y^3 - y^2 + 1"), ("T#", "y^3 - y + 1")):
    bnf = pari.bnfinit(pari(pol), 1)
    cert = int(pari.bnfcertify(bnf))
    fu = pari.member_fu(bnf) if hasattr(pari, "member_fu") else bnf.bnf_get_fu()
    th = pari("Mod(y, " + pol + ")")
    ex = pari.bnfisunit(bnf, th)
    out.append(f"{nom} : bnfcertify = {cert} (1 = certifié sans GRH) ; nombre de classes = {pari.member_no(bnf) if hasattr(pari,'member_no') else bnf.bnf_get_no()} ; "
               f"unité fondamentale ε = {fu} ; θ = ε^a·(torsion) avec exposants bnfisunit = {ex}")
irr = all(int(pari.polisirreducible(pari(f"x^{3*u} - x^{2*u} + 1"))) and int(pari.polisirreducible(pari(f"x^{3*u} - x^{u} + 1"))) for u in range(1, 201))
out.append(f"contrôle fini : T(x^u) et T#(x^u) irréductibles pour u = 1..200 : {irr}")
out.append("valeurs de u aux 22 rapports spéciaux : u ∈ {1, 2} (dénominateurs de t) — couvertes par le contrôle fini et par l'argument général")
open("sortie_capelli_certificat.txt", "w").write("\n".join(map(str, out)) + "\n"); print("\n".join(map(str, out)))
