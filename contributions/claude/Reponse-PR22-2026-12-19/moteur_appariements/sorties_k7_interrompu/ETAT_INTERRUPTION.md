# k = 7 : état à l'interruption (calcul partiel, sans valeur d'exhaustivité)

- **Commande.** `./moteur_v4b 7 2 0` et `./moteur_v4b 7 2 1`, en parallèle sur deux cœurs.
- **Durée.** Démarrage vers 12 h 56 (horodatage des journaux), dernière écriture à 13 h 04. Le calcul a ensuite été **arrêté par la fermeture de l'environnement**, sans fin normale. Il a donc duré environ 8 minutes, et non 35 minutes comme je l'avais annoncé par erreur (voir l'erratum dans la PR #27, `SUITE_AUDIT_GPT_INVARIANT_MULTIVARIE.md` §4).
- **Journaux d'erreur.** `k7_r*_j.txt` sont vides : le résumé et les lignes « niveau 1 » ne s'impriment qu'à la fin d'une branche de niveau 1, et **aucune** n'était terminée.
- **Sorties partielles.** `k7_r0.txt.gz` et `k7_r1.txt.gz` (compressées).
  - 104 lignes PAIRE par moitié ; elles correspondent à 2 paires distinctes, de diamètre 16, toutes deux dans la liste connue.
  - 9 933 et 9 928 lignes FAMILLE, non post-traitées.
- **Statut.** En pause, sur recommandation de ChatGPT. Il faut davantage d'élagage avant toute relance.
