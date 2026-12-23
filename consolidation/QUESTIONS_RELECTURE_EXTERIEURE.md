# Questions pour une relecture extérieure

```text
Auteur principal et responsable scientifique : Olivier CEDRATI — co-contributeurs IA : ChatGPT (OpenAI), Claude (Anthropic)
Destinataire visé : un·e spécialiste de géométrie algébrique computationnelle, d'arrangements de sous-espaces,
                    ou de homomorphic / unlabeled sensing.
```

La note autonome est `NOTE_CONSOLIDATION_HOMOMETRIE.md` (environ 10 pages), et le graphe des dépendances est dans `GRAPHE_DEPENDANCES.md`. Les preuves ont été écrites par des IA et n'ont été relues par aucun humain.

## Questions de validité (par ordre de priorité)

1. **Théorème R (§6 de la note).** L'enchaînement suivant est-il correct ?
   - le lemme étale X/G_x → X/G ;
   - la diagonale d'un morphisme non ramifié est une immersion ouverte ;
   - un changement de base ;
   - les invariants de Π S_{m_ℓ}.

   Il doit montrer que le germe schématique de δ⁻¹(A^N ×_{A^N/S_N} A^N) en un point à coordonnées répétées est le cône défini par les sommes de puissances par bloc. Manque-t-il une hypothèse ?
2. **Critère de réduction (§7).** Est-il légitime de décider la radicalité d'un idéal homogène I, dont le radical est l'idéal J d'un arrangement de b sous-espaces, en comparant I_d et J_d pour d ≤ b (Derksen–Sidman) ?
3. **Théorème 3′ (PR #30/#31/#33)**, qui identifie les déformations factorielles et les déformations par appariement. Ce point n'est pas détaillé dans la note ; les documents sources sont indiqués dans le graphe.
4. **Preuve par épuisement sur F₁** : est-elle acceptable comme preuve assistée par ordinateur ? Que faudrait-il ajouter (certificats, second moteur) ?

## Questions d'antériorité

5. La structure schématique locale des fibres du problème turnpike, ou plus généralement de δ⁻¹(V ×_{V/G} V) avec G fini et δ linéaire, est-elle connue ?
   - cône homogène ;
   - critère de réduction ;
   - composantes immergées.

   En particulier dans les travaux de Tsakiris et coauteurs (homomorphic sensing, shuffled regression), ou autour de Buchweitz–Faber–Ingalls.
6. La formule d_app = 2k − 2 − |L| + dim W_commun (indice d'une matrice de rigidité « agrégée par classe de longueur ») a-t-elle un analogue connu, par exemple de type Maxwell–Calladine pour des contraintes non étiquetées ?
7. Les paires homométriques de 7 points dans Z sont-elles classifiées (famille F₁ et sporadiques) ? Où ?

## Questions mathématiques ouvertes, pour avis

8. Pourquoi les 25 composantes immergées observées sont-elles toutes supportées sur T₃ (translations et dilatation) ? Y a-t-il une raison générale, par exemple l'action du groupe affine ?
9. Pourquoi I = I_{≤2} (schéma local défini par des quadriques) dans les 90 cas, alors que le Lemme N n'en explique que 44 ?
10. La lissité en toute paire à 7 points est-elle plausible ? L'observation « multiplicité maximale ≤ 3 ⇒ lisse » a-t-elle une raison structurelle ?

## Références à fournir au relecteur

- R.-O. Buchweitz, E. Faber, C. Ingalls, *A McKay correspondence for reflection groups*, arXiv:1709.04218.
- H. Derksen, J. Sidman, *A sharp bound for the Castelnuovo–Mumford regularity of subspace arrangements*, Adv. Math. 172 (2002), arXiv:math/0109035.
- M. C. Tsakiris, L. Peng, *Homomorphic sensing*, ICML 2019 ; L. Peng, M. C. Tsakiris, *Homomorphic sensing of subspace arrangements*, arXiv:2006.05158.
- M. C. Tsakiris, L. Peng, A. Conca, L. Kneip, Y. Shi, H. Choi, *An algebraic-geometric approach for linear regression without correspondences*, IEEE Trans. Inf. Theory 66(8) (2020), arXiv:1810.05440.
- J. Rosenblatt, P. D. Seymour, *The structure of homometric sets*, SIAM J. Alg. Disc. Meth. 3 (1982).
- R. Connelly, S. J. Gortler, L. Theran, *Reconstruction in one dimension from unlabeled Euclidean lengths*, Combinatorica 44(6) (2024).
- Lemme étale pour les quotients finis : arXiv:math/0206008, énoncé (a).

## Comment reproduire l'essentiel

- `./REPRODUIRE.sh` dans le dossier.
- Prérequis : Python 3.11 ou plus, sympy, python-flint, et Singular (via `pip install passagemath-singular`).
- Le vérificateur autonome des certificats est `verifier_certificats.py`. Il n'utilise que la bibliothèque standard.
