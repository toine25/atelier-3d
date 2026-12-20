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

---

## 7. Façon de travailler d'un modeleur polygonal libre de référence (v4)

Observé à partir du comportement visible et de la documentation publique d'un modeleur 3D libre très répandu. Rien n'est copié : ni code, ni icônes, ni logo, ni nom, ni thème. On reproduit les **gestes** (conventions d'ergonomie), avec nos propres mots en français.

### 7.1 Navigation
| Comportement observé | Exigence |
|---|---|
| Bouton du milieu glissé : tourner autour du point visé. Shift + milieu : décaler. Ctrl + milieu ou molette : zoom. | Mode de navigation « Modeleur » (par défaut) : idem. Le clic gauche sert à sélectionner. |
| Pavé tactile : deux doigts pour tourner, Shift + deux doigts pour décaler, pincer ou Ctrl + deux doigts pour zoomer. | Idem ; molette d'une vraie souris = zoom (détection automatique, réglable). |
| Pavé numérique émulé par la rangée de chiffres : 1 face, 3 droite, 7 dessus, Ctrl inverse le côté, 5 perspective / orthographique, 9 vue opposée, 0 vue 3D. Origine / Début : tout cadrer ; point du pavé : cadrer la sélection. | Idem (en mode Objet). |
| Touche accent grave : menu circulaire des vues. | Menu circulaire de vues sur `²` / `` ` ``. |
| Préférence pour garder l'ancienne navigation (clic gauche = tourner). | Réglage dans « Préférences ». |

### 7.2 Transformations au clavier (modales)
| Comportement observé | Exigence |
|---|---|
| G déplace, R tourne, S met à l'échelle en suivant la souris, sans manipulateur. | Idem, en mode Objet comme en mode Édition. |
| X, Y, Z limitent à un axe ; Shift + axe exclut cet axe ; appuyer deux fois passe en axe local. | X/Y/Z et Shift+X/Y/Z (axe local au 2ᵉ appui : hors périmètre). |
| On peut taper une valeur (avec signe moins, décimales) ; Entrée ou clic gauche valide ; Échap ou clic droit annule. Ctrl aimante à la grille. | Idem, la valeur tapée s'affiche dans la barre d'aide. |
| La barre du bas rappelle les touches pendant l'action. | Bandeau d'aide en haut de la vue pendant l'action. |

### 7.3 Objets et scène
| Comportement observé | Exigence |
|---|---|
| Curseur 3D : Shift + clic droit le place sur la surface visée ; les nouveaux objets apparaissent au curseur. Shift+C : curseur à l'origine et tout cadrer. | Idem (les objets se posent sur le curseur). |
| Shift+A : menu « Ajouter » sous la souris. | Idem, avec nos formes. |
| Clic droit : menu contextuel de l'objet. | Idem (dupliquer, supprimer, trou, grouper, appliquer, etc.). |
| A tout sélectionner, Alt+A tout désélectionner, glisser au clic gauche dans le vide = sélection rectangle. | Idem. |
| H masquer, Alt+H tout réafficher, Shift+H masquer le reste. X ou Suppr : supprimer (X demande confirmation). Shift+D : dupliquer puis déplacer. Ctrl+J : joindre. Ctrl+A : appliquer (figer). Tab : mode Édition. N : panneau latéral, T : barre d'outils. | Idem. Le passage solide ↔ trou passe sur Ctrl+H. |

### 7.4 Mode Édition
| Comportement observé | Exigence |
|---|---|
| Tab bascule Objet ↔ Édition. 1, 2, 3 : sélection par sommets, arêtes ou faces. | Idem. Une forme paramétrique est convertie en maillage à l'entrée (prévenir). |
| Les faces planes sont des polygones (un côté de cube = une face). | Les triangles coplanaires voisins forment une face sélectionnable. |
| E extrude la sélection de faces le long de la normale puis laisse déplacer. | Idem (faces). |
| I incruste les faces (bordure régulière), réglée à la souris ou par valeur. | Idem. |
| M fusionne les sommets sélectionnés (au centre). | Idem. |
| X / Suppr supprime les éléments sélectionnés. | Idem (faces ; prévenir que la pièce n'est plus fermée). |
| L sélectionne la partie connectée sous la souris ; Ctrl+I inverse la sélection. | Idem. |

### 7.5 Modificateurs (non destructifs)
| Comportement observé | Exigence |
|---|---|
| Une pile de modificateurs s'applique au maillage sans le changer ; on peut les régler, masquer, supprimer, appliquer. | Pile dans le panneau de l'objet : **Miroir** (axes X/Y/Z), **Réseau** (nombre, décalage), **Décimer** (proportion de triangles gardés). Appliquer = figer. |

### Hors périmètre v4
Coupe en boucle, biseau d'arêtes, sculpture, nœuds, animation, rendu photo.
