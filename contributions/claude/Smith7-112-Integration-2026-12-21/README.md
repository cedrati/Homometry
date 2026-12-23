# Intégration sélective — classification des 7-paires de Z jusqu'au diamètre 112

Cette branche reprend uniquement les pièces justificatives utiles du volet « Smith à 7 points » de la PR #21. Elle est créée directement depuis `main`, sans importer la branche agrégatrice #20 ni ses copies historiques.

## Données canoniques réutilisées

Le corpus brut de 1 035 paires n'est pas recopié : il existe déjà dans
`Dossiers/HOMOMETRIE/Consolidation-2026-12-19/deps/z7b_6_112.txt`
(blob SHA `1d98df97b15d9def5ffd378bdbcd6a3f0dcc2b430d54121340fcc69d75a4cb46`).

Contrôle de duplication effectué sur les lignes normalisées :
- corpus de `main` : 1 035 lignes ;
- concaténation PR #21 (`z7b_6_64.txt` + `z7b_65_112.txt`) : 1 035 lignes ;
- intersection : 1 035 ;
- lignes propres à l'un ou l'autre : 0.

Aucun énumérateur ni classificateur n'a été relancé pour cette intégration.

## Pièces reprises

- `BORNES_ET_CONTRE_VERIFICATION.md` : justification des bornes et description de la contre-vérification.
- `classif_Z7_gen.py` : classificateur par génération des familles F₁ et sporadiques.
- `reconnaissance_independante.py` : reconnaissance directe par factorisation / PGCD, sans génération des familles.
- `sortie_classif_Z7_112.txt` : résultat enregistré, 1 035 paires, 999 F₁, 36 sporadiques, 0 autre.
- `sortie_reconnaissance_independante.txt` : résultat de la seconde méthode, même répartition.
- `z7b_65_112.log` : journal de l'énumération déjà effectuée pour les diamètres 65 à 112.

Les scripts attendent un fichier d'entrée en argument. Pour les rejouer volontairement, utiliser le corpus canonique ci-dessus ; cela n'est pas requis pour cette intégration.

## Statut mathématique

- Résultat : **calcul exhaustif fini** pour les ensembles de 7 points de diamètre au plus 112, selon le périmètre du programme conservé.
- Contre-vérification : deux classificateurs distincts donnent la même répartition sur le même corpus.
- Ce résultat ne démontre pas la classification de Smith pour tout diamètre.
- La sortie indique aucune fibre à trois orbites ou plus dans le corpus ; elle ne permet pas de généraliser cette absence.
- La référence de Rosenblatt–Seymour est déjà indexée dans le registre sous BIB-0001. La classification de Smith citée dans le dossier devra être reliée à une source primaire précisément identifiée avant toute affirmation bibliographique plus forte.

## Provenance

Source : branche `claude/suite-certification-2026-12-19`, PR #21.
Aucun fichier source de `main` n'est modifié ou remplacé.
