# Homométrie

**Deux objets différents peuvent-ils avoir exactement les mêmes distances ?** Oui. On les appelle *homométriques*. Ce dépôt étudie ce qui permet alors de les distinguer.

Auteur : **Olivier Cedrati**, avec l'aide d'assistants IA (Claude d'Anthropic, ChatGPT d'OpenAI).

> **English summary.** Notes, Lean 4 proofs, certificates and exact computations on homometric sets: point sets that share all pairwise distances without being congruent. Main result, checked in Lean 4 / Mathlib: two finite integer sets of the same size with the same distances either have the same triples, or at least four triples of one are missing from the other; the bound is attained at 9 points. Start with the [English note](triplets/notes/01_NOTE_ANGLAISE_homometric_few_triples.md) ([PDF](triplets/notes/01_NOTE_ANGLAISE_homometric_few_triples.pdf)). AI-assisted work, not yet peer reviewed.

## Le résultat principal

Deux ensembles d'entiers de même taille et de mêmes distances ont **les mêmes triplets, ou au moins 4 triplets de différence**.

```mermaid
flowchart TD
    A["Mêmes distances"] --> B["Même objet ?"]
    B -->|"pas toujours"| C["Comparer les triplets"]
    C --> D["Mêmes triplets : même objet"]
    C --> E["Sinon : au moins 4 différents"]
    E -.-> F["Dès 10 points : au moins 7 ? (ouvert)"]
```

| Énoncé | Statut |
| --- | --- |
| Mêmes triplets, ou au moins 4 différents | `LEAN_VERIFIE` |
| Une famille avec exactement 7 triplets différents, pour tout n ≥ 10 | `LEAN_VERIFIE` |
| Mêmes triplets : mêmes ensembles, à déplacement et symétrie près | `CONNU` |
| Dès 10 points, au moins 7 triplets différents | `CONJECTURE` |

Les statuts sont définis dans [CONTRIBUTING.md](CONTRIBUTING.md).

## Aussi : les ensembles à 7 points

Une [prépublication de travail](contributions/claude/Homometrie-cyclotomique/prepublication/homometrie7.pdf) étudie les ensembles à 7 points sur un cercle à p positions, p premier.

| Énoncé | Statut |
| --- | --- |
| Pour p de 17 à 179, des paires qui ne viennent pas des entiers n'existent que pour p = 19, 29, 31, 37, 41, 43 et 47 | `EXPERIMENTAL`, énumération complète |
| Même liste pour tous les p | `CONJECTURE` |
| Sur les entiers, 1 035 paires à 7 points jusqu'au diamètre 112 : une famille et cinq cas isolés | `EXPERIMENTAL` ; concorde avec une liste publiée sans preuve par W. D. Smith en 2011 |

## Contenu

| Dossier | Ce qu'on y trouve |
| --- | --- |
| [`triplets/`](triplets/README.md) | **Le résultat principal** : notes, preuves Lean, certificats |
| [`consolidation/`](consolidation/README.md) | Corpus de paires, branches, rigidité, singularités |
| [`contributions/`](contributions/README.md) | Rapports, scripts et sorties d'origine |
| [`Lean/`](Lean/README.md) | Autres formalisations |
| [`annexes/`](annexes/README.md) | Sujets voisins : corps finis, semicorps |
| [`BIBLIOGRAPHIE.md`](BIBLIOGRAPHIE.md) | Sources |

## Vérifier soi-même

- **Certificats** (Python, quelques secondes) : [mode d'emploi](triplets/calculs/README.md)
- **Preuves Lean** (Lean 4.37.0, Mathlib) : [mode d'emploi](triplets/lean/README.md)
- **Intégrité des fichiers** : `sha256sum -c SHA256SUMS`

## Ce qu'il faut savoir

- **Aucune relecture par un mathématicien n'a encore eu lieu.** Remarques et contre-exemples sont bienvenus : ouvrez une *issue*.
- **La nouveauté n'est pas confirmée.** Nos recherches n'ont pas retrouvé les énoncés principaux ailleurs, ce qui ne suffit pas à conclure.
- **`consolidation/`, `contributions/` et `annexes/` sont des documents de travail.** « Démontré » peut y désigner une preuve écrite, non vérifiée en Lean.
- **Numéros de PR.** Ceux cités dans les notes renvoient à un ancien dépôt de travail privé.

## Citer et réutiliser

Métadonnées dans [CITATION.cff](CITATION.cff). Code et preuves Lean : [Apache 2.0](LICENSE). Textes et données : [CC BY 4.0](LICENSE-TEXTES.md).
