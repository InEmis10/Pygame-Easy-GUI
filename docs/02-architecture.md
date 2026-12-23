# 02 - Architecture et liens entre les éléments

[Sommaire](README.md) · Précédent : [Démarrage](01-demarrage.md) · Suivant : [Types de données](03-types-de-donnees.md)

## Vue d'ensemble

```mermaid
flowchart TD
    App["Application<br/>fenêtre + boucle"] -->|"App.Gui.Add()"| SG["ScreenGui<br/>racine"]
    SG -->|possède| EM["EventManager<br/>souris, clavier, focus"]
    SG -->|Children| W["Widgets<br/>Frame, TextButton..."]
    W -->|Children| W2["Autres widgets"]
    W -->|Components| C["Modificateurs<br/>UICorner, UIListLayout..."]
    EM -->|appelle| W
    W -->|déclenchent| S["Signaux"]
    S -->|appellent| Code["Ton code"]
    Code -->|modifie les propriétés| W
    App -->|fait avancer| SV["TweenService<br/>TimeService"]
    App -->|alimente| UIS["UserInputService"]
    SV -->|modifie les propriétés| W
    UIS --> Code
```

Trois idées suffisent :

1. **Un arbre.** Chaque objet a un parent ; sa position et sa taille en dépendent.
2. **Des signaux.** L'interface prévient ton code, qui n'a jamais à l'interroger en boucle.
3. **Des propriétés.** Tu assignes une valeur, la lib recalcule et redessine ce qu'il faut.

## Qui hérite de qui

```mermaid
classDiagram
    AttributeMixin <|-- GuiObject
    TagMixin <|-- GuiObject
    InputMixin <|-- GuiObject
    GuiObject <|-- Frame
    GuiObject <|-- ScreenGui
    GuiObject <|-- TextLabel
    GuiObject <|-- ImageLabel
    Frame <|-- ScrollingFrame
    TextLabel <|-- TextBox
    TextLabel <|-- TextButton
    ButtonMixin <|-- TextButton
    ImageLabel <|-- ImageButton
    ButtonMixin <|-- ImageButton
    ImageButton <|-- ImageTextButton
    TextLabel <|-- ImageTextButton
```

```mermaid
classDiagram
    UIComponent <|-- UIPadding
    UIComponent <|-- UICorner
    UIComponent <|-- UIStroke
    UIComponent <|-- UIGradient
    UIComponent <|-- UISizeConstraint
    UIComponent <|-- UITextSizeConstraint
    UIComponent <|-- UILayout
    UILayout <|-- UIListLayout
    UILayout <|-- UIGridLayout
```

Un widget possède **tout ce que possèdent ses ancêtres** : un `TextButton` a les propriétés de texte de `TextLabel`, les signaux de clic de `ButtonMixin`, et la position, la taille, les attributs et les tags de `GuiObject`.

| Brique | Ce qu'elle apporte |
| --- | --- |
| `AttributeMixin` | `SetAttribute`, `GetAttribute`, `AttributeChanged`… |
| `TagMixin` | `AddTag`, `HasTag`… (relié à `CollectionService`) |
| `InputMixin` | `MouseEnter`, `MouseLeave`, `InputBegan`… |
| `GuiObject` | Hiérarchie, placement, apparence commune, `Changed` |
| `ButtonMixin` | `MouseButton1Click`, `Activated`, `AutoButtonColor`… |

## GuiObject et UIComponent : deux familles

| | `GuiObject` (widget) | `UIComponent` (modificateur) |
| --- | --- | --- |
| Exemple | `Frame`, `TextButton` | `UICorner`, `UIListLayout` |
| Rôle | Se voit, reçoit la souris | Change le comportement de son parent |
| Rangé dans | `Parent.Children` | `Parent.Components` |
| S'ajoute avec | `AddChild` ou `.Parent =` | Pareil |
| Se retrouve avec | `FindFirstChild("Nom")` | `GetComponent(UICorner)` |
| Peut avoir des enfants | Oui | Non |
| Signaux, attributs, tags | Oui | Non |
| Animable par `TweenService` | Oui | Oui |

## Quel modificateur agit sur quoi

| Modificateur | Agit sur | Lu par |
| --- | --- | --- |
| `UIListLayout`, `UIGridLayout` | Position des **enfants** (et taille, pour la grille) | Calcul du placement, `AutomaticCanvasSize` |
| `UIPadding` | Zone des **enfants**, du texte et de l'image | Calcul du placement, dessin |
| `UISizeConstraint` | Taille du **parent** | Calcul du placement |
| `UITextSizeConstraint` | Police du **parent** si `TextScaled` | `TextLabel` et dérivés |
| `UICorner` | Fond, bordure et `UIStroke` du **parent** | Dessin |
| `UIStroke` | Contour du **parent** | Dessin |
| `UIGradient` | Fond, texte, image et contour du **parent** | Dessin |

## Un tour de boucle d'Application

```mermaid
sequenceDiagram
    participant P as pygame
    participant A as Application
    participant G as ScreenGui
    participant U as UserInputService
    participant C as Ton code
    P->>A: événements
    A->>A: méthodes @OnEvent
    A->>G: HandleEvents (du plus haut au plus bas)
    G->>C: MouseButton1Click, MouseEnter...
    A->>U: InputBegan / Changed / Ended
    U->>C: (InputObject, GameProcessed)
    A->>C: UnhandledEvent (événements non consommés)
    A->>C: Heartbeat (Dt)
    A->>G: Tweens, minuteurs puis Update
    A->>G: dessin des zones modifiées
    A->>P: flip, si quelque chose a changé
```

Quand rien n'est animé, `Application` **attend** le prochain événement au lieu de tourner à vide : voir [la boucle](10-application.md#la-boucle).

## Organisation du code

```text
src/pygame_easy_gui/
├── datatypes/    Udim, Udim2, Vector2, Color3, séquences, IntValue
├── core/         Signal, décorateurs, mixins, GuiObject, EventManager, Application
├── components/   les modificateurs UI...
├── widgets/      Frame, TextLabel, TextButton, TextBox...
├── services/     Tween, Time, UserInput, Collection, Clipboard, Easing
├── render/       dessin, texte, cache d'images, surface de la fenêtre
└── utils/        ArgumentVerifier (contrôle des types)
```

`ArgumentVerifier` est l'outil interne derrière les erreurs `Arguments invalides pour ...` : le décorateur `@Verify` contrôle le type des arguments de certaines méthodes (`SetAttribute`, `AddTag`, opérations sur `Udim`…).
