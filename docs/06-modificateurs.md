# 06 - Modificateurs (UI…)

[Sommaire](README.md) · Précédent : [Widgets](05-widgets.md) · Suivant : [Événements](07-evenements.md)

Un modificateur (`UIComponent`) ne se dessine pas : attaché à un widget, il change son comportement ou son apparence.

```python
from pygame_easy_gui import Frame, UICorner, UIStroke, Udim

Carte = Frame()
Carte.AddChild(UICorner(CornerRadius=Udim(0, 12)))   # propriétés au constructeur
Contour = UIStroke(Thickness=2)
Contour.Parent = Carte                               # autre écriture
Contour.Color = (255, 0, 0)                          # la carte se redessine toute seule
Contour.Destroy()                                    # retire le contour
```

Règles communes :
- membres : `Name`, `Parent`, `Destroy()` (détache ; le modificateur reste réutilisable) ;
- un modificateur n'a **qu'un parent** : l'ajouter ailleurs le retire du premier. Il en faut un par widget ;
- si deux modificateurs du même type sont attachés, **seul le premier compte** (`UIListLayout` et `UIGridLayout` sont du même type : des layouts) ;
- une propriété inconnue au constructeur lève `AttributeError` ;
- pas de signal `Changed`, d'attributs ni de tags, mais [`TweenService`](09-services.md#tweenservice) peut les animer.

## Layouts

Ils placent les enfants **visibles**. `Position` et `AnchorPoint` des enfants sont alors ignorés.

Propriétés communes :

| Propriété | Défaut | Description |
| --- | --- | --- |
| `SortOrder` | `"layoutorder"` | Tri par `LayoutOrder`, ou `"name"` |
| `HorizontalAlignment` | `"left"` | `"left"`, `"center"`, `"right"` |
| `VerticalAlignment` | `"top"` | `"top"`, `"center"`, `"bottom"` |
| `AbsoluteContentSize` | lecture seule | Place occupée en pixels (`pygame.Vector2`) |

À `LayoutOrder` égal, l'ordre est celui de `Children` : par `ZIndex`, puis ordre d'ajout.

### UIListLayout

Empile les enfants, qui gardent leur `Size`.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `FillDirection` | `"vertical"` | ou `"horizontal"` |
| `Padding` | `Udim(0, 0)` | Espace entre deux enfants |
| `Wraps` | `False` | Passe à la ligne / colonne suivante faute de place |

### UIGridLayout

Range en grille. **Tous les enfants prennent la taille `CellSize`**, leur `Size` est ignorée.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `CellSize` | `Udim2(0, 100, 0, 100)` | Taille d'une cellule |
| `CellPadding` | `Udim2(0, 5, 0, 5)` | Espace entre cellules |
| `FillDirection` | `"horizontal"` | Remplit les lignes d'abord, ou `"vertical"` les colonnes |
| `FillDirectionMaxCells` | `0` | Maximum par ligne (ou colonne) ; `0` = selon la place |
| `StartCorner` | `"topleft"` | `"topright"`, `"bottomleft"`, `"bottomright"` |
| `AbsoluteCellSize` | lecture seule | Taille d'une cellule en pixels (`pygame.Vector2`) |
| `AbsoluteCellCount` | lecture seule | `Vector2(colonnes, lignes)` |

```python
from pygame_easy_gui import Frame, UIGridLayout, Udim2

Inventaire = Frame.New(Size=Udim2(0, 320, 0, 200))
Grille = UIGridLayout(CellSize=Udim2(0, 60, 0, 60))
Inventaire.AddChild(Grille)
for i in range(8):
    Frame.New(Inventaire, LayoutOrder=i)

print(Grille.AbsoluteCellCount.X, Grille.AbsoluteCellCount.Y)   # 5 2
```

## Marges et contraintes

### UIPadding

Marge intérieure : décale les enfants, mais aussi le texte et l'image du widget.

| Propriété | Défaut |
| --- | --- |
| `PaddingLeft`, `PaddingRight`, `PaddingTop`, `PaddingBottom` | `Udim(0, 0)` |

`Scale` est relatif à la largeur (gauche, droite) ou à la hauteur (haut, bas) du parent. Une taille d'enfant en `Scale` se calcule sur la zone **restante**.

### UISizeConstraint

Borne la taille du parent en **pixels**.

| Propriété | Défaut |
| --- | --- |
| `MinSize` | `Vector2(0, 0)` |
| `MaxSize` | `Vector2(inf, inf)` |

### UITextSizeConstraint

Borne la police d'un `TextLabel` (ou d'un bouton à texte) quand `TextScaled = True`. Sans effet sinon.

| Propriété | Défaut |
| --- | --- |
| `MinTextSize` | `1` |
| `MaxTextSize` | `100` |

## Apparence

### UICorner

| Propriété | Défaut | Description |
| --- | --- | --- |
| `CornerRadius` | `Udim(0, 8)` | `Scale` relatif au plus petit côté ; `Udim(0.5, 0)` = pilule ou cercle |

Arrondit le fond, la bordure et le `UIStroke`, **pas** l'image ni les enfants.

### UIStroke

Contour dessiné à l'**extérieur** du parent.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Color` | `(0, 0, 0)` | |
| `Thickness` | `1` | En pixels |
| `Transparency` | `0.0` | |
| `Enabled` | `True` | |

Il est coupé si un ancêtre a `ClipsDescendants` et que le widget touche son bord : ajouter un `UIPadding` à cet ancêtre.

### UIGradient

**Multiplie** le parent (fond, texte, image, contour) par un dégradé. Les enfants ne sont pas touchés.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Color` | blanc | `ColorSequence`, ou une couleur simple |
| `Transparency` | `0` | `NumberSequence`, ou un nombre |
| `Rotation` | `0` | Degrés, sens horaire : 0 = gauche → droite, 90 = haut → bas |
| `Offset` | `Vector2(0, 0)` | Décalage relatif à la taille du parent |
| `Enabled` | `True` | |

Comme il s'agit d'une multiplication, garder `BackgroundColor3` **blanc** pour voir les couleurs exactes du dégradé ; sur un fond noir, il est invisible.

```python
from pygame_easy_gui import Frame, UIGradient, ColorSequence, Udim2

Ciel = Frame.New(Size=Udim2(0, 400, 0, 200), BackgroundColor3=(255, 255, 255))
Ciel.AddChild(UIGradient(Color=ColorSequence((90, 160, 255), (230, 240, 255)), Rotation=90))
```
