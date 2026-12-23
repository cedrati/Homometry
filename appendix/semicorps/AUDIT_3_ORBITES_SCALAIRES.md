# Audit 3 : formule de ChatGPT pour les orbites des semi-corps cycliques (Santonastaso–Zhou)

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026, 19 h 40.

| code | sens |
|---|---|
| [Th] | théorème publié |
| [D-cand] | ma preuve, non auditée |
| [Calc] | calcul |
| [An] | analogie |
| [R] | réfuté |

## Énoncé audité

L'action est F ↦ F_λ(Y) = λ^s F(λ⁻¹Y), pour λ ∈ F_q^×, sur les polynômes unitaires irréductibles de degré s.
- **Stabilisateur :** h(d) = #{0 ≤ j < s : d | (q − 1)(q^j − 1)}, où d est l'ordre d'une racine.
- **Nombre d'orbites :** C(q, s) = (1/(s(q − 1))) · Σ_{d | q^s − 1, ord_d(q) = s} φ(d) · h(d).

## Verdict : correct, élémentaire, très probablement classique

**Preuve, que j'ai refaite [D-cand].**
1. Les racines de F_λ sont les λu. Donc F_λ = F ⇔ λu = u^{q^j} pour un j, c'est-à-dire λ = u^{q^j − 1} ∈ F_q^× ⇔ d | (q − 1)(q^j − 1).
2. L'application j ↦ λ est injective, car les u^{q^j} sont distincts.
3. Les j valides forment un sous-groupe de Z/s : si λ₁ ↔ j₁ et λ₂ ↔ j₂, alors λ₁λ₂u = (λ₁u)^{q^{j₂}} = u^{q^{j₁+j₂}}, puisque λ₁ ∈ F_q est fixé par le Frobenius. D'où h | pgcd(s, q − 1).
4. La formule de C(q, s) est la formule de dénombrement des orbites (Burnside) : Σ_F |Stab(F)| / |G|, avec φ(d)/s polynômes par ordre d.

**[Calc]** (`orbites_scalaires.py`, énumération directe des orbites) : **12 cas sur 12** concordent avec la formule.
- q = 3, 5, 7, 11, 13 et s = 2, 3, 4 ;
- les cinq valeurs annoncées par ChatGPT sont toutes retrouvées ;
- par exemple, pour q = 7 et s = 3 : 108 polynômes de stabilisateur trivial, 4 de stabilisateur d'ordre 3 (les binômes Y³ − c avec c non cube), soit 20 classes.

**Antériorité probable.** Les polynômes irréductibles fixés par la substitution x ↦ ax, c'est-à-dire par diag(a, 1) dans GL₂(F_q), sont caractérisés et comptés par **Garefalakis (2011)**. Le cas est repris par **Reis** (arXiv:1608.03915), et le cas PGL₂ est dû à Stichtenoth–Topuzoğlu. Notre formule en est une **conséquence directe** (stabilisateurs, puis Burnside). Je n'ai lu que le résumé de Reis : la correspondance exacte est à confirmer.

## Ce que la formule ne fait pas

1. **Elle compte les classes, elle ne les prédit pas.** Le contenu non formel reste le théorème de Santonastaso–Zhou : « classes = orbites de F sous F_q^× », pour n > 2. Une fois ce théorème admis, le comptage est un exercice de Burnside.
2. **« Proportion de stabilisateurs triviaux → 1 » :** c'est immédiat. Les polynômes à stabilisateur non trivial ont une racine u avec u^{q^j − 1} ∈ F_q, ce qui impose une structure (de type binôme G(Y^m)). Leur nombre est O(q^{s/2}) contre ~ q^s/s au total.
3. **Paramètres de la famille :** l'identification « classes linéaires = classes d'isotopie quand q = p » et l'absence d'involution réciproque pour n > 2 sont reprises de la note. Je ne les ai **pas** vérifiées dans le texte complet de Santonastaso–Zhou. Il faut aussi vérifier si les autres paramètres de la famille (n, k) interviennent dans le décompte.

## Où est la vraie question

Sur les semi-corps, les deux passages formels sont maintenant compris : la fusion galoisienne (Burnside, audit 2) et le comptage des orbites (Burnside, ici). **Le contenu est entièrement dans les théorèmes de classification K-linéaire** (Nagy–Zhou, théorème 5.4 ; Santonastaso–Zhou).

Pour un apport propre, je recommande de revenir à une question **non formelle et à nous** :
- pourquoi les paires homométriques de 5 points sont-elles **toujours** bloquées dans Z/p, ce qu'Erickson–Jones démontrent combinatoirement ;
- ou la conjecture C⁺ sous INC pour PR-16.

## Fichiers

| fichier | contenu |
|---|---|
| `orbites_scalaires.py` | énumération directe des orbites et comparaison avec la formule |
| `sortie_orbites_scalaires.txt` | sorties |
