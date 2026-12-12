# Cornelius v1 – cotes du boîtier bois

Les cotes sont déduites du PCB KiCad (`pcbs/v1/hotswap`), de la plaque (`plates/v1/switch-plate.svg`) et du plan coté d'origine (283,5 × 118,5, 17,7 mm à l'avant, 6,5°).
Plan 1:1 : `cornelius-bois-vue-dessus.svg` / `.dxf` (calques séparés, origine = coin arrière gauche, en mm).

Légende : **[M]** mesuré dans les fichiers · **[S]** standard MX · **[H]** hypothèse à valider sur prototype

## Vue de dessus

| Élément | Cote | Source |
|---|---|---|
| PCB | 271,8 × 102,4 mm (+ languette USB de 1,5 mm à l'arrière), épaisseur 1,6 mm | [M] |
| Plaque, languettes comprises | 272,4 × 111,9 mm, 8 languettes d'environ 35 × 3,9 mm (4 à l'arrière, 4 à l'avant) | [M] |
| Plaque et PCB | même repère : les centres des switches coïncident à 0,1 mm près | [M] |
| Contour alu d'origine | contour de la plaque (sans languettes) décalé de 5,15 mm, soit 283,5 de large | [M] calé sur le plan |
| **Contour bois proposé** | décalé de 8,15 mm, soit **290,0 × 122,6 mm** | [H] parois plus épaisses pour le bois |
| Poche A (plaque) | contour de la plaque + 0,75 mm de jeu | [H] |
| Poche B (PCB et mousse) | contour PCB ∪ plaque + 1 mm de jeu | [H] le bois bouge |
| Fenêtres du cadre | carrés de 19,05 mm autour de chaque touche, + 0,75 mm | [M] positions et [H] jeu |
| Épaisseur des parois (bois) | 6,7 à 7,6 mm aux vis | calculé |
| USB‑C | centré à x = 145,1 mm depuis le bord gauche (axe du PCB x = 148,5) | [M] |

## Empilement vertical (cotes depuis le fond intérieur, parallèle à la plaque)

| z (mm) | Élément | Source |
|---|---|---|
| 0 | fond intérieur de la poche B | – |
| 0 → 3,5 | mousse du fond (découpes pour l'USB et les sockets hotswap) | [H] dégagement ≥ 3,3 mm nécessaire |
| 3,5 → 5,1 | PCB 1,6 mm. Tous les composants, l'USB‑C et les sockets sont **dessous** (couche B.Cu) | [M] |
| 5,1 → 8,6 | espace switch / mousse switch | [S] |
| 7,1 | **plan de joint** : dessus du bac = appui des joints sous les languettes | [H] |
| 7,1 → 8,6 | joint PORON inférieur, 1,5 mm compressé | [H] |
| 8,6 → 10,1 | plaque 1,5 mm (le dessus de la plaque est 5,0 mm au-dessus du PCB) | [S] |
| 10,1 → 11,6 | joint PORON supérieur, 1,5 mm compressé | [H] |
| 11,6 | fond de la poche A dans le cadre | déduit |
| 15,1 | dessus du cadre (environ 5 mm au-dessus de la plaque, au ras des boîtiers de switch comme sur la photo) | [H] |

- **Hauteur avant** = épaisseur du fond + 15,1. Avec un fond de 2,6 mm, on retrouve les 17,7 mm d'origine. En bois, prévois 4 mm, soit **environ 19 mm**.
- **Angle de 6,5°** : le fond s'épaissit vers l'arrière de 122,6 × tan 6,5° ≈ 14 mm. Hauteur arrière ≈ 33 mm. Conseil : usine tout « à plat », puis obtiens l'angle avec un dessous en biseau (rabot ou gabarit de scie).
- **Pièces** : le **bac** (fond + poche B sur 7,1 mm) et le **cadre** (8 mm d'épaisseur en paroi, poche A de 4,5 mm creusée par-dessous, fenêtres traversantes). C'est la même découpe que l'original : bac fin, cadre épais.

## USB‑C
- Le connecteur HRO TYPE‑C‑31‑M‑12 est monté **sous** le PCB : son axe est environ 1,6 mm sous le PCB, soit z ≈ 1,9 [M] position et [H] hauteur du boîtier du connecteur.
- Ouverture : **13 × 8 mm** centrée sur cet axe, creusée en encoche depuis le dessus du bac jusqu'à z ≈ −2 (elle entame un peu le fond). Le cadre referme le dessus.
- Le mur arrière fait environ 9,4 mm : le surmoulage de la prise doit pouvoir entrer dans l'ouverture. Teste avec ton câble.

## Fixations
- 9 vis par-dessous, à placer **entre les languettes** (positions dans le DXF, calque VIS), dans des inserts filetés **M2,5** logés dans le cadre. Le M3 est trop juste à l'avant (paroi de 6,7 mm).
- 4 patins caoutchouc dans des lamages de Ø 10 × 1 mm près des coins [H] (photo du dessous).

## À valider sur prototype (MDF ou impression 3D)
1. L'épaisseur réelle des joints et de la mousse que tu achètes : elle déplace les cotes 7,1 / 11,6.
2. La hauteur du dessus du cadre par rapport à tes keycaps.
3. Le passage de ton câble USB‑C.

## Variante : reconstitution du boîtier alu d'origine
Plan : `cornelius-original-alu-vue-dessus.svg` / `.dxf` (mêmes calques, même empilement vertical).
- Contour = plaque sans languettes décalée de 5,15 mm, soit **283,5 × 116,5 mm**. Le plan d'origine indique 118,5 mm : les 2 mm d'écart viennent probablement d'un mur arrière plus épais autour de l'USB [H], ou d'une projection différente.
- Parois de **3,7 à 4,5 mm** à l'emplacement des vis : ça convient à de l'alu taraudé (vis M2), pas à des inserts dans le bois.
- Hauteur avant de 17,7 mm, donc un fond d'environ 2,6 mm à l'avant. Mur arrière d'environ 6,3 mm au droit de l'USB.
- Les positions des vis sont déduites (entre les languettes), pas relevées sur la pièce réelle [H].

## Fichiers
- `2d/` : vues de dessus 1:1 en DXF et SVG (bois et reconstitution de l'alu d'origine), un calque par élément.
- `3d/` : `*-bac` et `*-cadre` en STEP et STL, plus `*-assemblage.step` avec la plaque et le PCB en référence. L'origine est au centre du bord avant, sur le plan de la table. L'inclinaison de 6,5° est déjà appliquée.
- `scripts/` : régénération (Python : shapely, svgelements, ezdxf, cadquery).
  - `python3 geo.py`
  - `EXTRA=3 PKL=/tmp/w/bois.pkl python3 plan.py` (version bois) ; `EXTRA=0 PKL=/tmp/w/alu.pkl OUT=... python3 plan.py` (version alu)
  - `python3 model3d.py bois 4` / `python3 model3d.py alu 2.6` (le second argument est l'épaisseur du fond à l'avant)
  - Les chemins `/tmp/w` et `/mnt/project-files` sont codés en dur dans les scripts : adapte-les à ton poste.

## Modèle 3D – détails
- Vis : trou de passage Ø 2,8 dans le bac ; dans le cadre, trou Ø 3,6 × 6 mm pour un insert M2,5.
- Lamages des patins : Ø 10 × 1 mm.
- Encoche USB : 13 mm de large, de z = −2,1 jusqu'au plan de joint.
- Vérification : aucune interférence entre la plaque ou le PCB et les pièces du boîtier.
- La profondeur de la version alu une fois inclinée (≈ 119 mm) est proche des 118,5 mm du plan d'origine.
