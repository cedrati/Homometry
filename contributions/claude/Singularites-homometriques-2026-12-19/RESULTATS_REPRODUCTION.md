# Reproduction en environnement propre

Auteur principal et responsable scientifique : Olivier CEDRATI — exécution : Claude (Anthropic).

- Environnement : venv neuf, Python 3.13.18, sympy 1.14.0 ; gcc 13.3.0 (`gcc -O3`, recompilé dans la copie).
- Commande : `./REPRODUIRE.sh` (parties par défaut : empreintes, compil, enum, audit, branches, classification, tests), exécutée dans une copie temporaire.
- Empreintes (manifeste provisoire) : OK. 16 comparaisons : toutes IDENTIQUE. Tests automatiques : 33/33, 0 échec. **Code de sortie 0.**
- Première exécution : code 1, une seule divergence — `certificats_k8.json` de référence produit par une version antérieure de `branches.py`, avant l'ajout des statistiques par classe. Vérification : seules 5 clés ajoutées (`stat_classes`, bornes, etc.), toutes les clés communes identiques ; référence régénérée, audit sympy inchangé à l'octet ; seconde exécution : code 0. Journal de la seconde exécution : `journal_reproduction_envpropre.txt`.
- Partie optionnelle `enum_long` (cas mixte k = 9, 59 719 680 appariements, ≈ 25 min) : exécutée une fois hors du script (`enum_k9_mixte.json`) et contrôlée par `test_automatiques.py` (concordance avec le moteur des branches) ; non relancée dans l'environnement propre.
