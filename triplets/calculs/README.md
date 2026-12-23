# Calculs et certificats

Ces programmes appuient les notes. Un calcul fini n'est pas une preuve générale.

| Dossier | Contenu |
| --- | --- |
| `certificats/` | Exclusion de m = 2 et m = 3 : générateur, deux certificats et vérificateur |
| `note_anglaise/` | Compléments de la note anglaise ; `run_all.sh` les rejoue |
| `m4_m5/` | Exploration de m = 4 et m = 5, et énumération jusqu'au diamètre 27 |
| `cercle_et_chaines/` | Ensembles sur un cercle (n = 6 à 22) et chaînes binaires |
| `mod9/` | Quadruplets modulo 9, résultat négatif |
| `echelle/` | Contre-exemples polynomiaux au problème d'échelle, et test dans le plan (`plan.py`) |
| `audit_boucles/` | Contrôles des notes 05 et 06 |

## Vérifier les certificats

Dans une copie de `certificats/` :

```bash
gunzip arbre_m3.json.gz
python3 verifie.py
```

Rejoué avant dépôt, en environ 2 secondes : les certificats m = 2 et m = 3 sont acceptés. Le cas m = 3 comprend 7 560 systèmes en 219 classes ; le premier certificat a 2 141 nœuds, le second 88 626. `falsifie.py` contrôle que des certificats abîmés sont rejetés.

Deux scripts de travail, `temoins.py` et `seuil.py`, cités dans des échanges antérieurs, ne sont pas joints.
