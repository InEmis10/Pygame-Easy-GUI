# Documentation de Pygame Easy GUI

Des interfaces **pygame** à la manière de Roblox. Tout s'importe depuis `pygame_easy_gui`.

## Par où commencer ?

| Tu veux… | Lis |
| --- | --- |
| Afficher une première fenêtre | [01 - Démarrage](01-demarrage.md) |
| Comprendre comment tout s'emboîte | [02 - Architecture et liens](02-architecture.md) |
| Construire une interface | [03](03-types-de-donnees.md) → [04](04-guiobject.md) → [05](05-widgets.md) → [06](06-modificateurs.md) |
| Réagir aux clics, au clavier, aux changements | [07 - Événements](07-evenements.md) |
| Copier un exemple qui marche | [13 - Recettes](13-recettes.md) |
| Comprendre pourquoi ça ne marche pas | [14 - Pièges et dépannage](14-pieges.md) |

## Sommaire

**Bases**
1. [Démarrage](01-demarrage.md) : installation, premier programme, les deux façons d'utiliser la lib
2. [Architecture et liens](02-architecture.md) : schémas des classes, de l'arbre et du tour de boucle

**Construire l'interface**

3. [Types de données](03-types-de-donnees.md) : `Udim2`, `Vector2`, `Color3`, séquences, `IntValue`
4. [GuiObject](04-guiobject.md) : la base commune (propriétés, hiérarchie, placement)
5. [Widgets](05-widgets.md) : `Frame`, `TextLabel`, `TextButton`, `TextBox`, images, `ScrollingFrame`
6. [Modificateurs](06-modificateurs.md) : layouts, marges, coins, contours, dégradés, contraintes

**Rendre l'interface vivante**

7. [Événements](07-evenements.md) : signaux, catalogue complet, parcours d'un clic, focus
8. [Attributs et tags](08-attributs-et-tags.md) : données personnalisées et groupes d'objets
9. [Services](09-services.md) : animations, minuteurs, clavier / souris, tags, presse-papiers

**Aller plus loin**

10. [Application et ScreenGui](10-application.md) : la fenêtre, la boucle, plusieurs écrans
11. [Rendu](11-rendu.md) : zones modifiées, caches, performances
12. [Créer un composant](12-creer-un-composant.md) : widgets et modificateurs personnalisés
13. [Recettes](13-recettes.md) : exemples complets
14. [Pièges et dépannage](14-pieges.md)

## Index de l'API publique

| Nom | Rôle | Page |
| --- | --- | --- |
| `Application` | Fenêtre + boucle principale | [10](10-application.md) |
| `AttributeMixin` | `SetAttribute` / `GetAttribute` | [08](08-attributs-et-tags.md) |
| `ButtonMixin` | Comportement de bouton réutilisable | [05](05-widgets.md#boutons), [12](12-creer-un-composant.md) |
| `Clipboard` | Presse-papiers | [09](09-services.md#clipboard) |
| `CollectionService` | Retrouver les objets par tag | [08](08-attributs-et-tags.md#tags) |
| `Color3` | Couleur | [03](03-types-de-donnees.md#color3) |
| `ColorSequence`, `ColorSequenceKeypoint` | Suite de couleurs | [03](03-types-de-donnees.md#colorsequence-et-numbersequence) |
| `Connect` | Décorateur : connecter une fonction à un signal | [07](07-evenements.md#se-connecter) |
| `Connection` | Lien signal ↔ fonction, à déconnecter | [07](07-evenements.md#signal-et-connection) |
| `EventManager` | Distribue souris et clavier dans un arbre | [07](07-evenements.md#eventmanager) |
| `FireLazy`, `LazySignal` | Signaux créés à la demande | [07](07-evenements.md#lazysignal-et-firelazy) |
| `Frame` | Rectangle conteneur | [05](05-widgets.md#frame) |
| `GuiObject` | Base de tous les widgets | [04](04-guiobject.md) |
| `ImageButton`, `ImageLabel`, `ImageTextButton` | Images | [05](05-widgets.md#imagelabel) |
| `InputObject`, `KeyCode`, `UserInputState`, `UserInputType` | Description d'une entrée | [09](09-services.md#userinputservice) |
| `IntValue` | Entier observable | [03](03-types-de-donnees.md#intvalue) |
| `NumberSequence`, `NumberSequenceKeypoint` | Suite de nombres | [03](03-types-de-donnees.md#colorsequence-et-numbersequence) |
| `OnEvent` | Décorateur : événement pygame brut | [07](07-evenements.md#onevent) |
| `ScreenGui` | Racine d'une interface | [10](10-application.md#screengui) |
| `ScrollingFrame` | Zone défilante | [05](05-widgets.md#scrollingframe) |
| `Signal` | Événement auquel on se connecte | [07](07-evenements.md#signal-et-connection) |
| `TextBox`, `TextButton`, `TextLabel` | Texte | [05](05-widgets.md#textlabel) |
| `TimeService`, `Timer` | Minuteurs | [09](09-services.md#timeservice) |
| `Tween`, `TweenInfo`, `TweenService` | Animations | [09](09-services.md#tweenservice) |
| `UIComponent` | Base des modificateurs | [06](06-modificateurs.md) |
| `UICorner`, `UIGradient`, `UIStroke` | Apparence | [06](06-modificateurs.md#apparence) |
| `UIGridLayout`, `UIListLayout` | Placement automatique | [06](06-modificateurs.md#layouts) |
| `UIPadding`, `UISizeConstraint`, `UITextSizeConstraint` | Marges et limites | [06](06-modificateurs.md#marges-et-contraintes) |
| `Udim`, `Udim2` | Position / taille : échelle + pixels | [03](03-types-de-donnees.md#udim-et-udim2) |
| `UserInputService` | Entrées globales clavier / souris | [09](09-services.md#userinputservice) |
| `Vector2` | Couple (X, Y) | [03](03-types-de-donnees.md#vector2) |

## Conventions

- **PascalCase** partout (`Obj.BackgroundColor3`), sauf `App.run()` (alias `Run`) et `App.setTitle()`.
- Un nom qui commence par `_` est interne : il ne se touche que pour [créer un composant](12-creer-un-composant.md).
- **Transparence** : `0` = opaque, `1` = invisible.
- Les modes et alignements sont des chaînes insensibles à la casse (`"left"`, `"Center"`).
- Dans les tableaux de signaux, `(X, Y)` indique les arguments reçus par la fonction connectée.
