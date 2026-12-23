# 13 - Recettes

[Sommaire](README.md) · Précédent : [Créer un composant](12-creer-un-composant.md) · Suivant : [Pièges](14-pieges.md)

Dans ces exemples, `Gui` est un `ScreenGui` déjà ajouté à l'application.

## Barre latérale fixe + contenu qui s'adapte

```python
from pygame_easy_gui import Frame, ScreenGui, Udim2

Gui = ScreenGui()
Barre = Frame.New(Gui, Size=Udim2(0, 200, 1, 0), BackgroundColor3=(45, 45, 50))
Contenu = Frame.New(Gui, Position=Udim2(0, 200, 0, 0), Size=Udim2(1, -200, 1, 0))
```

## Menu vertical

```python
from pygame_easy_gui import Frame, ScreenGui, TextButton, UIListLayout, UIPadding, UICorner, Udim, Udim2, Vector2

Gui = ScreenGui()
Menu = Frame.New(Gui, Size=Udim2(0, 260, 0, 220), Position=Udim2(0.5, 0, 0.5, 0), AnchorPoint=Vector2(0.5, 0.5))
Menu.AddChild(UIListLayout(Padding=Udim(0, 8), VerticalAlignment="center"))
Menu.AddChild(UIPadding(PaddingLeft=Udim(0, 16), PaddingRight=Udim(0, 16)))

for i, Nom in enumerate(("Jouer", "Options", "Quitter")):
    Bouton = TextButton.New(Menu, Name=Nom, Text=Nom, Size=Udim2(1, 0, 0, 44), LayoutOrder=i)
    Bouton.AddChild(UICorner())                                   # un UICorner par bouton
    Bouton.MouseButton1Click.Connect(lambda Choix=Nom: print(Choix))
```

## Onglets

```python
from pygame_easy_gui import Frame, ScreenGui, TextButton, TextLabel, UIListLayout, Udim2

Gui = ScreenGui()
Entetes = Frame.New(Gui, Size=Udim2(1, 0, 0, 40))
Entetes.AddChild(UIListLayout(FillDirection="horizontal"))
Pages = {}

def Afficher(Nom):
    for Cle, Page in Pages.items():
        Page.Visible = Cle == Nom

for i, Nom in enumerate(("Général", "Audio")):
    Page = Frame.New(Gui, Name=Nom, Position=Udim2(0, 0, 0, 40), Size=Udim2(1, 0, 1, -40))
    TextLabel.New(Page, Text=f"Page {Nom}", Size=Udim2(1, 0, 0, 30))
    Pages[Nom] = Page
    Onglet = TextButton.New(Entetes, Text=Nom, Size=Udim2(0, 120, 1, 0), LayoutOrder=i)
    Onglet.MouseButton1Click.Connect(lambda Cible=Nom: Afficher(Cible))

Afficher("Général")
```

## Survol animé

```python
from pygame_easy_gui import ScreenGui, TextButton, TweenService, TweenInfo, Color3, Udim2

Gui = ScreenGui()
Rapide = TweenInfo(0.15)
Normal, Clair = Color3(70, 130, 200), Color3(110, 170, 240)
Bouton = TextButton.New(Gui, Size=Udim2(0, 160, 0, 44), BackgroundColor3=Normal, AutoButtonColor=False)

def Vers(Couleur):
    TweenService.Create(Bouton, Rapide, {"BackgroundColor3": Couleur}).Play()

Bouton.MouseEnter.Connect(lambda: Vers(Clair))
Bouton.MouseLeave.Connect(lambda: Vers(Normal))
```

`AutoButtonColor=False` évite que l'assombrissement automatique se mélange à l'animation.

## Fenêtre modale

