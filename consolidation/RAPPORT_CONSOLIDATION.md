# Rapport de consolidation (PR #27, #37–#39, #42–#44)

```text
Auteur principal et responsable scientifique : Olivier CEDRATI
Co-auteurs IA / co-contributeurs IA : ChatGPT (OpenAI) ; Claude (Anthropic)
Rôles : Olivier CEDRATI — direction et arbitrage ; ChatGPT — programme de consolidation, PR #37 et audits croisés ;
        Claude — rédaction de la consolidation, calculs de contrôle (Singular, certificats, vérificateur autonome)
Date : 2026-12-19 — branche claude/consolidation-homometrie-2026-12-19 — PR brouillon unique
Aucune nouvelle piste mathématique ; aucune PR source modifiée ; aucune fusion.
```

## Livrables

| Fichier | Contenu |
|---|---|
| `NOTE_CONSOLIDATION_HOMOMETRIE.md` | Texte scientifique autonome (Mission 1). |
| `GRAPHE_DEPENDANCES.md` | Nœuds, hypothèses, dépendances, chaînes critiques. |
| `AUDIT_MOTEURS.md` | Indépendance réelle des moteurs, limites, statut des certificats (Mission 4). |
| `CE_QUI_POURRAIT_ETRE_FAUX.md` | Objections sérieuses et tentatives de réfutation. |
| `QUESTIONS_RELECTURE_EXTERIEURE.md` | Questions et références pour un spécialiste. |
| `EMPREINTES_SHA256.txt`, `VERIFICATION_SHA256.txt`, `REPRODUIRE.sh`, `RESULTATS_REPRODUCTION.md` | Intégrité et reproduction. |

## Résultats nouveaux de cette consolidation (contrôles, pas de nouvelles pistes)

**Mission 2A — Composantes immergées** (Singular, primdecGTZ et primdecSY).

- 44 cas réduits : aucune composante immergée.
- 46 cas non réduits : 25 ont exactement un premier immergé, égal dans les **25 cas** à l'idéal de T₃ = ⟨1_A, 1_B, (A,B)⟩ ; 21 n'en ont aucun.
- **Corrige la PR #44 (§3)**, qui affirmait l'absence de composantes immergées.

**Mission 2B — Nilpotence.**

- Pour les 6 cas où dim J₁ > 1, Sym²(J₁) → S₂/I₂ est de rang 0.
- L'exposant par générateur, l'exposant maximal (y compris un élément générique) et l'indice du nilradical (Singular) coïncident : 2 dans 45 cas, 3 dans 1 cas.

**Mission 2C — I = I_{≤2}.**

- 754 certificats rationnels explicites (29 730 termes, `certificats_quadratiques.json.gz`).
- Vérificateur autonome (bibliothèque standard, contrôle de complétude) : 754/754.
- Singular : égalité des idéaux 90/90.
- Les égalités des radicaux et des lieux de zéros en découlent.

**Mission 2D — Théorème R.**

- Étapes et hypothèses explicitées : note §6, et objections au §3 de CE_QUI_POURRAIT_ETRE_FAUX.
- Généralisation restreinte aux **actions linéaires de groupes finis** ; le homomorphic sensing général n'est pas couvert.
- Contrôle-jouet Singular en ordre local : égalité pour d = (1,1,2) ; d = (1,1,1,2) et (1,1,2,2) non aboutis en 40 minutes.

**Mission 3.1 — Murs et valeurs critiques.** Bijection explicite avec témoins (`resultats_bijection_murs.json`). L'égalité est **tautologique** : mêmes équations, formes de B = formes de A au signe près.

**Mission 3.2 — Transition k = 7 → k = 8.**

- Aucun invariant simple ne sépare lisses et singulières.
- Corrélation sur les corpus : multiplicité maximale ≤ 3 ⇒ lisse (1174/1174), et singulier ⇒ multiplicité ≥ 4 (90/90). Statut **[Conj]** au mieux.

**Mission 3.3 — Mécanisme de I = I_{≤2}.**

- Lemme N [D] : m_eff ≤ 2 ⇒ la classe ne contribue que sa quadrique.
- Il explique 44 cas sur 90. Les 46 autres sont **non expliqués** (certifiés mais expérimentaux).

**Mission 4 — Moteurs.**

- Dépendances communes identifiées : même auteur, code partagé, base de T, énumération des corpus.
- Singular est le seul moteur réellement indépendant pour l'algèbre ; il recoupe tout sur 90/90.
- Le moteur C est un contrôle modulo p, non un certificat rationnel.

## Résultats négatifs mis en évidence (non masqués)

1. Affirmation « aucune composante immergée » de la PR #44 : **fausse** (25 cas).
2. « Convergence » des 35 murs : **par construction**.
3. Mécanisme de I = I_{≤2} : **inconnu** pour 46 cas sur 90.
4. Transition k = 7 → 8 : **aucune explication démontrée**.
5. Contrôle-jouet du Théorème R : seul N = 3 abouti ; les cas N = 4 ont dépassé 40 minutes.

## Avertissement

Une reproduction en environnement propre établit la **reproductibilité** des calculs, non leur **justesse mathématique**. Aucun énoncé [D] n'a été relu par un humain.
