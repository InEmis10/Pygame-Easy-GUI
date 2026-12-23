# 12 - Créer un composant

[Sommaire](README.md) · Précédent : [Rendu](11-rendu.md) · Suivant : [Recettes](13-recettes.md)

## Assembler avant d'hériter

Souvent, une fonction qui assemble des widgets existants suffit :

```python
from pygame_easy_gui import Frame, TextLabel, UICorner, Udim2

def CreerCarte(Parent, Titre):
    Carte = Frame.New(Parent, Size=Udim2(0, 200, 0, 120))
    Carte.AddChild(UICorner())
    TextLabel.New(Carte, Name="Titre", Text=Titre, Size=Udim2(1, 0, 0, 30), BackgroundTransparency=1)
    return Carte
```

Hériter devient utile pour un **dessin** ou un **comportement** nouveau.

## Un widget dessiné

```python
import pygame
from pygame_easy_gui import GuiObject, Udim2

class Jauge(GuiObject):
    def __init__(self):
        super().__init__()                 # toujours en premier
        self.Name = "Jauge"
        self.BackgroundColor3 = (50, 50, 50)
        self.BackgroundTransparency = 0
        self.Ratio = 0.5                   # propriété publique : redessin et Changed automatiques
        self.FillColor3 = (80, 200, 120)

    def _Draw(self, Surface):
        self._DrawBackground(Surface)      # fond, bordure, UICorner, UIStroke
        Rect = self.GetRect()
        Rect.width = int(Rect.width * min(max(self.Ratio, 0), 1))
        pygame.draw.rect(Surface, self.FillColor3, Rect)

Vie = Jauge.New(Size=Udim2(0, 200, 0, 20), Ratio=0.8)
Vie.Ratio = 0.3                            # redessinée
```

`Ratio` est aussitôt utilisable avec `New`, `TweenService` et `GetPropertyChangedSignal`.

Le constructeur doit fonctionner **sans argument** pour que `New` marche.

## Un bouton

`ButtonMixin` apporte les signaux de clic et l'assombrissement. Le placer **avant** la classe de base :

```python
from pygame_easy_gui import ButtonMixin, Frame, LazySignal, FireLazy

class CaseACocher(ButtonMixin, Frame):
    Toggled = LazySignal()                 # (Coche)

    def __init__(self):
        super().__init__()
        self.Name = "CaseACocher"
        self.Checked = False
        self.MouseButton1Click.Connect(self.Basculer)

    def Basculer(self):
        self.Checked = not self.Checked
        FireLazy(self, "Toggled", self.Checked)

    def _GetBackgroundColor(self):
        return self._ApplyAutoColor((80, 200, 120) if self.Checked else (90, 90, 90))

Case = CaseACocher()
Case.Toggled.Connect(lambda Coche: print("Cochée :", Coche))
Case.Basculer()
```

## Méthodes à redéfinir

| Méthode | Rôle |
| --- | --- |
| `_Draw(Surface)` | Dessiner l'objet |
| `_DrawOverlay(Surface)` | Dessiner par-dessus les enfants |
| `_Update(Dt)` | Logique à chaque tour (si visible) |
| `_GetBackgroundColor()` | Couleur de fond selon l'état |
| `_GetDrawBounds()` | Zone touchée, si `_Draw` **dépasse** de `GetRect()` |
| `_OnMouseDown(Button, Pos)` | Appui (1 gauche, 2 milieu, 3 droit) |
| `_OnMouseUp(Button, Pos, IsOver)` | Relâchement ; `IsOver` = encore sur l'objet |
| `_OnMouseDrag(Pos)` | Souris déplacée, bouton enfoncé |
| `_OnMouseWheel(X, Y)` | Renvoyer `True` si la molette est utilisée, sinon elle remonte |
| `_CapturesPoint(Pos)` | `True` = prend le clic même si un enfant est dessus |
| `_OnFocus()`, `_OnFocusLost(EnterPressed)` | Focus clavier |
| `_OnKeyDown(Event)`, `_OnTextInput(Text)` | Clavier, avec le focus |

- Pour recevoir la souris : `self.Active = True`.
- Pour recevoir le clavier : `_CanFocus = True` au niveau de la classe.
- Redéfinir une méthode de `ButtonMixin` (`_OnMouseDown`, `_OnMouseUp`) : appeler `super()`, sinon les signaux de clic disparaissent.
- État utile en lecture : `self._Hovering`, `self._Pressed`.

## Attributs privés et redessin

Un attribut public (`self.Ratio`) redessine toujours. Un attribut privé (`self._Etat`) jamais, sauf s'il est déclaré :

```python
from pygame_easy_gui import Frame

class Panneau(Frame):
    _RenderAttributes = Frame._RenderAttributes | {"_Etat"}
```

Reprendre l'ensemble du parent (`Frame._RenderAttributes | ...`) est important : pour un bouton, il contient déjà `_Hovering` et `_Pressed`. Autre solution, appeler `self._MarkRenderDirty()`.

## Un objet qui se glisse

```python
from pygame_easy_gui import Frame, Udim2

class FrameDeplacable(Frame):
    def __init__(self):
        super().__init__()
        self._Prise = None

    def _OnMouseDown(self, Button, Pos):
        if Button == 1:
            self._Prise = (Pos.x, Pos.y, self.Position)

    def _OnMouseDrag(self, Pos):
        if self._Prise is not None:
            X, Y, Depart = self._Prise
            self.Position = Depart + Udim2.fromOffset(Pos.x - X, Pos.y - Y)

    def _OnMouseUp(self, Button, Pos, IsOver):
        if Button == 1:
            self._Prise = None
```

## Un layout

Hériter de `UILayout` et renvoyer, dans `_Compute`, les positions (relatives à la zone de contenu) et la taille occupée :

```python
import pygame
from pygame_easy_gui import Frame, Udim2
from pygame_easy_gui.components import UILayout

class UIEscalier(UILayout):
    def __init__(self, **Properties):
        super().__init__()
        self.Pas = 20
        self._ApplyProperties(Properties)

    def _Compute(self, Parent, ContentSize):
        Positions, Fin = {}, pygame.Vector2(0, 0)
        for i, Enfant in enumerate(self._GetSortedChildren(Parent)):
            Taille = Enfant._ComputeSize(ContentSize)
            Positions[Enfant] = (i * self.Pas, i * self.Pas)
            Fin.x = max(Fin.x, i * self.Pas + Taille.x)
            Fin.y = max(Fin.y, i * self.Pas + Taille.y)
        return Positions, Fin

Zone = Frame.New(Size=Udim2(0, 300, 0, 300))
Zone.AddChild(UIEscalier(Pas=30))
Marches = [Frame.New(Zone, Size=Udim2(0, 50, 0, 20)) for _ in range(3)]
print(Marches[2].GetAbsPosition())         # 60, 60
```

Un autre modificateur, sur la base de `UIComponent`, n'a d'effet que si un widget le lit avec `self.GetComponent(MonModificateur)`.
