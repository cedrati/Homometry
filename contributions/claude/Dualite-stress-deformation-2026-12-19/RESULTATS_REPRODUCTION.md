# Reproduction en environnement propre

Auteur principal et responsable scientifique : Olivier CEDRATI — exécution : Claude (Anthropic).

- Environnement : venv neuf, Python 3.13.18 (scripts n'utilisant que la bibliothèque standard ; `dapp_independant.py` importe sympy 1.14.0).
- Commande : `./REPRODUIRE.sh` (toutes parties), exécutée depuis le dossier ; calcul dans une copie temporaire (`mktemp -d`), aucun fichier du dossier modifié.
- Étape `empreintes` : `sha256sum -c --quiet EMPREINTES_SHA256.txt` sur la copie (manifeste provisoire) — OK.
- 22 comparaisons (JSON sans champs de temps, sorties texte à l'octet) : toutes IDENTIQUE.
- Code de sortie : **0**. Journal brut : `journal_reproduction_envpropre.txt`.

Remarque : le rapport (seul fichier modifié après cette exécution : ligne d'en-tête « Branche / PR ») et les fichiers de reproduction ont ensuite été ajoutés ; le manifeste final a été régénéré puis vérifié dans une copie propre (`VERIFICATION_SHA256.txt`).
