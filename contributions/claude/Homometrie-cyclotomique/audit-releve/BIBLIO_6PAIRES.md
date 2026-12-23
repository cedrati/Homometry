# Vérification bibliographique : 6-paires homométriques non relevables dans Z/p

- **Auteur :** Claude (Anthropic).
- **Date :** 18/12/2026.
- **Objet :** compléter le §5 de `AUDIT_RELEVEMENT.md`.
- **Revendication :** aucune nouveauté n'est revendiquée.

## 1. Confirmation indépendante de nos énumérations

**Source.** Jedrzejewski et Johnson, *The Structure of Z-related Sets* (arXiv:1304.6608, 2013). Ils énumèrent par ordinateur les ensembles Z-reliés de Z_N, c'est-à-dire homométriques au sens de la théorie musicale, pour N = 8, 10 et 12 à 24. N = 11 et N ≥ 25 sont absents de leur table.

**Leurs comptages pour 6 points**, en nombre de vecteurs d'intervalles portant une homométrie non triviale :
- N = 17 : 16 ;
- N = 19 : 21 ;
- N = 23 : 33.

**Comparaison.** Ces valeurs coïncident **exactement** avec nos nombres de fibres non triviales (16, 21, 33), obtenus par un code indépendant : `cycliques_k6.py` et `balayage_k6.c`.

**Conclusion [Calc confirmé par la littérature].** Notre énumération est correcte pour ces N. Les paires homométriques elles-mêmes sont **connues** depuis 2013, au moins pour N ≤ 24.

## 2. Ce que la littérature consultée ne contient pas

**Jedrzejewski–Johnson** ne séparent pas les paires de N premier selon qu'elles proviennent ou non d'une paire homométrique de Z :
- ils ne donnent aucune liste explicite de 6-paires pour N = 17, 19 ou 23 ;
- ils ne discutent pas l'homométrie dans Z.

**Bendory, Edidin et Mickelin**, *The beltway problem over orthogonal groups* (arXiv:2402.03787), rappellent le résultat connu sur la droite. Quand toutes les distances sont distinctes, elles déterminent l'ensemble à translation et réflexion près, sauf pour k = 6 dans un sous-espace explicite de dimension 2 : c'est la famille de Bloom et Piccard. C'est la source de nos « ombres de Z ».

**Erickson–Jones** (arXiv:2412.08997) :
- ils mentionnent que, pour k ≥ 6, certaines classes de Z_n sont des « ombres » de Z ;
- k = 6 est leur problème ouvert 5.2 ;
- ils ne donnent pas de liste des classes non relevables.

**Bilu–Lev–Ruzsa (1998), rectification.** Ce résultat explique **pourquoi** tout se relève pour p grand. Il ne dit pas **quels** petits p font exception.

## 3. Sources non consultées (texte intégral inaccessible)

- J. Goyette, *The Z-Relation in Theory and Practice*, thèse, University of Rochester, 2012. **C'est la source la plus susceptible de traiter la question.**
- Mandereau, Ghisi, Amiot, Andreatta, Agon :
  - *Z-relation and homometry in musical distributions*, J. Math. Music 5(2), 2011 ;
  - *Discrete phase retrieval in musical structures*, J. Math. Music 5(2), 2011.
- Lemke, Skiena, Smith, *Reconstructing sets from interpoint distances*, 2003 (sur le beltway).
- Konyagin–Lev, *Combinatorics and linear algebra of Freiman's isomorphism*, Mathematika, 2000 (déjà signalé au §5 de l'audit).

## 4. Bilan

| énoncé | statut bibliographique |
|---|---|
| existence et nombre des 6-paires homométriques dans Z_17, Z_19, Z_23 | **connu** (Jedrzejewski–Johnson 2013) ; nos comptages concordent |
| relèvement dans Z pour p grand (p ≥ 4^k) | **classique** (rectification, Bilu–Lev–Ruzsa 1998) |
| borne affinée p ≤ 324 et critère exact de Smith | variantes probablement de routine ; non trouvées telles quelles |
| **liste complète des p premiers à 6-paires non relevables : {17, 19, 23, 31}** | **non trouvée dans la littérature consultée, donc peut-être nouvelle.** Non revendiquée avant lecture de Goyette (2012) et des articles de Mandereau et al. |