```python
from pygame_easy_gui import Frame, ScreenGui, TextButton, TextLabel, Udim2, Vector2

Gui = ScreenGui()

def Demander(Question, SiOui):
    Voile = Frame.New(Gui, Size=Udim2(1, 0, 1, 0), BackgroundColor3=(0, 0, 0), BackgroundTransparency=0.5, ZIndex=100)
    Boite = Frame.New(Voile, Size=Udim2(0, 320, 0, 140), Position=Udim2(0.5, 0, 0.5, 0), AnchorPoint=Vector2(0.5, 0.5))
    TextLabel.New(Boite, Text=Question, Size=Udim2(1, 0, 0, 80), TextWrapped=True)
    Oui = TextButton.New(Boite, Text="Oui", Size=Udim2(0.5, 0, 0, 40), Position=Udim2(0, 0, 1, -40))
    Non = TextButton.New(Boite, Text="Non", Size=Udim2(0.5, 0, 0, 40), Position=Udim2(0.5, 0, 1, -40))

    def Accepter():
        Voile.Destroy()
        SiOui()

    Oui.MouseButton1Click.Connect(Accepter)
    Non.MouseButton1Click.Connect(Voile.Destroy)

Demander("Supprimer ce fichier ?", lambda: print("supprimé"))
```

Le voile est une `Frame`, donc `Active` : il bloque les clics vers le reste de l'écran.

## Notification temporaire

```python
from pygame_easy_gui import ScreenGui, TextLabel, TimeService, TweenService, TweenInfo, Udim2, Vector2

Gui = ScreenGui()

def Notifier(Message, Duree=2):
    Bulle = TextLabel.New(Gui, Text=Message, Size=Udim2(0, 280, 0, 40), Position=Udim2(0.5, 0, 1, 50),
                          AnchorPoint=Vector2(0.5, 1), ZIndex=200)
    TweenService.Create(Bulle, TweenInfo(0.3, "back"), {"Position": Udim2(0.5, 0, 1, -20)}).Play()

    def Sortir():
        Sortie = TweenService.Create(Bulle, TweenInfo(0.3), {"Position": Udim2(0.5, 0, 1, 50)})
        Sortie.Completed.Connect(lambda Etat: Bulle.Destroy())
        Sortie.Play()

    TimeService.Delay(Duree, Sortir)

Notifier("Fichier enregistré")
```

## Filtrer une liste pendant la saisie

```python
from pygame_easy_gui import ScreenGui, ScrollingFrame, TextBox, TextLabel, UIListLayout, Udim2

Gui = ScreenGui()
Recherche = TextBox.New(Gui, PlaceholderText="Rechercher...", Size=Udim2(1, 0, 0, 36))
Liste = ScrollingFrame.New(Gui, Position=Udim2(0, 0, 0, 36), Size=Udim2(1, 0, 1, -36),
                           CanvasSize=Udim2(0, 0, 0, 0), AutomaticCanvasSize="y")
Liste.AddChild(UIListLayout())
for i, Nom in enumerate(("Pomme", "Poire", "Banane")):
    TextLabel.New(Liste, Name=Nom, Text=Nom, Size=Udim2(1, 0, 0, 30), LayoutOrder=i)

def Filtrer(Texte):
    for Ligne in Liste.GetChildren():
        Ligne.Visible = Texte.lower() in Ligne.Name.lower()

Recherche.TextChanged.Connect(Filtrer)
Recherche.Text = "po"                  # il reste Pomme et Poire
```

Le layout referme les trous, car il ignore les enfants invisibles.

## Travail long sans figer la fenêtre

La lib n'est pas prévue pour être modifiée depuis un autre thread. Le thread dépose ses résultats dans une file, la boucle principale les lit :

```python
import queue
import threading
from pygame_easy_gui import TextLabel, TimeService

Etat = TextLabel.New(Text="Calcul...")
Resultats = queue.Queue()
threading.Thread(target=lambda: Resultats.put(sum(range(1_000_000))), daemon=True).start()

def Verifier():
    if not Resultats.empty():
        Etat.Text = f"Résultat : {Resultats.get()}"
        Minuteur.Cancel()

Minuteur = TimeService.Every(0.1, Verifier)
```
