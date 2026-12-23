# 10 - Application et ScreenGui

[Sommaire](README.md) · Précédent : [Services](09-services.md) · Suivant : [Rendu](11-rendu.md)

## Application

Possède la fenêtre, la boucle et les `ScreenGui`. Les propriétés se passent au constructeur ou s'assignent ensuite ; un nom inconnu au constructeur lève `AttributeError`.

```python
from pygame_easy_gui import Application, Color3

App = Application("Mon outil", Size=(1000, 700), MinimumSize=(640, 400), BackgroundColor3=Color3(30, 30, 30))
App.Resized.Connect(lambda Taille: print("Nouvelle taille :", Taille))
App.run()
```

### Propriétés lues à la création de la fenêtre

À régler **avant** `run()` : les changer ensuite n'a pas d'effet.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Title` | `"Pygame Easy GUI"` | Titre ; ensuite, `App.setTitle(...)` |
| `Icon` | `None` | `pygame.Surface` |
| `Size` | `(1280, 720)` | Taille demandée |
| `MinimumSize`, `MaximumSize` | `(0, 0)` | `(0, 0)` = sans limite |
| `Position` | `None` | `(X, Y)`, ou `None` = centrée |
| `Display` | `0` | Écran où centrer la fenêtre |
| `Resizable` | `True` | Redimensionnable |
| `Borderless` | `False` | Sans barre de titre |
| `Fullscreen` | `False` | Plein écran, à la résolution du bureau |
| `Maximized`, `Hidden`, `AlwaysOnTop` | `False` | État initial |
| `Opacity` | `1.0` | 0 à 1, si le système le permet |
| `AllowHighDpi` | `False` | Écrans haute densité |
| `MouseGrabbed`, `KeyboardGrabbed` | `False` | Retient la souris / les raccourcis système |

Pour modifier la fenêtre pendant l'exécution, passer par l'objet pygame : `App.Window.size = (800, 600)`, `App.Window.show()`.

### Propriétés lues en continu

| Propriété | Défaut | Description |
| --- | --- | --- |
| `BackgroundColor3` | `Color3(30, 30, 30)` | Fond. Appeler `RequestRedraw()` après un changement |
| `MaxFPS` | `60` | Cadence maximale |
| `EventTimeOut` | `1.0` | Attente maximale (secondes) au repos |

### État (à lire)

| Membre | Description |
| --- | --- |
| `Application.Current` | L'application en cours, ou `None` |
| `Running` | La boucle tourne-t-elle ? |
| `AbsoluteSize` | Taille réelle de la fenêtre |
| `Window`, `Surface` | Objets pygame ; `None` hors de `run()` |
| `Clock` | `pygame.time.Clock` de la boucle |
| `UserInputService` | Raccourci vers le [service](09-services.md#userinputservice) |
| `Gui` | Gestionnaire des `ScreenGui`, ci-dessous |

### Méthodes

| Méthode | Description |
| --- | --- |
| `run()` / `Run()` | Ouvre la fenêtre et bloque jusqu'à la fermeture |
| `Stop()` | Ferme à la fin du tour en cours (sans déclencher `Closing`) |
| `setTitle(Titre)` | Change le titre, à tout moment |
| `RequestRedraw()` | Redessine tout au prochain tour |

Les signaux sont dans [Événements](07-evenements.md#application). `run()` appelle `pygame.quit()` en sortant.

### La boucle

L'ordre d'un tour est illustré dans [Architecture](02-architecture.md#un-tour-de-boucle-dapplication). La durée d'attente entre deux tours dépend de l'activité :

| Situation | Attente maximale |
| --- | --- |
| Un tween est en cours | Aucune : `MaxFPS` images par seconde |
| Une `TextBox` a le focus | 0,1 s (clignotement du curseur) |
| Un minuteur est programmé | Jusqu'à son échéance |
| Rien | `EventTimeOut` |

Conséquence : au repos, `Heartbeat` ne se déclenche qu'environ **une fois par `EventTimeOut`**. Pour une animation maison régulière, utiliser un tween, `TimeService.Every(1 / 60, ...)`, ou `EventTimeOut = 0`.

## App.Gui

| Méthode | Description |
| --- | --- |
| `Add(ScreenGui)`, `Remove(ScreenGui)` | Ajoute / retire un écran |
| `GetScreens()` | Tous, du plus bas au plus haut |
| `Children` | Seulement ceux qui sont `Enabled` |
| `IsMouseOverGui()` | La souris est-elle sur l'interface ? |
| `GetFocusedObject()` | `TextBox` active, ou `None` |
| `ForceRedraw()` | Comme `App.RequestRedraw()` |

`HandleEvents`, `Update`, `Render` et `MarkDirty` sont appelées par la boucle.

## ScreenGui

La racine d'un arbre : elle couvre toute la fenêtre et porte l'`EventManager`. Un widget n'est affiché et cliquable que s'il descend d'un `ScreenGui`.

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Enabled` | `True` | `False` cache tout l'écran et coupe ses événements |
| `DisplayOrder` | `0` | Dans une `Application` : le plus grand est au-dessus et reçoit la souris en premier |
| `Size` | `Udim2(1, 0, 1, 0)` | Toute la fenêtre |
| `EventManager` | | Voir [Événements](07-evenements.md#eventmanager) |

| Méthode | Description |
| --- | --- |
| `HandleEvents(Events, MouseBlocked=False)` | Traite les événements, renvoie ceux qui restent |
| `Update(Dt)` | Tweens, minuteurs, widgets |
| `Draw(Surface)` | Pour un jeu : voir [Rendu](11-rendu.md) |
| `Render(Surface, Background)` | Pour une appli sans `Application` |
| `ForceRedraw()` | Redessine tout au prochain rendu |
| `IsMouseOverGui()`, `GetFocusedObject()` | État de la souris et du focus |

Les quatre premières sont inutiles avec `Application`, qui s'en charge.

### Plusieurs écrans

```python
from pygame_easy_gui import Application, ScreenGui, TextLabel, TextButton, Udim2

App = Application("Écrans")
Jeu = ScreenGui.New(Name="Jeu", DisplayOrder=0)
Pause = ScreenGui.New(Name="Pause", DisplayOrder=10, Enabled=False)
App.Gui.Add(Jeu)
App.Gui.Add(Pause)

TextLabel.New(Pause, Text="PAUSE", Size=Udim2(1, 0, 1, 0), BackgroundTransparency=0.4, Active=True)
Bouton = TextButton.New(Jeu, Text="Pause", Size=Udim2(0, 120, 0, 40))

def Basculer():
    Pause.Enabled = not Pause.Enabled

Bouton.MouseButton1Click.Connect(Basculer)
```

`Active=True` sur le fond de pause empêche de cliquer le jeu derrière.
