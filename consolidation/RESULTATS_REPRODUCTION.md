# Reproduction en environnement propre

Auteur principal et responsable scientifique : Olivier CEDRATI — exécution : Claude (Anthropic).

**Environnement.** venv neuf avec Python 3.13.18, sympy 1.14.0, python-flint 0.9.0 et passagemath-singular 10.8.17 (Singular 4.4.1, « 44105 »). La commande `./REPRODUIRE.sh` (parties par défaut) s'exécute dans une copie temporaire.

## Historique complet des essais (rien de masqué)

**Essai 1 : code 1** (`journal_reproduction_essai1_echec.txt`). Trois causes :

- les 90 scripts Singular de référence avaient reçu, *après* leur génération, un ajout (primdecSY et dimensions des premiers associés) qui ne figurait pas dans `singular_export.py`. Correction : le générateur produit désormais exactement ces scripts (vérifié : 0 différence sur 90) ;
- `resultats_nilpotence.json` de référence avait été produit avant l'intégration du cas long ; il indiquait « None » au lieu de 3. Correction : référence régénérée, `nilpotence.py` lit le résultat dédié du cas long ;
- la passe Singular n'était pas déterministe : le cas long (k10_0_1_2_3_5_7_8_9_11_14) dépassait ou non le délai de 300 s selon la charge de la machine. Correction : ce cas est exclu de la passe par défaut et n'est traité que dans la partie optionnelle `singular_long`.

**Essai 2** : interrompu volontairement après le diagnostic de non-déterminisme.

**Essai 3 : code 0** (`journal_reproduction_envpropre.txt`) :

- empreintes OK ;
- 90 scripts Singular identiques ;
- 10 comparaisons, toutes IDENTIQUE : `cas_90.json`, `resultats_singular.json`, immergés, nilpotence, certificats, vérificateur, mécanisme, bijection, transition, jouet ;
- tests automatiques : 0 échec.

## Non relancé dans l'environnement propre

- Le cas long, exécuté une fois séparément avec un délai de 3000 s : partie GTZ (`sortie_singular_cas_long.txt`) et contrôle T₃ (`sortie_T3_cas_long.txt`). Son primdecSY n'a pas été terminé : le processus a été arrêté après environ 20 minutes.
- Les contrôles-jouets N = 4 : non aboutis en 40 minutes chacun (`journal_jouet_1_1_1_2.txt`, `journal_jouet_1_1_2_2.txt`).

## Rappel

Une reproduction établit la reproductibilité des calculs, non leur justesse mathématique.
