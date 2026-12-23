# Fichiers Lean

Lean 4.37.0, Mathlib `b19a33db`. Compilation locale : statut `LEAN_VERIFIE` pour les énoncés exacts ci-dessous. Fichiers déposés comparés aux fichiers compilés le 23 décembre 2026 : identiques.

Aucun `sorry`, aucun `native_decide`. Axiomes affichés par `#print axioms` : `propext`, `Classical.choice`, `Quot.sound`.

## Ordre de compilation

`gunzip -k trois.json.gz`, puis placer `trois.json` à côté des fichiers :

1. `Factorisation`, `SeptTriplets` (indépendants)
2. `Trois0`, `Trois1`, `Trois2`, `Trois3`, `Trois`
3. `TroisTriplets`, `Parite`, `Quatre`

`Trois2` contrôle le certificat du cas m = 3 dans le noyau : environ 17 minutes. Prévoir une limite mémoire (`lean -M`).

| Fichier | Énoncés principaux |
| --- | --- |
| `Factorisation` | `Factorisation.ecart`, `memes_triplets` : algèbre seulement ; le lien avec les ensembles est écrit à la main |
| `SeptTriplets` | `SeptTriplets.homometrique`, `triplets_eq`, `sept_triplets` |
| `TroisTriplets` | `TroisTriplets.un`, `deux` |
| `Trois` | `Trois.trois_impossible` |
| `Quatre` | `Trois.au_moins_quatre`, `Trois.parite_h` |

```lean
theorem au_moins_quatre (A B : Finset ℤ)
    (hn : A.card = B.card) (hd : distances A = distances B) :
    triplets A = triplets B ∨ 4 ≤ (triplets A - triplets B).card
```

## Dossier `autres/`

Ces fichiers accompagnent les notes 09 à 15 et ont été recompilés un par un avant dépôt. Chacun a une portée limitée :

| Fichier | Portée |
| --- | --- |
| `BlocPlein`, `Bords`, `Lecture` | bloc plein, classification et lecture d'un bord |
| `Echange` | étape 4 seulement de la note 09 |
| `Etape3` | étape 3 seulement de la note 12 |
| `ThR` | unicité de la factorisation en blocs, pas tout le Théorème R |
| `Miroirs` | étapes algébriques de la note 15 |
| `LemmeN` | assemblage ; la borne `X.card ≤ 2` est une **hypothèse, fausse en général** |
