# 05 - Widgets

[Sommaire](README.md) · Précédent : [GuiObject](04-guiobject.md) · Suivant : [Modificateurs](06-modificateurs.md)

Chaque widget a **en plus** toutes les propriétés de [`GuiObject`](04-guiobject.md). Seuls les ajouts et les valeurs différentes sont listés ici.

## Lequel choisir ?

| Besoin | Widget |
| --- | --- |
| Un panneau, un fond, un groupe | [`Frame`](#frame) |
| Un contenu plus grand que la place disponible | [`ScrollingFrame`](#scrollingframe) |
| Afficher du texte | [`TextLabel`](#textlabel) |
| Un bouton avec du texte / une image / les deux | [`TextButton`](#textbutton) / [`ImageButton`](#imagebutton) / [`ImageTextButton`](#imagetextbutton) |
| Saisir du texte | [`TextBox`](#textbox) |
| Afficher une image | [`ImageLabel`](#imagelabel) |
| La racine de tout cela | [`ScreenGui`](10-application.md#screengui) |

## Frame

Un rectangle. N'ajoute aucune propriété : c'est un `GuiObject` au fond opaque (`BackgroundTransparency = 0`) et `Active = True`.

Comme une `Frame` est active, elle **bloque les clics** vers ce qu'elle recouvre. Pour un groupe purement décoratif, mettre `Active=False`.

## TextLabel

Du texte non modifiable par l'utilisateur. `Active = False` : les clics passent à travers.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Text` | `"Label"` | Converti en `str`. `\n` = retour à la ligne |
| `TextColor3` | `(0, 0, 0)` | Couleur |
| `TextSize` | `20` | Taille de police |
| `TextTransparency` | `0.0` | |
| `FontName` | `None` | Chemin d'un `.ttf` ; `None` = police par défaut de pygame |
| `TextXAlignment` | `"center"` | `"left"`, `"center"`, `"right"` |
| `TextYAlignment` | `"center"` | `"top"`, `"center"`, `"bottom"` |
| `TextWrapped` | `False` | Retour à la ligne automatique |
| `TextTruncate` | `"none"` | `"atend"` ajoute `...` si le texte dépasse |
| `TextScaled` | `False` | Choisit la plus grande police qui tient (1 à 100, ou [`UITextSizeConstraint`](06-modificateurs.md#uitextsizeconstraint)) ; `TextSize` est alors ignorée |
| `TextBounds` | lecture seule | Taille en pixels du texte affiché (`Vector2`) |

Signal : `TextChanged(NouveauTexte)`.

Sans `TextWrapped`, `TextTruncate` ni `TextScaled`, un texte trop long **dépasse** de l'objet. Le fond est blanc opaque : mettre `BackgroundTransparency=1` pour ne voir que le texte.

## Boutons

`TextButton`, `ImageButton` et `ImageTextButton` partagent `ButtonMixin` :

| Propriété | Défaut | Description |
| --- | --- | --- |
| `AutoButtonColor` | `True` | Assombrit de 15 % au survol, 30 % à l'appui |
| `Active` | `True` | `False` désactive le bouton : il laisse passer les clics |

| Signal | Quand |
| --- | --- |
| `MouseButton1Down` | Appui du bouton gauche |
| `MouseButton1Up` | Relâchement, **même en dehors** du bouton |
| `MouseButton1Click` | Relâchement **sur** le bouton |
| `Activated` | Juste après `MouseButton1Click` |
| `MouseButton2Down`, `MouseButton2Up`, `MouseButton2Click` | Pareil avec le bouton droit |

Aucun ne transmet d'argument. Le bouton du milieu n'a pas de signal dédié : utiliser `InputBegan` et tester `Event.button == 2`.

### TextButton

`TextLabel` + `ButtonMixin`, sans autre ajout. Son texte par défaut est `"Label"`.

### ImageButton

`ImageLabel` + `ButtonMixin`.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `HoverImage` | `None` | Image au survol |
| `PressedImage` | `None` | Image à l'appui |

Dès que l'une des deux est définie, `AutoButtonColor` n'assombrit plus l'image, seulement le fond.

### ImageTextButton

`ImageButton` + `TextLabel` : toutes les propriétés des deux.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Text` | `"Button"` | |
| `ScaleType` | `"fit"` | |
| `ImageAlignment` | `"left"` | `"left"`, `"right"` : icône carrée à côté du texte ; `"background"` : image derrière le texte |
| `ImageTextSpacing` | `6` | Pixels entre icône et texte |

## ImageLabel

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Image` | `None` | Chemin (`str`, `Path`) ou `pygame.Surface`. Fichier absent = erreur immédiate |
| `ImageColor3` | `(255, 255, 255)` | Teinte multipliée ; blanc = aucune |
| `ImageTransparency` | `0.0` | |
| `ScaleType` | `"stretch"` | Voir ci-dessous |

| `ScaleType` | Proportions | Résultat |
| --- | --- | --- |
| `"stretch"` | Déformées | Remplit exactement |
| `"fit"` | Gardées | Entière, avec des bandes vides |
| `"crop"` | Gardées | Remplit, coupe ce qui dépasse |

`ReloadImage()` recharge l'image : à appeler si le fichier a changé sur le disque ou si la `Surface` a été redessinée.

```python
import pygame
from pygame_easy_gui import ImageLabel, Udim2

Dessin = pygame.Surface((32, 32), pygame.SRCALPHA)
pygame.draw.circle(Dessin, (255, 200, 0), (16, 16), 16)

Piece = ImageLabel.New(Image=Dessin, Size=Udim2(0, 64, 0, 64), ScaleType="fit", BackgroundTransparency=1)
Dessin.fill((0, 0, 0, 0))
Piece.ReloadImage()          # la Surface a changé
```

## TextBox

Champ de saisie, dérivé de `TextLabel`. Doit être dans un `ScreenGui` pour recevoir le clavier.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Text` | `""` | Contenu |
| `TextXAlignment` | `"left"` | |
| `PlaceholderText` | `""` | Affiché quand le champ est vide |
| `PlaceholderColor3` | `(150, 150, 150)` | |
| `ClearTextOnFocus` | `False` | Vide le champ à la prise de focus |
| `MultiLine` | `False` | Entrée ajoute une ligne au lieu de valider |
| `TextEditable` | `True` | `False` = lecture seule, sélection et copie possibles |
| `MaxLength` | `0` | Nombre maximal de caractères saisis ; `0` = illimité |
| `CursorPosition` | `0` | Index du curseur |
| `CursorColor3` | `None` | `None` = `TextColor3` |
| `SelectionStart` | `-1` | Autre bout de la sélection ; `-1` = aucune |
| `SelectionColor3` | `(70, 120, 200)` | |
| `SelectionEnabled`, `CopyEnabled`, `CutEnabled`, `PasteEnabled` | `True` | Autorisent chaque action |

| Signal | Arguments | Quand |
| --- | --- | --- |
| `Focused` | | Le champ prend le focus |
| `FocusLost` | `(EnterPressed)` | Il le perd ; `True` si c'est par Entrée |
| `TextChanged` | `(NouveauTexte)` | À chaque modification, saisie ou par le code |

| Méthode | Description |
| --- | --- |
| `CaptureFocus()` | Prend le focus ; `RuntimeError` hors d'un `ScreenGui` |
| `ReleaseFocus(EnterPressed=False)` | Rend le focus |
| `IsFocused()` | A-t-il le focus ? |
| `SelectAll()`, `ClearSelection()` | Sélection |
| `GetSelection()` | `(début, fin)` ou `None` |
| `GetSelectedText()` | Texte sélectionné |
| `Copy()`, `Cut()`, `Paste()` | Renvoient `True` si l'action a eu lieu |

| Raccourci | Action |
| --- | --- |
| ← → (+ Ctrl) | Caractère par caractère (mot par mot) |
| ↑ ↓ | Changer de ligne, si `MultiLine` |
| Home / End (+ Ctrl) | Début / fin de ligne (du texte) |
| Maj + déplacement, glisser, Maj + clic | Sélectionner |
| Double-clic, Ctrl + A | Mot, tout |
| Ctrl + C / X / V | Copier, couper, coller |
| Backspace / Suppr (+ Ctrl) | Effacer un caractère (un mot) |
| Entrée | Valider, ou nouvelle ligne si `MultiLine` |
| Échap | Rendre le focus |

`TextWrapped`, `TextTruncate`, `TextScaled` et `TextTransparency`, hérités de `TextLabel`, **n'ont pas d'effet** sur une `TextBox` : un texte trop long défile pour garder le curseur visible.

```python
from pygame_easy_gui import ScreenGui, TextBox, Udim2

Gui = ScreenGui()
Pseudo = TextBox.New(Gui, PlaceholderText="Ton pseudo...", Size=Udim2(0, 250, 0, 36), MaxLength=16)

def Valider(EnterPressed):
    if EnterPressed:
        print("Bonjour", Pseudo.Text)

Pseudo.FocusLost.Connect(Valider)
Pseudo.CaptureFocus()
```

## ScrollingFrame

Une `Frame` dont les enfants vivent dans un **canvas** plus grand qu'elle. `ClipsDescendants = True`.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `CanvasSize` | `Udim2(0, 0, 2, 0)` | Taille du canvas, relative à la frame, jamais plus petite qu'elle |
| `AutomaticCanvasSize` | `"none"` | `"x"`, `"y"`, `"xy"` : agrandit le canvas pour contenir les enfants |
| `CanvasPosition` | `Vector2(0, 0)` | Défilement en pixels |
| `AbsoluteCanvasSize` | lecture seule | Taille réelle du canvas (`pygame.Vector2`) |
| `ScrollingDirection` | `"xy"` | `"x"`, `"y"`, `"xy"` |
| `ScrollingEnabled` | `True` | Autorise la **molette** (les barres restent utilisables) |
| `ScrollStep` | `40` | Pixels par cran |
| `ScrollBarThickness` | `8` | `0` = pas de barre |
| `ScrollBarImageColor3` | `(120, 120, 120)` | |
| `ScrollBarImageTransparency` | `0.0` | |

La recette habituelle d'une liste : `UIListLayout` + `AutomaticCanvasSize="y"` + `CanvasSize` nul.

```python
from pygame_easy_gui import ScrollingFrame, TextButton, UIListLayout, UIPadding, Udim, Udim2, Vector2

Liste = ScrollingFrame.New(Size=Udim2(0, 300, 0, 200), CanvasSize=Udim2(0, 0, 0, 0), AutomaticCanvasSize="y")
Liste.AddChild(UIListLayout(Padding=Udim(0, 4)))
Liste.AddChild(UIPadding(PaddingRight=Udim(0, 12)))      # place pour la barre

for i in range(20):
    TextButton.New(Liste, Text=f"Élément {i}", Size=Udim2(1, 0, 0, 30), LayoutOrder=i)

Bas = Liste.AbsoluteCanvasSize.y - Liste.GetAbsSize().y
Liste.CanvasPosition = Vector2(0, Bas)                   # défiler tout en bas
```

- La valeur de `CanvasPosition` n'est pas corrigée si elle est hors limites, mais l'affichage, lui, est borné.
- Quand la frame ne peut pas défiler, la molette remonte à la `ScrollingFrame` parente.
- Si seul le défilement horizontal est possible, la molette verticale défile horizontalement.
