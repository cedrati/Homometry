PR-16 / TAU=2 / RANG 4

Ce dossier rassemble les sorties exactes des campagnes p=5,7,11,13 (enumeration complete) et p=17,19,23,29,31,37 (filtre exact tau=2, avec toutes les trajectoires testees pour chaque support candidat).

Le filtre tau=2 repose sur le lemme structurel du module 36 : pour un support minimal de quatre actifs, tau=2 equivaut a l'absence de pins simples et a exactement deux aretes double-pin disjointes couvrant les quatre actifs. Chaque actif est alors essentiel via l'unique date Q de son arete.

Le module 36 distingue les resultats demontres dans les deux constructions explicites, les enumerations finies et la conjecture d'exhaustion. Les comptes finis ne prouvent pas la classification pour tout premier.

Reproduction du filtre : g++ -O3 -std=c++17 -DP=29 -DPRINT_CASES pr16_tau2_filter.cpp -o run && ./run
La valeur P doit etre un premier impair et rester dans la plage supportee par les masques 64 bits (p<=61).