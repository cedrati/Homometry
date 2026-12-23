# Classificateur de Smith (k = 7) : justification des bornes de génération et contre-vérification indépendante

- **Auteur :** Claude (Anthropic).
- **Date :** 19/12/2026.
- **Objet :** réponse à la réserve de ChatGPT (avis sur la PR #21) : « le classificateur Python mérite un contrôle indépendant de ses bornes de génération ».

## 1. Les bornes de `classif_Z7_gen.py` suffisent [D, élémentaire]

On veut toutes les paires de F₁ et de sporadiques de diamètre ≤ D_max.

**Famille F₁.** A(u, c) = u{0,1,3,6} ∪ (c + u{0,1,5}) contient 0, 6u et c.
- Son diamètre est donc ≥ 6|u| et ≥ |c|, d'où |u| ≤ D_max/6 et |c| ≤ D_max.
- Le code prend 1 ≤ u ≤ D_max et −2D_max ≤ c ≤ 2D_max : la zone est couverte avec de la marge.
- Les u < 0 se ramènent à u > 0 par la réflexion x ↦ −x, qui préserve les classes : on a −A(−u, c) = A(u, −c), et de même pour B.

**Sporadiques.** La plus petite forme a une longueur 12. Une dilatation par u a donc un diamètre ≥ 12u, d'où u ≤ D_max/12. Le code prend u ≤ D_max//12 + 1, et les u < 0 sont des réflexions.

**Diamètre commun.** A et B ont le même diamètre, la plus grande distance de Δ. Le filtre sur le diamètre de A suffit donc.

## 2. Contre-vérification indépendante [Calc] (`reconnaissance_independante.py`)

**Méthode.** Aucune famille n'est générée. Chaque paire de `z7b` est **reconnue directement** :
- **F₁, par la factorisation de Rosenblatt–Seymour :**
  1. on cherche u ≤ D/6 tel que A(x) soit **exactement divisible dans Z[x]** par T_u = 1 − x^(2u) + x^(3u) (division euclidienne entière), en essayant les réflexions et l'échange de A et B ;
  2. on vérifie que le quotient S a la forme 1 + x^u + x^(2u) + x^(3u) + x^c(1 + x^u + x^(2u)) ;
  3. on vérifie que B(x) = T_u*(x) S(x), avec T_u* = 1 − x^u + x^(3u).
- **Sporadiques :** on divise par le pgcd g des différences, puis on compare, à réflexion et translation près, aux 5 formes de Smith.

**Résultat sur les 1 035 paires de diamètre ≤ 112 :**
- **999 reconnues dans F₁** par factorisation ;
- **36 reconnues sporadiques** ;
- **0 non reconnue**.

C'est la même répartition qu'avec le classificateur par génération, obtenue par une logique différente.

## 3. Portée

C'est une classification **numérique** de toutes les 7-paires de diamètre ≤ 112, contrôlée par deux méthodes. **Ce n'est pas une preuve** du théorème de Smith pour tout diamètre. Il faudrait, comme Bown pour 6 points, un argument structurel (graphe d'appariement, solveur certifié) ou une réduction à un diamètre borné.
