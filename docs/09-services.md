# 09 - Services

[Sommaire](README.md) · Précédent : [Attributs et tags](08-attributs-et-tags.md) · Suivant : [Application](10-application.md)

Un service est un outil global : on l'utilise directement (`TweenService.Create(...)`), sans en créer d'instance.

| Service | Rôle | Avance grâce à |
| --- | --- | --- |
| [`TweenService`](#tweenservice) | Animer des propriétés | `Application`, ou `ScreenGui.Update()` |
| [`TimeService`](#timeservice) | Appeler une fonction plus tard | `Application`, ou `ScreenGui.Update()` |
| [`UserInputService`](#userinputservice) | Clavier et souris, globalement | `Application` uniquement, pour ses signaux |
| [`CollectionService`](08-attributs-et-tags.md#tags) | Retrouver les objets par tag | — |
| [`Clipboard`](#clipboard) | Presse-papiers | — |

## TweenService

Fait passer des propriétés de leur valeur actuelle à une valeur cible.

```python
from pygame_easy_gui import TweenService, TweenInfo, Frame, Udim2, Color3

Panneau = Frame.New(Size=Udim2(0, 100, 0, 100))

Anim = TweenService.Create(
    Panneau,
    TweenInfo(0.5, "quad", "out"),
    {"Position": Udim2(0, 300, 0, 0), "BackgroundColor3": Color3(255, 80, 80)},
)
Anim.Completed.Connect(lambda Etat: print("Fini :", Etat))
Anim.Play()                     # sans Play(), rien ne se passe
```

### TweenInfo

| Paramètre | Défaut | Description |
| --- | --- | --- |
| `Time` | `1.0` | Durée en secondes |
| `EasingStyle` | `"quad"` | Courbe, voir ci-dessous |
| `EasingDirection` | `"out"` | `"in"` accélère, `"out"` ralentit, `"inout"` fait les deux |
| `RepeatCount` | `0` | Répétitions **en plus** de la première ; `-1` = sans fin |
| `Reverses` | `False` | Revient au départ à chaque répétition (double la durée) |
| `DelayTime` | `0.0` | Attente avant de commencer |

Immuable, donc à définir une fois et à partager entre plusieurs tweens.

| Style | Allure |
| --- | --- |
| `linear` | Vitesse constante |
| `sine`, `quad`, `cubic`, `quart`, `quint` | De plus en plus marquée |
| `exponential`, `circular` | Très marquée |
| `back` | Dépasse la cible puis revient |
| `elastic` | Oscille comme un ressort |
| `bounce` | Rebondit |

La fonction `Ease(Alpha, Style, Direction)` de `pygame_easy_gui.services.Easing` donne la courbe seule.

### Tween

| Membre | Description |
| --- | --- |
| `Play()` | Démarre, reprend après `Pause()`, ou recommence s'il est terminé |
| `Pause()` | Suspend |
| `Cancel()` | Arrête ; les propriétés **gardent leur valeur du moment** |
| `Completed` | Signal `(PlaybackState)` : `"Completed"` ou `"Cancelled"` |
| `PlaybackState` | `"Begin"`, `"Delayed"`, `"Playing"`, `"Paused"`, `"Completed"`, `"Cancelled"` |
| `Instance`, `TweenInfo` | Objet animé et paramètres |

| Méthode du service | Description |
| --- | --- |
| `Create(Objet, TweenInfo, Cibles)` | Prépare un tween |
| `GetPlayingTweens(Objet=None)` | Tweens en cours |
| `Step()` | Fait avancer (seulement sans `Application` ni `ScreenGui`) |

- **Animables** : nombres, `Udim`, `Udim2`, `Vector2`, couleurs, booléens (changés à la fin). La cible doit être du même type que la valeur actuelle.
- Fonctionne sur les widgets, les modificateurs (`UIGradient.Offset`) et tout objet Python ayant l'attribut.
- Un nouveau tween sur une propriété déjà animée **annule entièrement** l'ancien, y compris ses autres propriétés.
- Un tween sans fin empêche `Application` de se mettre en veille : le `Cancel()` quand il n'est plus visible.

## TimeService

Appelle une fonction plus tard, **sans bloquer** : ne jamais utiliser `time.sleep()`, qui fige la fenêtre.

```python
from pygame_easy_gui import TimeService

TimeService.Delay(2, print, "2 secondes plus tard")

Horloge = TimeService.Every(1, lambda: print("tic"))
TimeService.Delay(5, Horloge.Cancel)
```

| Méthode | Description |
| --- | --- |
| `Delay(Secondes, Fonction, *Args)` | Une fois. `0` = au prochain tour |
| `Every(Secondes, Fonction, *Args)` | En boucle, jusqu'à `Cancel()`. Strictement positif |
| `GetActiveTimers()` | Minuteurs en cours |
| `GetNextDeadline()` | Prochaine échéance, sur l'horloge `TimeService.Clock` |
| `Step()` | Fait avancer (seulement sans `Application` ni `ScreenGui`) |

`Delay` et `Every` renvoient un **`Timer`** :

| Membre | Description |
| --- | --- |
| `Cancel()` | Arrête |
| `Active` | `False` une fois annulé ou terminé |
| `Cancelled` | A-t-il été annulé ? |
| `Deadline`, `Interval`, `Callback`, `Args` | Détails (`Interval` = 0 pour un `Delay`) |

- Les fonctions tournent dans la boucle principale : elles peuvent modifier la GUI sans risque.
- Après un blocage, un `Every` en retard n'est appelé qu'une fois, sans rafale.
- **Détruire un widget n'arrête pas ses minuteurs** : les annuler soi-même.

`TweenService.Clock` et `TimeService.Clock` sont remplaçables, pour des tests ou un ralenti.

## UserInputService

Toutes les entrées de la fenêtre, où que soit la souris et quel que soit le focus. Idéal pour les raccourcis. Aussi accessible par `App.UserInputService`.

```python
import pygame
from pygame_easy_gui import UserInputService, UserInputType, KeyCode

def Appui(Input, GameProcessed):
    if GameProcessed:
        return                                  # déjà utilisé par la GUI (saisie, bouton...)
    if Input.UserInputType != UserInputType.Keyboard:
        return
    if Input.KeyCode == KeyCode.S and Input.IsModifierDown(pygame.KMOD_CTRL):
        print("Ctrl + S")

Lien = UserInputService.InputBegan.Connect(Appui)
Lien.Disconnect()                               # le service est global : couper quand c'est fini
```

| Signal `(InputObject, GameProcessed)` | Contenu |
| --- | --- |
| `InputBegan` | Touche ou bouton enfoncé, fenêtre qui prend le focus |
| `InputChanged` | Mouvement, molette, texte saisi, composition IME |
| `InputEnded` | Touche ou bouton relâché, fenêtre qui perd le focus |

`GameProcessed` vaut `True` quand la GUI a consommé l'événement.

| Méthode | Description |
| --- | --- |
| `IsKeyDown(KeyCode.W)` | La touche est-elle enfoncée ? |
| `IsMouseButtonPressed(UserInputType.MouseButton1)` | Le bouton est-il enfoncé ? |
| `GetMouseLocation()` | Position de la souris (`pygame.Vector2`) |

> **Dans une boucle maison**, ces trois méthodes marchent, mais les **signaux ne se déclenchent pas** : seule `Application` les alimente. Utiliser alors les événements renvoyés par `Gui.HandleEvents()`.

### InputObject

| Champ | Description |
| --- | --- |
| `UserInputType` | Nature de l'entrée |
| `UserInputState` | `Begin`, `Change`, `End` |
| `KeyCode` | Touche ; `KeyCode.Unknown` hors clavier |
| `Position` | Position de la souris (`pygame.Vector2`) |
| `Delta` | Déplacement de la souris, ou crans de molette (`Delta.y > 0` = vers le haut) |
| `Text` | Texte, pour `TextInput` et `InputMethod` |
| `Modifiers` | Masque `pygame.KMOD_...` |
| `Event` | Événement pygame d'origine |
| `IsModifierDown(Masque)` | Ex. `pygame.KMOD_SHIFT` |

### UserInputType

| Valeur | Entrée |
| --- | --- |
| `MouseButton1`, `MouseButton2`, `MouseButton3` | Gauche, **droit**, **milieu** (pygame numérote 1, 3, 2) |
| `MouseMovement`, `MouseWheel` | Mouvement, molette |
| `Keyboard` | Touche |
| `TextInput`, `InputMethod` | Texte saisi, composition IME |
| `Focus` | Focus de la fenêtre |
| `Touch`, `Accelerometer`, `Gyro`, `Gamepad1` à `Gamepad8`, `None_` | **Définis mais jamais émis** pour l'instant |

`UserInputState` contient aussi `Cancel` et `None_`, jamais émis non plus.

### KeyCode

Les valeurs sont celles de pygame (`KeyCode.A == pygame.K_a`), donc comparables à `Event.key`.

| Groupe | Noms |
| --- | --- |
| Lettres, chiffres | `A` à `Z`, `Zero` à `Nine` |
| Fonctions | `F1` à `F15` |
| Pavé numérique | `KeypadZero` à `KeypadNine`, `KeypadPlus`, `KeypadMinus`, `KeypadMultiply`, `KeypadDivide`, `KeypadEnter`, `KeypadPeriod`, `KeypadEquals` |
| Navigation | `Up`, `Down`, `Left`, `Right`, `Home`, `End`, `PageUp`, `PageDown` |
| Édition | `Return`, `Escape`, `Space`, `Tab`, `Backspace`, `Delete`, `Insert` |
| Modificateurs | `LeftShift`, `RightShift`, `LeftControl`, `RightControl`, `LeftAlt`, `RightAlt`, `LeftSuper`, `RightSuper`, `Mode` |
| Verrouillage | `CapsLock`, `NumLock`, `ScrollLock` |
| Symboles | `Ampersand`, `Asterisk`, `At`, `Backquote`, `Backslash`, `Caret`, `Colon`, `Comma`, `Dollar`, `Equals`, `Euro`, `Exclaim`, `GreaterThan`, `Hash`, `LeftBracket`, `LeftParenthesis`, `LessThan`, `Minus`, `Percent`, `Period`, `Plus`, `Question`, `Quote`, `QuotedDouble`, `RightBracket`, `RightParenthesis`, `Semicolon`, `Slash`, `Underscore` |
| Système | `AppBack`, `Break`, `Clear`, `CurrencySubUnit`, `CurrencyUnit`, `Help`, `Menu`, `Pause`, `Power`, `Print`, `SysReq`, `Unknown` |

## Clipboard

```python
from pygame_easy_gui import Clipboard

Clipboard.SetText("copié")
print(Clipboard.GetText())
```

Utilise le presse-papiers du système, ou un presse-papiers interne à l'appli s'il n'est pas disponible. Les `TextBox` s'en servent déjà pour Ctrl + C / X / V.
