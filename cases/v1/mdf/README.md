# Plan de montage du Cornelius en MDF

Le boîtier se fabrique en empilant 7 pièces découpées dans du MDF de 3 et 6 mm. Rien n’est à creuser : chaque pièce est une simple découpe traversante. L’ensemble fait 290 × 122,5 mm, 21 mm d’épaisseur, et s’incline d’environ 6° grâce à une cale arrière.

C’est un prototype sur plan : les pièces n’ont pas encore été fabriquées. Il sert à vérifier les cotes avant de passer au bois massif.

## Les pièces

Le bac (P1, P2, P3) et le cadre (P4, P5) forment deux blocs collés, vissés l’un à l’autre par dessous.

![Vue éclatée des pièces MDF, du dessus P5 à la cale P6 et P7](schemas/1-eclate-mdf.png)

| Pièce | Rôle | MDF | À percer |
| --- | --- | --- | --- |
| P1 | Fond | 3 mm | 9 trous Ø 2,4 |
| P2 | Anneau du bac, bas | 6 mm | 9 trous Ø 2,4 |
| P3 | Anneau du bac, haut | 3 mm | 9 trous Ø 2,4 |
| P4 | Anneau du cadre | 6 mm | 9 trous Ø 3,2 (inserts) |
| P5 | Dessus à fenêtres | 3 mm | aucun |
| P6 | Cale arrière, 180 × 14 mm | 6 mm | aucun |
| P7 | Cale arrière, 180 × 14 mm | 3 mm | aucun |

![Plan de chaque pièce vue de dessus, avec les cotes principales](schemas/2-pieces.png)

Voici l’empilement au bord arrière, une fois le clavier fermé (cotes en mm) :

![Trois coupes du bord arrière : languette, vis et USB-C](schemas/3-coupes.png)

## Matériel

**Pour le boîtier**

- [ ] MDF 3 mm et MDF 6 mm, une plaque de 600 × 400 mm de chaque
- [ ] 9 inserts laiton M2 moletés, longueur 3 à 4 mm, diamètre extérieur 3,5 à 3,6 mm, et quelques-uns pour l’essai
- [ ] 9 vis M2 × 16 à tête cylindrique
- [ ] Époxy lente en deux composants, colle à bois blanche
- [ ] Mousse souple de 3 mm (PORON ou équivalent) pour le fond et les joints, adhésive si possible
- [ ] 4 patins caoutchouc de 5 mm d’épaisseur, Ø 8 à 10 mm

**Pour le clavier**

- [ ] PCB Cornelius v1 hotswap et plaque de 1,5 mm (fichiers dans le dépôt)
- [ ] 48 switches MX, keycaps, câble USB‑C

**Outils**

- [ ] Scie à chantourner, de préférence, ou scie sauteuse à lame fine
- [ ] Perceuse sur colonne ou guide de perçage, forets de 2,4 et 3,2 mm
- [ ] 6 à 8 serre-joints, papier abrasif 120 et 240 collé sur une cale droite
- [ ] Masque FFP2 au minimum, lunettes, aspirateur : la poussière de MDF est très fine et nocive

Sans scie, un fablab peut découper les 7 pièces au laser avec les fichiers DXF. C’est la solution la plus précise. Il n’y a alors plus rien à tracer, scier ou mettre au contour, et il reste à agrandir les trous de P4 si ton insert le demande.

## Tenir les cotes

Vise ± 0,5 mm, l’épaisseur d’un trait de crayon : le boîtier a assez de jeu pour l’absorber. Une erreur d’angle, elle, ne pardonne pas : 1° de travers sur un côté du boîtier décale son extrémité de 1,7 mm. La règle est donc de ne jamais mesurer d’angle, mais de placer des points et de les relier.

| Découpe | Jeu prévu | Erreur acceptable | Si tu dépasses |
| --- | --- | --- | --- |
| Intérieur de P4 | 0,7 mm autour de la plaque | ± 0,4 mm | La plaque frotte : ponce |
| Intérieur de P2 et P3 | 1 mm autour du PCB | ± 0,5 mm | Le PCB touche : ponce |
| Fenêtres de P5 | environ 1,2 mm autour des keycaps | ± 0,5 mm | Une touche frotte : lime |
| 9 trous de vis | 0,2 mm autour de la vis | 0,2 mm | Percer en paquet règle le problème |
| Contour extérieur | aucun | ± 1 mm | Visible, mais sans effet sur le montage |

Une ouverture trop petite se rattrape à la cale, pas une ouverture trop grande. Dans le doute, laisse de la matière.

![Quatre méthodes : tracer par points, finir contre une butée, gabarit de 10 degrés, contrôle à la carte bancaire](schemas/7-precision.png)

