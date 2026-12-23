# 04 - GuiObject, la base commune

[Sommaire](README.md) · Précédent : [Types de données](03-types-de-donnees.md) · Suivant : [Widgets](05-widgets.md)

Tous les widgets héritent de `GuiObject` : ce qui est décrit ici vaut pour **chacun d'eux**. Un `GuiObject` nu n'affiche rien ; il peut servir de simple groupe invisible.

## Propriétés

### Placement

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Position` | `Udim2(0, 0, 0, 0)` | Place dans le parent |
| `Size` | `Udim2(0, 0, 0, 0)` | Taille. **Nulle par défaut : l'objet est invisible tant qu'on ne la règle pas** |
| `AnchorPoint` | `Vector2(0, 0)` | Point de l'objet posé sur `Position`, de 0 à 1 |
| `LayoutOrder` | `0` | Rang dans un [layout](06-modificateurs.md#layouts) |

### Affichage

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Visible` | `True` | `False` cache l'objet **et ses descendants** ; un layout ne lui réserve plus de place |
| `ZIndex` | `0` | Ordre entre **frères** : le plus grand est au-dessus. À égalité, le dernier ajouté |
| `ClipsDescendants` | `False` | Coupe ce qui dépasse (en rectangle, même avec un `UICorner`) |
| `BackgroundColor3` | `(255, 255, 255)` | Couleur du fond |
| `BackgroundTransparency` | `1.0` | `0` pour tous les widgets visibles |
| `BorderColor3` | `(0, 0, 0)` | Couleur de la bordure |
| `BorderSizePixel` | `0` | Épaisseur, dessinée **à l'intérieur** (`UIStroke` : à l'extérieur) |

### Divers

| Propriété | Défaut | Description |
| --- | --- | --- |
| `Name` | Nom de la classe | Pour `FindFirstChild` et le débogage. Pas forcément unique |
| `Active` | Selon la classe | `True` = reçoit la souris et bloque ce qu'il y a dessous |
| `Parent` | `None` | Parent dans l'arbre |
| `Children` | `[]` | Enfants triés par `ZIndex`. **À lire seulement** : passer par `AddChild` |
| `Components` | `[]` | Modificateurs attachés. À lire seulement |

`Active` vaut `True` pour `Frame`, `ScrollingFrame`, les boutons et `TextBox` ; `False` pour `GuiObject`, `ScreenGui`, `TextLabel` et `ImageLabel`.

## Comprendre AnchorPoint

`Position` dit **où** dans le parent, `AnchorPoint` dit **quel point de l'objet** y poser.

| Effet voulu | `Position` | `AnchorPoint` |
| --- | --- | --- |
| Coin haut gauche | `Udim2(0, 0, 0, 0)` | `Vector2(0, 0)` |
| Centré | `Udim2(0.5, 0, 0.5, 0)` | `Vector2(0.5, 0.5)` |
| En bas à droite, à 10 px du bord | `Udim2(1, -10, 1, -10)` | `Vector2(1, 1)` |
| Centré en haut | `Udim2(0.5, 0, 0, 0)` | `Vector2(0.5, 0)` |

## Comment la position finale est calculée

1. **Zone du parent** : son rectangle, moins son `UIPadding`. Pour une `ScrollingFrame`, c'est le canvas décalé par le défilement. Sans parent, c'est la fenêtre.
2. **Taille** : `Size` appliquée à cette zone, ou `CellSize` si le parent a un `UIGridLayout`.
3. **Contrainte** : `UISizeConstraint` borne le résultat.
4. **Position** : donnée par le layout du parent s'il y en a un (`Position` et `AnchorPoint` sont alors ignorés), sinon `Position` - `AnchorPoint` × taille.

Le résultat est gardé en mémoire et recalculé seulement après un changement.

