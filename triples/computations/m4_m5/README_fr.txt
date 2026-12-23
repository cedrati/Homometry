Exploration m = 4, 5 (23 decembre 2026). Calculs, pas des preuves : le test de positivite est en virgule flottante.
arbre.cpp : ./arbre m [part nb]   (g++ -O3 arbre.cpp). m=3 : 0 solution ; m=4 : 3 configurations isolees + 5 familles ; m=5 : 19 isolees + 6 familles.
c5_0.txt, c5_1.txt : sorties pour m = 5 (deux moities).
diam.c : ./diam 27 : toutes les paires homometriques de diametre 5 a 27 (regroupement par empreinte 64 bits, sans recontrole des distances).
exact.cpp : meme recherche, mais chaque cas elimine est verifie par un certificat en nombres entiers (g++ -O3 exact.cpp ; ./exact m [part nb]).
exact_m4.txt, exact_m5_part0.txt, exact_m5_part1.txt : sorties. Memes listes qu'avant ; aucun cas elimine sans certificat (491 219 pour m = 4 ; 125 646 736 pour m = 5).
