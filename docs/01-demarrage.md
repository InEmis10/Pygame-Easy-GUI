# 01 - Démarrage

[Sommaire](README.md) · Suivant : [Architecture](02-architecture.md)

## Installation

Il faut **Python 3.10+**. `pygame-ce` 2.5+ est installé automatiquement ; ne pas installer `pygame` en plus (les deux occupent le même module).

```sh
pip install -e ~/Pygame-Easy-GUI        # depuis le dossier local, en éditable
```

Pour installer depuis GitHub, voir le [README du projet](../README.md#installation).

## Premier programme

```python
from pygame_easy_gui import Application, ScreenGui, TextButton, Udim2, Vector2

App = Application("Ma première fenêtre", Size=(800, 600))   # 1. la fenêtre

Main = ScreenGui.New(Name="Main")                           # 2. la racine de l'interface
App.Gui.Add(Main)

Bouton = TextButton.New(                                    # 3. un widget, enfant de la racine
    Main,
    Text="Clique-moi",
    Size=Udim2(0, 200, 0, 50),
    Position=Udim2(0.5, 0, 0.5, 0),
    AnchorPoint=Vector2(0.5, 0.5),
)

def Clic():
    Bouton.Text = "Merci !"

Bouton.MouseButton1Click.Connect(Clic)                      # 4. un événement

App.run()                                                   # 5. la boucle (bloque jusqu'à la fermeture)
```

Les cinq étapes sont toujours les mêmes : **fenêtre → racine → widgets → événements → boucle**.

## Créer un objet : deux écritures

```python
from pygame_easy_gui import Frame, Udim2

Racine = Frame()

# Courte : New(Parent, Propriété=Valeur, ...)
A = Frame.New(Racine, Name="A", Size=Udim2(1, 0, 0, 40))

# Longue : équivalente
B = Frame()
B.Name = "B"
B.Size = Udim2(1, 0, 0, 40)
B.Parent = Racine            # ou Racine.AddChild(B)
```

`New` refuse une propriété inconnue (`AttributeError`), ce qui attrape les fautes de frappe. L'écriture longue ne le fait pas : `B.Sise = ...` crée simplement un attribut inutile.

Les [modificateurs](06-modificateurs.md) (`UICorner`…) n'ont pas de `New` : leurs propriétés se passent au constructeur, `UICorner(CornerRadius=Udim(0, 8))`.

## Application ou boucle maison ?

| | `Application` | `ScreenGui` seul |
| --- | --- | --- |
| Pour | Un outil, une appli | Un jeu qui a déjà sa boucle |
| Fenêtre et boucle | Gérées | À ta charge |
| Au repos | Attend un événement (presque pas de CPU) | Tourne à chaque frame |
| Plusieurs `ScreenGui` | `App.Gui.Add(...)`, triés par `DisplayOrder` | À enchaîner toi-même |
| Signaux de `UserInputService` | Oui | Non (voir [Services](09-services.md#userinputservice)) |

Boucle maison :

```python
import pygame
from pygame_easy_gui import ScreenGui, TextButton, Udim2

pygame.init()
Screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
Clock = pygame.time.Clock()

Gui = ScreenGui()
Jouer = TextButton.New(Gui, Text="Jouer", Size=Udim2(0, 200, 0, 50))
Jouer.MouseButton1Click.Connect(lambda: print("Go !"))

Running = True
while Running:
    Dt = Clock.tick(60) / 1000
    for Event in Gui.HandleEvents(pygame.event.get()):   # seulement ce que la GUI n'a pas utilisé
        if Event.type == pygame.QUIT:
            Running = False
    Gui.Update(Dt)              # tweens, minuteurs, curseur des TextBox
    Screen.fill((30, 30, 30))   # ... puis le dessin du jeu
    Gui.Draw(Screen)            # la GUI par-dessus
    pygame.display.flip()
```

L'ordre compte : `HandleEvents` → `Update` → dessin du jeu → `Draw`.

## Exemples fournis

- `examples/demo.py` : la fenêtre minimale
- `examples/property_demo.py` : `Application`, survol, signaux de changement
- `examples/game_loop_demo.py` : boucle maison, liste défilante, saisie, dégradé, animation