| Méthode | Renvoie |
| --- | --- |
| `GetAbsPosition()` | Position dans la fenêtre en pixels (`pygame.Vector2`) |
| `GetAbsSize()` | Taille en pixels (`pygame.Vector2`) |
| `GetRect()` | `pygame.Rect` |
| `SetPosition(Udim2)`, `SetSize(Udim2)` | Équivalents de l'assignation, utiles comme fonctions |

## Hiérarchie

| Méthode | Description |
| --- | --- |
| `Classe.New(Parent, **Propriétés)` | Crée, configure, puis attache |
| `AddChild(Objet)` | Ajoute un widget ou un modificateur, en le retirant de son ancien parent |
| `RemoveChild(Objet)` | Détache sans détruire : réutilisable ensuite |
| `GetChildren()` | Copie de la liste des enfants |
| `GetDescendants()` | Tous les descendants |
| `FindFirstChild(Nom, Recursive=False)` | Premier enfant portant ce nom, ou `None` |
| `GetComponent(Type)` | Premier modificateur de ce type, ou `None` |
| `IsAncestorOf(Objet)`, `IsDescendantOf(Objet)` | Liens de parenté |
| `Destroy()` | Destruction définitive |

```python
from pygame_easy_gui import Frame, TextLabel, UICorner, Udim

Menu = Frame.New(Name="Menu")
TextLabel.New(Menu, Name="Titre", Text="Options")
Menu.AddChild(UICorner())

Menu.FindFirstChild("Titre").Text = "Réglages"
Menu.GetComponent(UICorner).CornerRadius = Udim(0, 16)

for Enfant in Menu.GetChildren():   # copie : on peut détruire pendant le parcours
    Enfant.Destroy()
```

### Retirer, cacher ou détruire ?

| | Effet | Réversible |
| --- | --- | --- |
| `Obj.Visible = False` | Reste dans l'arbre, n'est ni dessiné ni cliquable | Oui |
| `Obj.Parent = None` | Sort de l'arbre, garde ses signaux et ses enfants | Oui |
| `Obj.Destroy()` | Détruit aussi les descendants, déconnecte tous les signaux, retire les tags, annule ses tweens au prochain pas | Non |

Ajouter un enfant à un objet détruit, ou un objet détruit à un parent, lève `RuntimeError`. Créer une boucle (un objet dans son propre descendant) lève `ValueError`.

## Être prévenu d'un changement

| Membre | Se déclenche |
| --- | --- |
| `Changed` | `(NomDeLaPropriété)` à chaque changement d'une propriété publique |
| `GetPropertyChangedSignal("Text")` | `()` quand cette propriété change |

```python
from pygame_easy_gui import TextLabel

L = TextLabel()
L.GetPropertyChangedSignal("Text").Connect(lambda: print("Texte :", L.Text))
L.Changed.Connect(lambda Nom: print(Nom, "a changé"))
L.Text = "Bonjour"      # les deux se déclenchent
L.Text = "Bonjour"      # rien : valeur identique
```

À savoir :
- les attributs personnalisés n'en font pas partie : voir [`AttributeChanged`](08-attributs-et-tags.md) ;
- `Changed("Parent")` se déclenche avec `Obj.Parent = X`, pas avec `X.AddChild(Obj)` ;
- `Children`, `GetAbsPosition()` et `GetAbsSize()` ne préviennent pas : pour réagir au redimensionnement de la fenêtre, utiliser `App.Resized`.

## Autres membres

| Membre | Description |
| --- | --- |
| `Update(Dt)` | Met à jour l'arbre. Appelé par la racine, pas par toi |
| `Draw(Surface)` | Dessine tout l'arbre. Pour un `ScreenGui`, voir [Rendu](11-rendu.md) |
| `GetSignal(Nom)` | Cherche dans une table interne que rien ne remplit aujourd'hui : renvoie `None`. Pour ses propres signaux, voir [Créer un composant](12-creer-un-composant.md) |

Les signaux de souris (`MouseEnter`, `InputBegan`…) sont dans [Événements](07-evenements.md#catalogue-des-signaux), les attributs et tags dans [Attributs et tags](08-attributs-et-tags.md).
