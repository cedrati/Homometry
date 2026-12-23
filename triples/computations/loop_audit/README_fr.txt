Audit des propositions 1 a 3 et du filtre - 23 decembre 2026
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
1. python3 audit_prop.py      identites exactes et recherche de contre-exemples
2. g++ -O3 -march=native boucles4.cpp -o boucles4 ; ./boucles4 M S   (M longs, envergure S)
   concatener les sorties de M=2,3,4 (S=2..15) et M=5 (S=2..11), trier -> r_all.txt
3. python3 exact.py           controle sans modulo (11010 boucles)
4. python3 final2.py          etapes finales exactes -> final2.out
5. python3 verif_surv.py      description de la survivante
survivantes.txt : sortie du premier passage (boucles3.cpp, autre point d'evaluation) ; triee, elle est identique a r_all.txt.
Prerequis : Python 3, sympy, g++.
