# Audit de la note de ChatGPT « orbites de Knuth à deux classes » (famille P_{w,s} de Nagy–Zhou)

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026.
- **Branche :** `claude/audit-semicorps-knuth`, partie de `main`. Aucun fichier existant n'est modifié.

| code | sens |
|---|---|
| [Th-préprint] | énoncé d'un préprint non encore vérifié par la communauté |
| [D-cand] | ma preuve, non auditée |
| [Calc] | calcul |
| [R] | réfuté |

**Source :** Nagy–Zhou, *Semifields in prime dimensions and counterexamples to Kaplansky's conjecture*, arXiv:2609.32651. Lue pour les définitions (23), l'égalité (31), le corollaire 3.4, le théorème 5.4 et le **corollaire** 5.5 (et non théorème 5.5).

## 1. Ce qui est juste dans la note

| affirmation | verdict |
|---|---|
| Le tenseur de trace est invariant par les permutations cycliques, T_w(X, Y, Z) = T_w(Y, Z, X) | conforme à (31) ; **[Calc]** 200 triplets sur 200 pour q = 7 et 13, n = 5 |
| L'orbite de Knuth de P_{w,s} se réduit à {P_{w,s}, P_{w⁻¹,s}} = {P_{w,s}, P_{w,−s}} | conforme au corollaire 3.4 [Th-préprint] |
| w = 3, w⁻¹ = 5 dans F₇ | exact : 3² − 3 + 1 = 7 ≡ 0, et 3 · 5 ≡ 1 |
| Formule orbite-stabilisateur \|𝒦(T)\| = 6/\|Stab_K(T)\| | exacte, puisque S₃ agit sur les classes d'isotopie : T ∼ U ⇒ T^π ∼ U^π |
| P_{w,s} est un semi-corps (L_y inversible pour tout y ≠ 0) | **[Calc] vérifié indépendamment** pour q = 7 (s = 1, 2) et q = 13 (s = 1), n = 5 : 0 singularité sur 16 806 et 371 292 éléments. **Test de mutation** : avec w = 2, qui n'est pas racine, on trouve 2 700 éléments singuliers, donc le test n'est pas vacuitaire. |

## 2. Ce qui est à corriger

1. **[R] « |𝒦(T)| = 2 et Stab_K = A₃ dans notre famille » est vrai seulement pour p ≡ 1 (mod 3).**
   - Par le théorème 5.4, une isotopie entre P_{w,s} et P_{w,−s} exige w = w^{−p^h} pour un h, c'est-à-dire w^{p^h + 1} = 1.
   - Or w est une **racine primitive 6ᵉ de l'unité** (w² − w + 1 = 0 entraîne w³ = −1). La condition équivaut donc à p^h ≡ −1 (mod 6).
   - C'est possible **ssi p ≡ 2 (mod 3)** et h est impair.
   - Dans ce cas, **le Frobenius identifie les deux membres de l'orbite** : Stab_K = S₃, et l'orbite de Knuth a **une seule** classe. C'est cohérent avec le corollaire 5.5 : φ(n) classes si p ≡ 1 (mod 3), et φ(n)/2 si p ≡ 2 (mod 3). [D-cand, d'après le théorème 5.4]
   - **La « réduction par deux » n'est donc pas une loi de la famille : elle dépend de l'arithmétique de p modulo 3.**
2. **Le tableau « dimensions 5, 7, 11 → 4, 6, 10 classes » suppose p ≡ 1 (mod 3) et gcd(n, 6) = 1.** Il faut le préciser. Pour p ≡ 2 (mod 3), on obtient 2, 3 et 5.
3. **Confusion d'indices.** s parcourt les unités **modulo n** (la dimension), et non modulo q. L'exemple « s ∈ {1, …, 6} » n'est correct que parce que n = 7 = q dans l'exemple choisi.
4. **κ(T) = (|Stab_K|, |𝒦|) est redondant.** Le second terme est 6 divisé par le premier. L'invariant ne contient qu'**un** nombre, et il ne peut valoir que 1, 2, 3 ou 6.
5. **« Réduction exacte, pas une conjecture » :** c'est exact *dans le préprint*. Celui-ci revendique un contre-exemple à la conjecture de Kaplansky (1975), et **n'a pas encore été vérifié par la communauté**. Notre contrôle numérique ne porte que sur la non-singularité et la symétrie cyclique, pas sur les théorèmes d'isotopie.

## 3. Ce que cela suggère : le lien avec la piste « fibres »

**[An], précis.**
- L'identification supplémentaire pour p ≡ 2 (mod 3) passe par une isotopie **semi-linéaire**, c'est-à-dire par un Frobenius qui **inverse** w. Le corollaire 5.5 distingue explicitement les classes **K-linéaires** (φ(n)) des classes d'isotopie (φ(n) ou φ(n)/2).
- C'est le même phénomène que dans l'homométrie dans Z/p (PR #16) : une **conjugaison galoisienne**, là-bas complexe et ici le Frobenius sur μ₆, réalise ou non une identification **selon l'arithmétique du nombre premier**.
- Dans les deux cas, la question « pourquoi telle symétrie devient-elle une identification ? » a pour réponse : **parce que l'action de Galois sur les paramètres (w, ou les idéaux) le permet**.

**Question précise et testable,** qui reformule la dernière question de la note :
> Dans les familles de semi-corps à paramètres dans des racines de l'unité, le stabilisateur de Knuth est-il toujours déterminé par l'image de ⟨p⟩ dans (Z/m)^×, où m est l'ordre du paramètre ?

**Test :** les familles de Santonastaso–Zhou (arXiv:2607.19172), où l'équivalence est décrite par des orbites sous F_q^× et Gal(F_q/F_p).

## Fichiers

| fichier | contenu |
|---|---|
| `nagy_zhou_check.py` | vérification de la non-singularité et de la symétrie cyclique |
| `sortie_nagy_zhou_check.txt` | sorties, y compris le test de mutation |

## Sources

- [Nagy–Zhou, arXiv:2609.32651](https://arxiv.org/pdf/2609.32651)
- [Santonastaso–Zhou, arXiv:2607.19172](https://arxiv.org/html/2607.19172)