1. **Une seule référence.** Mesure tout depuis le bord d’usine et l’axe, jamais d’une découpe à la suivante : les erreurs ne s’additionnent pas.
2. **Tracer fin.** Marque les points au pied à coulisse ou au réglet métallique, avec une pointe ou un cutter. Un trait de cutter guide aussi la lame et limite les éclats.
3. **Contrôler les diagonales.** Du point 1 gauche au point 2 droit, puis l’inverse, tu dois lire deux fois 289,8 mm. Si elles diffèrent, l’axe n’est pas d’équerre.
4. **Finir contre une butée.** Colle une chute bien droite au double face, pile sur le trait, et ponce jusqu’à elle. Avec une défonceuse, une fraise à copier à roulement suit la même butée.
5. **Vérifier avec les vraies pièces.** Pose la plaque dans P4 et pousse-la contre un bord : une carte bancaire doit passer du côté opposé. Recommence dans les quatre sens, puis pose le PCB dans P2 et P3.
6. **Répéter à blanc.** Découpe d’abord P4 et P5 dans du carton avec les gabarits, et pose dessus la plaque et quelques keycaps. Tu repères une erreur avant de toucher au MDF.

Si la précision t’inquiète, fais découper au moins P4 et P5 au laser : ce sont les deux pièces délicates. Les pièces laser pourront ensuite servir de gabarits de défonceuse pour la version en bois massif.

## Plans cotés

Chaque point se place avec deux distances : x depuis l’axe, y depuis le bord arrière. Les angles en vert servent seulement à vérifier. Le côté droit est le miroir du gauche.

![Plan coté de P1 : contour extérieur et trous](schemas/cotes-P1.png)

![Plan coté de P2 et P3 : intérieur du bac](schemas/cotes-P2-P3.png)

![Plan coté de P4 : intérieur du cadre](schemas/cotes-P4.png)

![Plan coté de P5 : fenêtres](schemas/cotes-P5.png)

## Fabriquer le boîtier

