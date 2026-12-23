# 08 - Attributs et tags

[Sommaire](README.md) · Précédent : [Événements](07-evenements.md) · Suivant : [Services](09-services.md)

## Propriété, attribut ou tag ?

| | Propriété | Attribut | Tag |
| --- | --- | --- | --- |
| Exemple | `Obj.Text` | `Obj.SetAttribute("Prix", 50)` | `Obj.AddTag("Ennemi")` |
| Défini par | La classe | Toi | Toi |
| Contient | L'apparence, le comportement | Une donnée quelconque | Rien : présent ou absent |
| Sert à | Configurer un widget | Attacher une donnée métier | Regrouper des objets |
| Changement signalé par | `Changed` | `AttributeChanged` | `CollectionService` |

## Attributs

| Méthode | Description |
| --- | --- |
| `SetAttribute(Nom, Valeur)` | Crée ou modifie. `None` **supprime** l'attribut |
| `GetAttribute(Nom)` | La valeur, ou `None` s'il n'existe pas |
| `GetAttributes()` | Copie de tous les attributs (`dict`) |
| `HasAttribute(Nom)` | Existe-t-il ? |
| `DelAttribute(Nom)` | Supprime |
| `AttributeChanged` | Signal `(Nom)` pour n'importe quel attribut |
| `GetAttributeChangedSignal(Nom)` | Signal `()` pour un seul |

```python
from pygame_easy_gui import TextButton

Epee = TextButton.New(Text="Épée")
Epee.SetAttribute("Prix", 50)

def PrixChange():
    Epee.Text = f"Épée ({Epee.GetAttribute('Prix')} or)"

Epee.GetAttributeChangedSignal("Prix").Connect(PrixChange)
Epee.SetAttribute("Prix", 40)       # "Épée (40 or)"
Epee.SetAttribute("Prix", 40)       # identique : pas de signal
```

- Le nom doit être une `str` (sinon `TypeError`), la valeur est libre.
- Modifier une liste **sur place** ne déclenche rien, et réassigner la même liste non plus. Donner une nouvelle liste : `SetAttribute("Objets", Anciens + ["Potion"])`.
- Un attribut ne redessine pas l'objet : c'est à la fonction connectée de changer une propriété.

## Tags

| Sur l'objet | Équivalent dans `CollectionService` |
| --- | --- |
| `Obj.AddTag(Tag)` | `AddTag(Obj, Tag)` |
| `Obj.RemoveTag(Tag)` | `RemoveTag(Obj, Tag)` |
| `Obj.HasTag(Tag)` | `HasTag(Obj, Tag)` |
| `Obj.GetTags()` | `GetTags(Obj)` |

L'intérêt de `CollectionService` est de retrouver les objets, où qu'ils soient dans l'arbre :

| Méthode | Description |
| --- | --- |
| `GetTagged(Tag)` | Tous les objets portant ce tag |
| `GetAllTags()` | Tous les tags utilisés |
| `GetInstanceAddedSignal(Tag)` | Signal `(Objet)` à l'ajout du tag |
| `GetInstanceRemovedSignal(Tag)` | Signal `(Objet)` au retrait, y compris par `Destroy()` |

Exemple : appliquer un style à tous les boutons d'un groupe, présents **et futurs**.

```python
from pygame_easy_gui import CollectionService, TextButton, Color3

def Styliser(Bouton):
    Bouton.BackgroundColor3 = Color3(70, 130, 200)
    Bouton.TextColor3 = Color3(255, 255, 255)

for Existant in CollectionService.GetTagged("Principal"):
    Styliser(Existant)
CollectionService.GetInstanceAddedSignal("Principal").Connect(Styliser)

Valider = TextButton.New(Text="Valider")
Valider.AddTag("Principal")          # stylisé aussitôt
```

Un objet tagué reste **gardé en mémoire** par `CollectionService`, même détaché de l'arbre. `Destroy()` retire ses tags et le libère.
