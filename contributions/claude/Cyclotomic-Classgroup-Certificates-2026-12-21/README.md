# Certificats PARI de groupes de classes cyclotomiques

Intégration sélective du volet « certification sans GRH » de la PR #21. Cette branche part de `main` et n'importe pas les dossiers historiques de la PR #20.

## Résultats effectivement archivés

Les sorties de `bnfcertify` enregistrées indiquent :
- (p=5,7,11,13,17,19) : nombre de classes (h=1), groupe trivial, `bnfcertify=1) ;
- (p=23) : (h=3), structure cyclique (mathbb Z/3mathbb Z), `bnfcertify=1).

Les scripts et sorties sont copiés à l'identique depuis la branche source. **Aucun calcul PARI n'a été relancé pendant cette intégration.**

## Portée et limites

- `bnfcertify=1` est le résultat de certification enregistré par PARI pour les calculs indiqués.
- La référence Miller 2015 (BIB-0008) établit (h_p^+=1) pour les premiers (p\leq151), sans GRH. Elle ne donne pas, à elle seule, la structure du groupe de classes du corps cyclotomique complet.
- Les affirmations sur (p=29) et (p=31) sont volontairement exclues des résultats certifiés ici : la sortie correspondante n'est pas présente dans ces pièces et le rapport source signalait que les certifications étaient encore en cours.
- Ces résultats finis ne constituent pas une classification générale des groupes de classes cyclotomiques.

## Provenance

Source : branche `claude/suite-certification-2026-12-19`, PR #21.
Référence pertinente : `BIB-0008` dans `BIBLIOGRAPHIE/REGISTRE_NORMALISE.md`.
