# PR-16 — lemme des classes de valeur et C₀ (Claude, brouillon)

Le document principal est `LEMME_CLASSES_ET_C0.md`.

| script | rôle | commande |
|---|---|---|
| `probD.cpp` | Problème D | `g++ -O2 -o probD probD.cpp && ./probD p tau` |
| `ungarFp.cpp` | Conjecture U_p | `./ungarFp p tau` |
| `extension.cpp` | lemme d'extension, réfuté | `./extension p tau` |
| `chaine_C0.cpp` | chaîne complète sur les supports RET | `g++ -O2 -std=c++17 -o chaine_C0 chaine_C0.cpp && ./chaine_C0 p kmax [csv]` |
| `extremaux.py` | profils des cas d'égalité | `python3 extremaux.py` |
| `c0.cpp` | copie du moteur C₀ de la PR #5, pour F₁₁ | `./c0 p kmax` |

**Arguments validés :** p premier dans un domaine borné ; τ et kmax bornés. Un code de retour non nul signale une erreur ou une violation.

Les sorties sont dans les fichiers `sortie_*.txt`, et les données cas par cas de F₅ dans `cas_p5.csv`.

**Note.** `c0.cpp` est la copie conforme de la PR #5, sans validation d'arguments ; voir la réserve n° 4 d'Olivier. `chaine_C0.cpp`, qui couvre le même domaine, valide les siens.
