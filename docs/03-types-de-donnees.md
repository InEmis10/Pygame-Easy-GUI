# 03 - Types de données

[Sommaire](README.md) · Précédent : [Architecture](02-architecture.md) · Suivant : [GuiObject](04-guiobject.md)

Tous ces types sauf `IntValue` sont **immuables** : on ne modifie pas une valeur, on en assigne une nouvelle. C'est ce qui permet à la lib de savoir qu'il faut redessiner.

```python
from pygame_easy_gui import Frame, Udim2

F = Frame()
F.Size = Udim2(0, 100, 0, 50)
# F.Size.X = ...                                  -> AttributeError
F.Size = F.Size + Udim2.fromOffset(20, 0)         # correct
```

## Udim et Udim2

Une longueur en deux parties : `Scale` (fraction du parent) + `Offset` (pixels).

- `Udim(Scale, Offset)` : une dimension. Sert aux marges, aux rayons, aux espacements.
- `Udim2(ScaleX, OffsetX, ScaleY, OffsetY)` : deux dimensions. Sert à `Position` et `Size`.

> pixels = `Scale` × taille du parent + `Offset`

| Écriture | Sens, dans un parent de 400 × 300 |
| --- | --- |
| `Udim2(0, 200, 0, 50)` | 200 × 50 px, fixe |
| `Udim2(1, 0, 1, 0)` | Tout le parent : 400 × 300 |
| `Udim2(0.5, 0, 0, 40)` | Moitié de la largeur, 40 px de haut : 200 × 40 |
| `Udim2(1, -20, 0, 40)` | Toute la largeur moins 20 px : 380 × 40 |

| Membre | Description |
| --- | --- |
| `Udim.Scale`, `Udim.Offset` | Les deux nombres |
| `Udim2.X`, `Udim2.Y` | Deux `Udim` (`Obj.Size.X.Offset`) |
| `Udim2(UdimX, UdimY)` | Construction à partir de deux `Udim` |
| `Udim2.fromOffset(X, Y)`, `Udim2.fromScale(X, Y)` | Raccourcis pixels / échelle |
| `+`, `-`, `-U`, `* nombre`, `==` | Opérations |
| `Udim.lerp(Autre, Alpha)`, `Udim2.Lerp(Autre, Alpha)` | Interpolation (attention à la casse, différente) |

`Udim()` vaut `Udim(0, 0)`, mais `Udim2()` sans argument est refusé.

## Vector2

`Vector2(X, Y)` : un couple de nombres. Sert à `AnchorPoint`, `CanvasPosition`, `MinSize`, `Offset`.

Opérations : `+`, `-`, `==`. Il n'y a pas de multiplication.

> **Ne pas confondre** avec `pygame.Vector2`, dont les champs sont en minuscules. `GetAbsPosition()`, `GetAbsSize()`, `AbsoluteCanvasSize`, `AbsoluteContentSize`, `AbsoluteCellSize` et `InputObject.Position` renvoient un `pygame.Vector2` (`.x`, `.y`) ; `TextBounds` et `AbsoluteCellCount` un `Vector2` de la lib (`.X`, `.Y`).

## Color3

Une couleur RVB de 0 à 255. `Color3` **est un tuple** : partout où la lib attend une couleur, `(255, 0, 0)` marche aussi.

| Membre | Description |
| --- | --- |
| `Color3(R, G, B)` | Arrondit ; `ValueError` hors de 0 - 255 |
| `Color3.fromRGB(R, G, B)` (alias `fromRgb`) | Identique |
| `Color3.fromHex("#ff8800")` | Accepte aussi `"ff8800"` et `"#f80"` |
| `Color3.fromHSV(H, S, V)` | Valeurs de 0 à 1 |
| `.R`, `.G`, `.B` | Composantes |
| `.ToHex()`, `.ToHSV()` | Conversions |
| `.ToPygame()` | Tuple simple (ancienne API) |
| `.Lerp(Autre, Alpha)` | Mélange de deux couleurs |

```python
from pygame_easy_gui import Color3

Bleu = Color3.fromHex("#4682c8")
Clair = Bleu.Lerp(Color3(255, 255, 255), 0.3)
print(Bleu.R, Clair.ToHex())
```

## ColorSequence et NumberSequence

Une valeur qui varie de `Time = 0` à `Time = 1`. Utilisées par [`UIGradient`](06-modificateurs.md#uigradient).

```python
from pygame_easy_gui import (ColorSequence, ColorSequenceKeypoint, NumberSequence, NumberSequenceKeypoint)

Uni = ColorSequence((255, 0, 0))
Degrade = ColorSequence((255, 0, 0), (0, 0, 255))
Drapeau = ColorSequence([
    ColorSequenceKeypoint(0, (0, 85, 164)),
    ColorSequenceKeypoint(0.5, (255, 255, 255)),
    ColorSequenceKeypoint(1, (239, 65, 53)),
])
Fondu = NumberSequence([NumberSequenceKeypoint(0, 0), NumberSequenceKeypoint(1, 1)])

print(Degrade.Evaluate(0.5))      # (127.5, 0.0, 127.5)
```

| Membre | Description |
| --- | --- |
| `.Keypoints` | Tuple des points, triés par `Time` |
| `.Evaluate(Time)` | Valeur interpolée |
| `Keypoint.Time`, `Keypoint.Value` | Position (0 à 1) et valeur du point |

## IntValue

Un entier **observable**, indépendant de l'interface : pratique pour un score ou des points de vie.

```python
from pygame_easy_gui import IntValue, TextLabel

Score = IntValue(0)
Affichage = TextLabel.New(Text="Score : 0")

def Actualiser(Nouveau):
    Affichage.Text = f"Score : {Nouveau}"

Score.Changed.Connect(Actualiser)
Score.Value += 10                 # Affichage.Text vaut "Score : 10"
```

| Membre | Description |
| --- | --- |
| `.Value` | Lire ou écrire ; `TypeError` si ce n'est pas un `int` |
| `.Changed` | Signal `(NouvelleValeur)`, seulement si la valeur change |
| `+`, `-`, `*` | Renvoient un `int` ordinaire |

`Score == 10` est toujours faux : comparer `Score.Value == 10`. De même, écrire `Score.Value += 1`, car `Score += 1` remplacerait l'`IntValue` par un `int`.
