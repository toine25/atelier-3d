# Atelier 3D

Modeleur 3D compact pour l'impression 3D, qui tourne dans le navigateur et s'installe comme une appli (Chromebook, PC, Mac).

**Ouvrir l'appli :** https://toine25.github.io/atelier-3d/

## Fonctions
- Formes de base (cube, cylindre, sphère, cône, pyramide, tube, tore, rampe, prisme, dôme), texte 3D, esquisses 2D extrudées ou en révolution
- Cotes en mm, arrondis et chanfreins, grille magnétique, déplacer / tourner / étirer
- Trous, grouper, soustraire, intersection, dégrouper ; aligner, miroir, réseaux en ligne ou en cercle
- Mesure entre deux points, volume et poids estimé en PLA, plateaux Bambu Lab
- Import STL / OBJ, export STL / 3MF / OBJ, projet `.json`, annuler / rétablir, fonctionne hors ligne une fois installée

## Modifier
La source est dans `source/src.html`. Pour regénérer l'appli :
```
cd source && npm install && OUT=.. python3 build.py
```
