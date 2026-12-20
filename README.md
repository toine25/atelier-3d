# Atelier 3D

Modeleur 3D compact pour l'impression 3D, qui tourne dans le navigateur et s'installe comme une appli (Chromebook, PC, Mac).

**Ouvrir l'appli :** https://toine25.github.io/atelier-3d/

## Fonctions
- Formes de base (cube, cylindre, sphère, cône, pyramide, tube, tore, rampe, prisme, dôme), texte 3D, esquisses 2D extrudées ou en révolution
- Cotes en mm, arrondis et chanfreins, grille magnétique, déplacer / tourner / étirer
- Trous, grouper, soustraire, intersection, dégrouper ; aligner, miroir, réseaux en ligne ou en cercle
- Mesure entre deux points, volume et poids estimé en PLA, plateaux Bambu Lab
- Préparation à l'impression : poser sur une face, faire tomber, ranger le plateau, surplombs en couleur, couper à une hauteur, bilan « Vérifier » (plateau, objets en l'air, trous oubliés, poids et longueur de filament)
- Gestes de modeleur pro : navigation bouton du milieu / pavé tactile, G R S au clavier avec axe et valeur, Shift+A, curseur 3D, clic droit, mode Édition (sommets, arêtes, faces, extruder, incruster, fusionner), modificateurs (miroir, réseau, décimer)
- Cotes au calcul (`40/2+3`), vue orthographique, vues 0 à 6, pas d'angle réglable
- Import STL / OBJ, export STL / 3MF / OBJ, projet `.json`, annuler / rétablir, fonctionne hors ligne une fois installée

## Méthode « salle blanche »
Les fonctions sont décrites d'abord dans `source/SPEC-salle-blanche.md` à partir du seul comportement public des grands logiciels, puis codées depuis cette spécification : aucun code, icône ou nom repris.

## Modifier
La source est dans `source/src.html`. Pour regénérer l'appli :
```
cd source && npm install && OUT=.. python3 build.py
```