## 5. Prochaine étape suggérée

Obtenir la thèse de Goyette, qui est peut-être disponible auprès de l'université de Rochester, ainsi que les deux articles de J. Math. Music.

Comparer aussi, pour N = 31 :
- notre décompte (61 fibres non triviales dont une à 5 orbites, soit 70 paires d'orbites) ;
- avec toute table publiée qui irait au-delà de N = 24.

## 6. Complément (18/12, 14 h 50) : sources lues ensuite

**Mandereau, Ghisi, Amiot, Andreatta, Agon, *Z-relation and homometry in musical distributions* (J. Math. Music, 2011)**, lu via la copie de l'université de Strasbourg (bibliothèque math-musique). Ce que dit le §6 :
- **Corollaire 6.2.** L'homométrie passe au quotient : une paire homométrique de Z se projette en une paire homométrique de Z_n.
- **Exemple 6.3.** La paire A = {0, 1, 2, 6, 8, 11}, B = {0, 1, 6, 7, 9, 11} est homométrique dans Z, et ses projections le restent pour tout n > 2.
- **Exemple 6.4.** Il existe un seuil n₀ au-delà duquel la non-trivialité est préservée ; n₀ = 2·(max A − min A) convient toujours.
- **Réciproque fausse.** L'article donne le contre-exemple {0, 1, 2, 5} et {3, 4, 6, 7} dans Z_8 : homométriques modulo 8 mais non relevables dans Z.
- **Lecture.** La direction Z → Z_n (nos « ombres ») est donc **connue**. Le phénomène de non-relevabilité est **connu et exhibé**, mais seulement pour n = 8, qui est composé.
- **Ce qui n'y figure pas :** aucune caractérisation des n, ni des p premiers, admettant des paires non relevables.

**Mandereau et al., *Discrete phase retrieval in musical structures* (2011)**, lu via la copie CORE :
- le §2.4.2 reprend la projection Z → Z_n ;
- la proposition 4.5 porte sur le 3-deck pour p premier ;
- la table de la proposition 4.8 donne R(n) pour n ≤ 37 ;
- **aucune paire explicite de 6 points pour p = 17, 19, 23 ou 31, et rien sur la non-relevabilité pour p premier.**

**Sources secondaires repérées :**
- Joksimović, *Reconstructibility of Pitch Class Graphs and the Z-relation* (arXiv:2605.22948, 2026). Théorème d'échelle : une paire de Z_m se propage à Z_{dm}. Il ne traite pas de relèvement vers Z.
- Hjelmstad, liste « tuning-math », 2005. Énumérations jusqu'à 22-tET, avec des comptes multiples de (p − 1)/2 compatibles avec l'action des multiplicateurs.

**Goyette (2012) reste inaccessible depuis cet environnement.**
- Le dépôt UR Research de Rochester (http://hdl.handle.net/1802/24817) bloque les robots.
- La version « open access » de ProQuest n'a pas pu être chargée.
- **Olivier peut télécharger le PDF (8,1 Mo) et le déposer pour comparaison.** La notion de « pumping » de Goyette est à examiner en priorité.

**Bilan mis à jour.**

| énoncé | statut |
|---|---|
| projection Z → Z_n et seuil n₀ | **connu** (Mandereau et al. 2011) |
| existence de paires non relevables | **connue** (exemple dans Z_8) |
| liste exacte des p premiers à 6-paires non relevables, {17, 19, 23, 31} | toujours non trouvée ; non revendiquée avant lecture de Goyette |

## 7. Goyette (2012) — lu le 18/12 (PDF fourni par Olivier ; non versé au dépôt, droits d'auteur)

J. S. Goyette, *The Z-Relation in Theory and Practice*, thèse, Eastman School of Music, Rochester, 2012, 239 p. J'ai lu le texte extrait intégralement par `pdftotext` et recherché les passages pertinents. Les numéros de page sont ceux imprimés dans la thèse.

**1. Cadre.** Le cadre est essentiellement **mod 12**.
- D'autres moduli apparaissent ponctuellement : 8, 13, 14, 16, 24.
- **Aucune paire de 6 points n'est donnée pour un modulus premier ≥ 17**, aucun dénombrement non plus.
- La seule paire « première » discutée est la paire de 4 points de mod 13, [0146] et [0237]. C'est un résultat de Rosenblatt (1984, p. 336-7).

**2. « Pumping » (§3.5, p. 147 et suivantes).** D'après O'Rourke et al., *A Pumping Lemma for Homometric Rhythms* (CCCG, 2008) :
- c'est une méthode pour **engendrer des paires plus grandes dans un modulus fixé** ;
- elle ajoute des « collections cycliques » Φ, c'est-à-dire des classes de sous-groupes, et des ensembles résiduels.
- **Elle n'a rien à voir avec le relèvement vers Z.** Elle suppose des sous-groupes non triviaux, donc **un modulus composé**, et elle est inopérante pour p premier.

**3. Homomorphes et pseudohomométrie (§2.3, p. 78-82).** Goyette reprend une distinction de Hosemann et Bagchi (1953-54) :
- **pseudohomométrique** : une paire qui « dégénère » en ensembles de même classe après multiplication par un entier ;
- **homomorphe** : une paire qui reste homométrique non triviale pour tout multiplicateur.

Ce qu'il en dit :
- les homomorphes « résident exclusivement dans les moduli premiers » (p. 81) ;
- note 15 : « je ne connais aucune paire homomorphe hors des moduli premiers (mod13, mod17, mod19, etc.) ».

**Point important : cette distinction n'est PAS la nôtre.** Pour p premier, toute multiplication par m ≠ 0 est un automorphisme de Z/p. Une paire non triviale ne peut donc jamais dégénérer : **toute paire non triviale de Z/p est un homomorphe**, qu'elle soit une ombre de Z ou non.
- Exemple : nos 3 classes relevables de p = 29 sont des homomorphes au sens de Goyette.
- La distinction de Hosemann–Bagchi ne sépare donc pas « ombre de Z » et « purement cyclique » pour p premier.

**4. Analogue classique à 4 points.** Rosenblatt (1984), cité par Goyette p. 75, classe les paires de 4 points en deux familles :
- une famille paramétrique, celle de Patterson ;
- **une paire sporadique propre à mod 13**, [0146]/[0237], « une seule solution ».

Notre phénomène pour k = 6 est l'analogue de cette paire sporadique.
- **Contrôle de cohérence.** Elle n'est pas relevable dans Z, puisque Z n'a pas de paire homométrique non triviale à 4 points. Le Lemme 6′ pour k = 4 donne la borne p ≤ 27 (r = 6, d = 3, 3^6 = 729 = 27²), et 13 ≤ 27.
- **Conséquence pour la nouveauté.** L'**idée** de premiers sporadiques non relevables est classique : Rosenblatt 1984 pour k = 4, Erickson–Jones pour k = 5 sur le cercle. Seule la **liste pour k = 6** ({17, 19, 23, 31}) reste non trouvée.

**Bilan après Goyette.** La liste complète des p premiers à 6-paires non relevables n'apparaît ni chez Goyette, ni chez Mandereau et al., ni chez Jedrzejewski–Johnson, ni chez Erickson–Jones. Elle reste **[D-cand] + [Calc], peut-être nouvelle, non revendiquée**. Il reste à consulter, par ordre d'intérêt :
1. Rosenblatt, *Phase retrieval* (Comm. Math. Phys., 1984), pour voir s'il traite k = 6 sur le cercle ;
2. Rosenblatt–Seymour (1982) ;
3. Hosemann–Bagchi (1954) ;
4. O'Rourke et al. (2008).
