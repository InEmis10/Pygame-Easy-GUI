# 07 - Événements

[Sommaire](README.md) · Précédent : [Modificateurs](06-modificateurs.md) · Suivant : [Attributs et tags](08-attributs-et-tags.md)

## Se connecter

Un **signal** est un événement auquel on connecte des fonctions. Trois écritures :

```python
from pygame_easy_gui import TextButton, Connect

Bouton = TextButton()

def Clic():
    print("clic")

Bouton.MouseButton1Click.Connect(Clic)            # 1. la plus courante

@Connect(Bouton.MouseButton1Click)                # 2. décorateur : Autre reste une fonction
def Autre():
    print("clic aussi")

@Bouton.MouseButton1Click.Connect                 # 3. ici, Lien désigne la Connection
def Lien():
    print("clic encore")

Lien.Disconnect()
```

La fonction doit accepter les arguments du signal (voir le [catalogue](#catalogue-des-signaux)).

> **Dans une boucle `for`**, une lambda voit la *dernière* valeur de la variable. Figer la valeur : `lambda Index=i: Choisir(Index)`.

## Signal et Connection

| Membre | Description |
| --- | --- |
| `Signal.Connect(Fonction)` | Connecte, renvoie une `Connection` |
| `Signal.Once(Fonction)` | Appelée une seule fois |
| `Signal.Fire(...)` | Déclenche avec ces arguments |
| `Signal.DisconnectAll()` | Coupe tout |
| `Connection.Disconnect()` | Coupe ce lien |
| `Connection.Connected` | Est-il actif ? |

- Les fonctions sont appelées dans l'ordre de connexion, immédiatement, dans le même thread.
- Une erreur dans l'une est **affichée dans la console** mais n'arrête ni les suivantes ni l'appli.
- `Destroy()` déconnecte les signaux de l'objet. Ceux des services et de l'`Application` restent connectés : garder la `Connection` et la couper soi-même.

Un signal s'utilise aussi seul, pour ses propres événements :

```python
from pygame_easy_gui import Signal

PartieFinie = Signal()
PartieFinie.Connect(lambda Score: print("Score final :", Score))
PartieFinie.Fire(120)
```

## Catalogue des signaux

### Tous les widgets

| Signal | Arguments | Condition |
| --- | --- | --- |
| `MouseEnter`, `MouseLeave` | | `Active` |
| `MouseMoved` | `(X, Y)` en pixels de la fenêtre | `Active`, objet le plus haut sous la souris |
| `MouseWheel` | `(X, Y)`, `Y > 0` vers le haut | idem |
| `InputBegan`, `InputEnded` | `(pygame.Event)` : appui / relâchement d'un bouton de souris (gauche, milieu, droit) | idem |
| `Changed` | `(NomDeLaPropriété)` | |
| `GetPropertyChangedSignal(Nom)` | | |
| `AttributeChanged` | `(Nom)` | |
| `GetAttributeChangedSignal(Nom)` | | |

`InputEnded` va à l'objet où l'appui a **commencé**, même si la souris en est sortie.

### Widgets particuliers

| Widget | Signaux |
| --- | --- |
| Boutons | `MouseButton1Click`, `MouseButton1Down`, `MouseButton1Up`, `MouseButton2Click`, `MouseButton2Down`, `MouseButton2Up`, `Activated` |
| `TextLabel` et dérivés | `TextChanged(NouveauTexte)` |
| `TextBox` | `Focused`, `FocusLost(EnterPressed)` |

### Application

| Signal | Arguments | Quand |
| --- | --- | --- |
| `Heartbeat` | `(Dt)` en secondes | À chaque tour de boucle |
| `Resized` | `((Largeur, Hauteur))`, un seul tuple | Fenêtre redimensionnée |
| `FocusGained`, `FocusLost` | | La fenêtre gagne / perd le focus |
| `Closing` | | La croix est cliquée (pas avec `App.Stop()`) |
| `UnhandledEvent` | `(pygame.Event)` | Événement que la GUI n'a pas consommé |

### Services et valeurs

| Source | Signal | Arguments |
| --- | --- | --- |
| `UserInputService` | `InputBegan`, `InputChanged`, `InputEnded` | `(InputObject, GameProcessed)` |
| `Tween` | `Completed` | `(PlaybackState)` |
| `CollectionService` | `GetInstanceAddedSignal(Tag)`, `GetInstanceRemovedSignal(Tag)` | `(Objet)` |
| `IntValue` | `Changed` | `(NouvelleValeur)` |

> Deux `InputBegan` existent : celui d'un **widget** reçoit un `pygame.Event` et ne concerne que la souris sur lui ; celui de **`UserInputService`** reçoit `(InputObject, GameProcessed)` et couvre toutes les entrées de la fenêtre.

## Le parcours d'un clic

```mermaid
flowchart TD
    E["Clic de souris"] --> S["ScreenGui, du DisplayOrder<br/>le plus grand au plus petit"]
    S --> H{"Un objet Active<br/>sous la souris ?"}
    H -->|non| N["ScreenGui suivant"]
    N --> R["Aucun : UnhandledEvent,<br/>ou renvoyé par HandleEvents"]
    H -->|oui| T["L'objet le plus haut est la cible"]
    T --> F["Focus : donné si TextBox,<br/>retiré sinon (clic gauche)"]
    F --> I["InputBegan, puis MouseButton1Down"]
    I --> U["Relâchement : InputEnded, MouseButton1Up"]
    U --> C{"Toujours sur l'objet ?"}
    C -->|oui| K["MouseButton1Click, Activated"]
    C -->|non| X["Clic annulé"]
```

Règles :

1. **Seuls les objets `Active` comptent.** Un `TextLabel` posé sur un bouton ne gêne pas le clic.
2. **Le plus haut gagne.** Les enfants sont au-dessus de leur parent ; entre frères, c'est `ZIndex`, puis l'ordre d'ajout.
3. **Un clic ne remonte pas au parent.** Cliquer un bouton ne déclenche pas l'`InputBegan` de sa `Frame`. La molette, elle, remonte jusqu'à une `ScrollingFrame` qui peut défiler.
4. **Le survol remonte.** Passer sur un bouton ne déclenche pas `MouseLeave` sur sa `Frame` : tous les ancêtres `Active` sous la souris restent survolés.
5. **`Visible = False` ou une zone coupée par `ClipsDescendants`** ne reçoit rien.

## Le focus clavier

Le clavier va à l'objet qui a le focus, en pratique une `TextBox`. Il l'obtient par un clic gauche ou `CaptureFocus()` ; il le perd par un clic ailleurs, Échap, Entrée (sans `MultiLine`), `ReleaseFocus()`, ou s'il est caché ou détruit.

Tant qu'une `TextBox` a le focus, **toutes** les touches sont consommées : elles n'arrivent ni à `UnhandledEvent` ni au jeu. `UserInputService` les signale, avec `GameProcessed = True`.

Chaque `ScreenGui` a son propre focus. Un clic consommé par un écran du dessus ne retire donc pas le focus d'une `TextBox` d'un écran du dessous.

## OnEvent

Pour traiter un événement pygame **brut**, dans une sous-classe d'`Application` :

```python
import pygame
from pygame_easy_gui import Application, OnEvent

class MonAppli(Application):
    @OnEvent(pygame.DROPFILE)
    def _OnDrop(self, Event):
        print("Fichier déposé :", Event.file)

App = MonAppli("Dépose un fichier")
```

- La méthode est appelée **avant** la GUI, même si celle-ci consomme ensuite l'événement.
- `@OnEvent(A, B)` accepte plusieurs types.
- **Une seule méthode par type d'événement.** Décorer une nouvelle méthode avec `pygame.QUIT`, `WINDOWEXPOSED`, `WINDOWFOCUSGAINED`, `WINDOWFOCUSLOST`, `WINDOWRESIZED` ou `WINDOWSIZECHANGED` **remplace** celle de la lib : avec `QUIT`, la croix ne ferme plus la fenêtre. Utiliser plutôt les signaux (`Closing`, `Resized`…), ou redéfinir la méthode d'origine en appelant `super()` :

```python
from pygame_easy_gui import Application

class MonAppli(Application):
    def _OnQuit(self, Event):        # même nom, sans décorateur
        print("Sauvegarde...")
        super()._OnQuit(Event)
```

## Quel outil pour quel besoin ?

| Besoin | Outil |
| --- | --- |
| Clic sur un bouton | `MouseButton1Click` |
| Raccourci clavier global | `UserInputService.InputBegan` |
| Faire quelque chose à chaque tour | `App.Heartbeat` |
| Faire quelque chose plus tard ou périodiquement | [`TimeService`](09-services.md#timeservice) |
| Clic dans le vide, touches destinées au jeu | `App.UnhandledEvent`, ou le retour de `HandleEvents` |
| Événement pygame particulier | `@OnEvent` |

## LazySignal et FireLazy

La plupart des signaux de widgets ne sont jamais utilisés. `LazySignal` ne crée le `Signal` qu'au premier accès, et `FireLazy(Objet, "Nom", ...)` ne le déclenche que s'il existe. À l'usage, rien ne change ; c'est utile pour [créer un composant](12-creer-un-composant.md).

## EventManager

Créé automatiquement par chaque `ScreenGui` (`Gui.EventManager`) ; on y touche rarement.

| Membre | Description |
| --- | --- |
| `Root` | Racine de l'arbre géré |
| `FocusedObject` | Objet qui a le focus, ou `None` |
| `SetFocus(Objet)` | Donne le focus (`None` pour le retirer) |
| `GetObjectAt(Pos)` | Objet `Active` le plus haut à cette position |
| `IsMouseOverGui()` | La souris est-elle sur un objet `Active` ? |
| `Update(Events, MouseBlocked=False)` | Distribue les événements, renvoie ceux qui restent |