![Ordre de fabrication : percer, découper l'intérieur, coller, mettre au contour](schemas/4-fabrication.png)

1. **Préparer les bruts.** Coupe 5 bruts de 300 × 127 mm qui gardent chacun un bord d’usine de 300 mm : ce sera le bord arrière, déjà droit et fini. Trace l’axe à l’équerre depuis ce bord.
2. **Reporter le tracé.** Imprime les gabarits à 100 % et vérifie la règle de 100 mm. En A4, assemble d’abord les feuilles G et D de chaque pièce, puis contrôle les 200 mm entre les croix. Colle les gabarits avec le bord arrière sur le bord d’usine et l’axe sur l’axe. Contrôle ensuite quelques points avec les plans cotés.
3. **Percer P1 à P4 ensemble.** Plaque les quatre bords d’usine contre une même butée, axes alignés, serre et perce les 9 trous à 2,4 mm. Perce d’abord les deux trous A, glisse une tige de 2 mm dans chacun, puis perce les autres. Agrandis ensuite les trous de P4 seule à 3,2 mm.
4. **Tester un insert sur une chute.** Suis la méthode de la section suivante. Ne touche à P4 que si l’essai tient.
5. **Découper l’intérieur de P2, P3, P4 et P5.** Perce un trou de départ dans la chute, scie à 1 mm du trait, puis finis contre une butée. Garde environ 4 mm de matière en trop devant et sur les côtés. Contrôle P4 avec la plaque avant de continuer.
6. **Coller les 9 inserts dans P4.** Fais-le maintenant, tant que les bords sont larges. Laisse sécher 12 à 24 h.
7. **Coller les deux blocs.** Colle P1 + P2 + P3 en les alignant avec des vis dans les trous. Colle P4 + P5 bords d’usine contre une butée et axes alignés. Mets peu de colle, serre entre deux planches et essuie l’intérieur. Aucune colle entre P3 et P4.
8. **Mettre au contour.** Visse le cadre sur le bac, scie l’ensemble à 1 mm du trait, puis ponce contre une butée jusqu’au trait. Les deux blocs auront exactement le même bord.
9. **Coller la cale.** Colle P6 et P7 ensemble, puis sous le fond, à l’emplacement tracé sur le gabarit P1.
10. **Finir les chants.** Les chants du MDF boivent : passe une couche de bouche-pores ou de colle blanche diluée, ponce au 240, puis peins ou vernis. Laisse nu le plan de joint entre P3 et P4.

## Poser les inserts filetés

Ce n’est pas compliqué, à condition de coller les inserts et de ne scier le contour qu’après. Prends du M2 plutôt que du M2,5. Avec un trou de 3,2 mm, il reste au moins 1,6 mm de MDF autour de chaque insert, alors que [ce modèle M2](https://www.3djake.ch/fr-CH/ruthex/inserts-filetes-m2-lot-de-70?sai=15204) en demande 1,3. En M2,5, il ne resterait que 1,2 mm pour [1,6 demandé](https://www.3djake.com/ruthex/threaded-insert-m25-70-pieces).

![Pose d'un insert en quatre temps : percer, encoller, enfoncer, laisser sécher](schemas/5-inserts.png)

1. Perce bien droit, au diamètre donné par le fabricant (souvent 3,2 mm pour du M2).
2. Dépose un film d’époxy lente sur la paroi du trou. L’époxy qui pénètre le MDF [renforce le filetage et limite les fentes](https://www.woodworkersjournal.com/?p=17264).
3. Visse l’insert sur une vis M2 légèrement graissée et enfonce-le à la main, côté plan de joint. Il doit arriver au ras ou 0,2 mm en retrait, jamais en saillie.
4. Laisse sécher, retire la vis et contrôle avec une vis propre.

À éviter : les inserts à visser à gros filet, qui écartent le MDF, et la pose au fer à souder, prévue pour le plastique. Au montage, serre au tournevis à main, sans forcer.

## Assembler le clavier

![Ordre d'assemblage : bac, mousse, PCB, plaque, cadre](schemas/6-assemblage.png)

1. Colle 8 bandes de mousse de 3 mm sur le dessus du bac, sous les languettes de la plaque : environ 37 mm de long et 3 à 4 mm de large. Fais de même sous le cadre.
2. Pose les 4 patins de 5 mm : deux à l’avant, deux sur la cale. Avec des patins plus fins, la tête de la vis avant toucherait la table.
3. Pose la mousse de fond dans le bac, sans boucher l’ouverture USB.
4. Clipse quelques switches dans les coins de la plaque, emboîte-les dans le PCB, puis mets les autres. Vérifie que chaque broche est droite.
5. Branche le PCB et teste les 48 touches **avant** de fermer.
6. Pose l’ensemble dans le bac, prise USB face à l’ouverture. Les 8 languettes reposent sur les joints et le PCB ne touche pas le bois.
7. Pose le cadre et mets les 9 vis à la main, puis serre en croix.
8. Mets les keycaps et rebranche le câble.

## Ce que le prototype doit vérifier

Note ces mesures : ce sont elles qui fixeront les cotes de la version en bois.

| À mesurer | Valeur visée | Si ça ne va pas |
| --- | --- | --- |
| Joint écrasé, de chaque côté de la plaque | 2,25 mm | Changer de mousse ou d’épaisseur pour P4 |
| Dessus du cadre au-dessus de la plaque | 5,25 mm | Changer l’épaisseur de P5 |
| Jeu entre le PCB et le fond | 6,15 mm | Changer l’épaisseur de P3 |
| Jeu autour de la plaque | 0,75 mm | Agrandir le contour intérieur de P4 |
| Prise du câble dans l’ouverture | 13 × 9 mm | Élargir l’ouverture |

Le plan bois prévoit des joints de 1,5 mm et 19 mm de haut à l’avant. Le MDF s’en écarte parce qu’il n’utilise que des plaques de 3 et 6 mm du commerce. La forme et les poches viennent du même plan. Les contours sont simplifiés en segments droits et symétriques, sans les pointes trop fines des fenêtres.

## Un boîtier existant pour comparer

Le [Cornholius](https://www.printables.com/model/1543214-cornholius-keyboard-case) est un boîtier imprimé en 3D, prévu pour un PCB de remplacement sans fil du Cornelius. Il utilise aussi 9 vis, avec des inserts M2 de 3 mm de long et 3,5 mm de diamètre. Ses joints sont 8 joints toriques de 22 × 26 × 2 mm, une piste à essayer à la place des bandes de mousse. L’auteur signale que son prototype en impression MJF s’est voilé.

## Fichiers

- `gabarits-A4.pdf` et `gabarits-A3.pdf` : gabarits à l'échelle 1:1. En A4, chaque pièce tient sur deux feuilles (G et D) à coller par une languette ; la première page explique l'assemblage.
- `plans-cotes.pdf` : les plans cotés, points et distances de chaque pièce.
- `dxf/` : une pièce par fichier, en mm, au contour final (laser ou CNC).
- `schemas/` : les images de ce document.
- `scripts/` : génération des fichiers. Dans un dossier de travail contenant tous les scripts, avec `/tmp/w` et `out/dxf` déjà créés, lancer `../scripts/geo.py`, puis `EXTRA=3 OUT=/tmp/w/bois ../scripts/plan.py`, puis `verif.py` (contrôle des jeux), `export.py`, `gabarits_a4.py`, `figs.py` et `cotes.py`. Dépendances : `svgelements`, `shapely`, `ezdxf`, `matplotlib`. `geo.py` contient le chemin du dépôt, à adapter.
