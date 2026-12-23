# Statut de validation

- 6 fichiers historiques copiés sans modification depuis la PR #21.
- Contrôle documentaire des nombres de lignes : 1 482 pour p=193 et 1 514 pour p=197 ; concordance avec le journal archivé.
- Aucun calcul C, post-traitement Python ou balayage n'a été relancé.
- Le code C a été relu statiquement ; pas de recompilation.
- Les sorties de relèvement ne sont pas indépendamment reproductibles depuis le dépôt, car `post_k.py` et `releve_exact.py` sont absents.
- p=191 est explicitement incomplet ; p=199 n'a pas de sortie dans ce lot.
- Aucun fichier Lean n'est ajouté ou modifié. CI générale volontairement sautée ([skip ci]) pour ne pas déclencher des campagnes lourdes sans rapport avec ce lot ; ce n'est pas un succès de CI.
