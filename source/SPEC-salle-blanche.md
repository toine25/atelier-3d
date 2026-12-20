# Spécification fonctionnelle — méthode « salle blanche »

Ce document décrit **ce que font** les grands logiciels de modélisation et de tranchage pour l'impression 3D, tel qu'on peut l'observer de l'extérieur (comportement à l'écran, documentation publique, conventions d'ergonomie). Il ne contient **aucun code, aucune icône, aucun nom de commande déposé, aucun asset** de ces logiciels.

L'implémentation d'Atelier 3D est écrite **uniquement à partir de ce document** : les fonctions sont décrites en termes génériques, avec nos propres noms, nos propres icônes et notre propre code.

Familles observées : modeleurs « blocs » pour débutants, modeleurs CAO paramétriques, trancheuses (slicers) grand public.

---

## 1. Placement et plateau

| # | Comportement observé (générique) | Exigence pour Atelier 3D |
|---|---|---|
| 1.1 | Les trancheuses proposent de **poser une pièce à plat sur une face choisie** : on clique une face, la pièce tourne pour que cette face touche le plateau. | Outil « Poser sur une face » (touche `L`) : clic sur une face → rotation pour que sa normale pointe vers le bas, puis pose sur le plateau. Annulable. |
| 1.2 | **Organisation automatique** : toutes les pièces sont réparties sur le plateau sans se chevaucher, avec un espacement réglable. | Bouton « Ranger le plateau » (touche `A`) : rangement en rangées par boîtes englobantes, espacement 5 mm, centré, pose au sol. Avertit si ça ne rentre pas. |
| 1.3 | Les modeleurs « blocs » ont une commande pour **faire tomber** un objet sur la surface en dessous (plateau ou autre objet). | Touche `D` : la sélection descend jusqu'à toucher l'objet situé dessous, sinon le plateau. |
| 1.4 | Une **nouvelle forme** arrive posée sur le plateau, dans une zone libre. | Déjà fait ; on garde. |

## 2. Précision et saisie

| # | Comportement observé | Exigence |
|---|---|---|
| 2.1 | Les logiciels CAO acceptent des **expressions** dans les champs de cote (`40/2+3`, `2*15`). | Tous les champs numériques acceptent `+ - * / ( )` et la virgule décimale. Résultat arrondi au 1/100 mm. |
| 2.2 | Le **pas de rotation** est réglable (libre, 5°, 15°, 45°, 90°). | Sélecteur « Pas angle » à côté de la grille ; utilisé par le manipulateur. |
| 2.3 | Pendant un glisser, une **étiquette** affiche en direct le déplacement, l'angle ou la taille. | Étiquette flottante près du curseur pendant le glisser : ΔX ΔY ΔZ, ou angle, ou taille finale. |
| 2.4 | La grille du plateau (pas de déplacement) s'applique aussi à l'étirement. | Le manipulateur d'étirement s'aimante aussi (pas de 5 %). |

## 3. Vues

| # | Comportement observé | Exigence |
|---|---|---|
| 3.1 | Bascule **perspective / orthographique** (vue sans déformation, utile pour coter). | Bouton « Ortho » (touche `O`), la vue garde le même cadrage. |
| 3.2 | Vues standard complètes : dessus, dessous, face, arrière, gauche, droite, 3D. Raccourcis sur les chiffres. | Touches `1` face, `2` arrière, `3` droite, `4` gauche, `5` dessus, `6` dessous, `0` vue 3D. |
| 3.3 | Isoler la sélection (masquer le reste) et tout réafficher. | Touche `I` : isoler / tout afficher. |

## 4. Vérification d'imprimabilité (avant tranchage)

| # | Comportement observé | Exigence |
|---|---|---|
| 4.1 | Les trancheuses colorent les **surplombs** au-delà d'un angle (souvent 45° depuis la verticale) pour signaler où des supports seront nécessaires. | Mode « Surplombs » : faces orientées vers le bas au-delà d'un angle réglable (défaut 45°) colorées en rouge, sauf celles posées sur le plateau. Surface en mm² affichée. |
| 4.2 | Alerte quand une pièce **dépasse du volume** d'impression ou est **sous le plateau**. | Déjà fait ; on garde et on ajoute le contour du plateau en rouge quand ça dépasse. |
| 4.3 | Alerte quand une pièce **flotte** (ne touche pas le plateau). | Avertissement « flotte à X mm » dans le bilan. |
| 4.4 | Les trancheuses détectent les **maillages non fermés** (arêtes ouvertes) et proposent de réparer. | Contrôle des arêtes ouvertes sur les pièces importées et les résultats booléens ; nombre affiché. |
| 4.5 | Estimation de **filament** : poids et longueur, selon le remplissage. | Poids estimé avec parois (0,8 mm) + remplissage réglable (défaut 15 %) ; longueur de filament 1,75 mm en mètres. |
| 4.6 | Un **bilan** regroupe ces points avant l'export. | Panneau « Vérifier l'impression » (touche `V`) avec la liste des points, chacun vert / orange. |

## 5. Outils de pièce

| # | Comportement observé | Exigence |
|---|---|---|
| 5.1 | Les trancheuses ont un outil **Couper** : un plan horizontal à une hauteur donnée sépare la pièce en deux ; option pour retourner la partie haute sur le plateau. | « Couper à la hauteur Z » dans le panneau de l'objet : deux pièces, la partie haute peut être retournée et posée. |
| 5.2 | Renommer un objet en double-cliquant dans la liste. | Double-clic sur un nom de la liste → saisie du nom. |

## 6. Export

| # | Comportement observé | Exigence |
|---|---|---|
| 6.1 | Le 3MF transporte **plusieurs pièces séparées, leur nom et leur couleur**. | 3MF avec une couleur par objet (matériaux de base de la norme 3MF), noms gardés. |
| 6.2 | Avant d'exporter, l'outil signale les problèmes (hors plateau, trous non groupés). | L'export prévient si des trous ne sont pas groupés ou si des pièces dépassent. |

## Hors périmètre (pour l'instant)
Coque creuse automatique, supports générés, tranchage G-code, contraintes d'esquisse paramétriques, historique paramétrique complet.
