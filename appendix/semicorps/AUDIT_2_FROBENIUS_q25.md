# Audit 2 : la note de ChatGPT sur l'identité de Frobenius (q = 25)

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026, 19 h 30.

| code | sens |
|---|---|
| [D-cand] | ma preuve, non auditée |
| [Calc] | calcul |
| [An] | analogie |
| [R] | réfuté |

## 1. L'identité est correcte [D-cand, une ligne]

Cadre : K = F₂₅, F = F_{25⁵}, γ(z) = z⁵.
- γ est un automorphisme du corps F, et il commute avec σ = Frob^{2s}.
- w est une racine primitive 6ᵉ de l'unité, donc γ(w) = w⁵ = w⁻¹.
- En appliquant γ terme à terme, on obtient **γ(x ⋆_w y) = γ(x) ⋆_{w⁻¹} γ(y)**.

**[Calc]** (`nagy_zhou_q25.py`, F_{5^10} construit avec un test d'irréductibilité de Rabin) :
- l'identité vaut pour 300 couples aléatoires sur 300, pour s = 1 et pour s = 2 ;
- **test de mutation** : avec w au lieu de w⁻¹ à droite, l'identité ne vaut pour aucun couple (0 sur 300).

**Non-singularité de P_{w,s} pour q = 25, par échantillonnage :** 0 application L_y singulière sur 300 y aléatoires. C'est un **échantillon**, pas une vérification exhaustive : il y a 9,7 M éléments.

## 2. Mais ce n'est pas un résultat nouveau

- L'identité est **exactement le premier cas du théorème 5.4** de Nagy–Zhou : t = s, v = w^{p^h} avec h = 1, et A = B = C = x^{p}.
- C'est une **re-dérivation**, correcte et utile comme certificat, **d'un cas particulier du préprint**.
- La conclusion « P_{w,s} ∼ P_{w,−s} par isotopie semi-linéaire, d'où φ(5)/2 = 2 classes » **coïncide** avec le corollaire 5.5. Elle est aussi déjà dans notre audit 1 (§2.1).

## 3. Ce que je conteste dans la note

1. **« La connexion avec PR-16 devient une vraie piste » : [R] en l'état.**
   - PR-16 vit sur **F_p premier** : le groupe de Galois de F_p agit trivialement, et il n'y a pas de Frobenius non trivial sur les paramètres.
   - Les « conjugaisons » rencontrées dans PR-16 sont des **dualités** points ↔ droites, pas des actions galoisiennes.
   - Même sur GF(q), un automorphisme de corps transporte une configuration en une configuration de **même profil** : |D|, les N_y et les multiplicités sont des invariants galoisiens.
   - L'action de Galois ne crée donc **aucune collision** de profils dans PR-16.
2. **L'objet 𝓕(x) = orbite / identifications galoisiennes n'est pas nouveau.** C'est l'orbite sous le produit semi-direct (symétries ⋊ Galois), c'est-à-dire la classification **semi-linéaire** (ΓL au lieu de GL), standard pour les semi-corps.
3. **Le « petit théorème abstrait » annoncé est le lemme de Burnside.**
   - Les classes semi-linéaires sont les orbites de Gal(K/F_p) sur les classes K-linéaires. Leur nombre se lit sur l'action de Frobenius sur les paramètres.
   - Ici, Frob agit sur {w, w⁻¹} par inversion ssi p ≡ 2 (mod 3), d'où φ(n) ou φ(n)/2 classes.
   - **Le contenu mathématique réel est dans la classification K-linéaire** (théorème 5.4), non dans le passage à Galois.
4. **« Peut-on prédire la variation des fibres à partir de l'action galoisienne sur les paramètres ? »**
   - **Oui, mais seulement le passage K-linéaire → semi-linéaire**, par Burnside.
   - La **fusion** des classes est prévisible ; leur **nombre K-linéaire** ne l'est pas. Il exige le théorème de classification, c'est-à-dire la connaissance de **tous** les isotopismes.
   - C'est la même frontière que dans notre homométrie : la strate rationnelle (Galois, unités spectrales) est formelle, et la strate entière (groupe de classes) porte le contenu.

## 4. Ce qui est sain

- La distinction « identité démontrée » / « classification du préprint non redémontrée » est **juste et bien tenue** dans la note.
- La remarque sur l'ordre de γ est exacte : γ est d'ordre 10 sur F, et seule sa restriction à K est d'ordre 2.

## Fichiers

| fichier | contenu |
|---|---|
| `nagy_zhou_q25.py` | vérification de l'identité de Frobenius pour q = 25, avec test de mutation |
| `sortie_q25.txt` | sorties |
