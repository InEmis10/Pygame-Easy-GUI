# 14 - Pièges et dépannage

[Sommaire](README.md) · Précédent : [Recettes](13-recettes.md)

## Rien ne s'affiche

| Vérifier | Détail |
| --- | --- |
| `Size` | Nulle par défaut |
| Le parent | L'objet doit descendre d'un `ScreenGui` |
| `App.Gui.Add(Gui)` | Le `ScreenGui` doit être ajouté à l'application |
| `Visible`, `Enabled` | Y compris sur les ancêtres |
| Transparence | `GuiObject` est transparent par défaut ; `1` = invisible |
| `Scale` | En `Scale`, un parent de taille nulle donne une taille nulle |
| Le recouvrement | Un frère avec un `ZIndex` supérieur ? |

## Le clic ne fait rien

- `Active` vaut `False` (cas de `TextLabel` et `ImageLabel`).
- Un objet `Active` est posé dessus, souvent une `Frame` transparente : mettre `Active=False` sur celle-ci.
- La souris a été relâchée en dehors du bouton.
- `Connect(Fonction())` au lieu de `Connect(Fonction)`.
- La fonction plante : l'erreur est dans la console, l'appli continue.
- Mauvais nombre d'arguments : `MouseButton1Click` n'en transmet aucun, `FocusLost` en transmet un.

Pour savoir qui reçoit la souris : `print(Gui.EventManager.GetObjectAt(pygame.mouse.get_pos()))`.

## La position est ignorée

Le parent a un `UIListLayout` ou un `UIGridLayout`. Utiliser `LayoutOrder`, ou sortir l'objet de ce parent. Dans une grille, `Size` est ignorée aussi.

## L'affichage ne se met pas à jour

- Un **attribut privé** a changé dans un composant personnalisé : voir [`_RenderAttributes`](12-creer-un-composant.md#attributs-privés-et-redessin).
- Une `Surface` a été redessinée : `ReloadImage()`.
- `App.BackgroundColor3` a changé : `App.RequestRedraw()`.
- Une liste a été modifiée sur place : assigner une nouvelle valeur.
- Une faute de frappe : `Obj.Txet = "..."` ne lève pas d'erreur (`New`, si).

## La fenêtre se fige

`time.sleep()`, un gros calcul ou un accès réseau dans une fonction connectée bloque la boucle. Utiliser [`TimeService`](09-services.md#timeservice) ou un [thread avec une file](13-recettes.md#travail-long-sans-figer-la-fenêtre).

## L'animation ou Heartbeat est saccadé

`Application` dort quand rien n'est animé : voir [la boucle](10-application.md#la-boucle).

## La croix ne ferme plus la fenêtre

Une méthode `@OnEvent(pygame.QUIT)` a remplacé celle de la lib : voir [OnEvent](07-evenements.md#onevent).

## UserInputService ne réagit pas

Ses signaux ne marchent qu'avec `Application`, pas dans une boucle maison. Vérifier aussi que `GameProcessed` n'écarte pas l'événement.

## Un seul bouton a les coins arrondis

Le même `UICorner` a été ajouté à plusieurs objets : il n'a qu'un parent. En créer un par objet.

## Messages d'erreur

| Message | Cause |
| --- | --- |
| `'Frame' n'a pas de propriété '...'` | Nom mal écrit dans `New` ou un modificateur |
| `Udim2 est immuable...` | `Obj.Size.X = ...` : assigner un nouvel `Udim2` |
| `Invalid arguments for Udim2` | Il faut 4 nombres ou 2 `Udim` |
| `Arguments invalides pour ...` | Mauvais type, ex. un nom d'attribut qui n'est pas une `str` |
| `Impossible d'utiliser un objet détruit` | `AddChild` après `Destroy()` |
| `... cela créerait une boucle` | Objet ajouté à son propre descendant |
| `Impossible d'animer '...'` | La cible n'a pas le même type que la valeur actuelle |
| `La TextBox doit être dans un ScreenGui...` | `CaptureFocus()` avant d'attacher la `TextBox` |
| `Color3 attend des valeurs entre 0 et 255` | Couleur hors limites |
| `... n'est pas instanciable` | `KeyCode`, `UserInputService`… s'utilisent sans parenthèses |

## Différences avec Roblox

| Roblox | Ici |
| --- | --- |
| `Instance.new("Frame")` | `Frame()` ou `Frame.New(...)` |
| `UDim2.new(...)`, `Color3.new(0-1)` | `Udim2(...)`, `Color3(0-255)` |
| `Enum.TextXAlignment.Left` | `"left"` |
| `Enum.KeyCode.W`, `Enum.UserInputType.Keyboard` | `KeyCode.W`, `UserInputType.Keyboard` |
| `:Connect(function() end)` | `.Connect(fonction)` |
| `AbsolutePosition`, `AbsoluteSize` | `GetAbsPosition()`, `GetAbsSize()` |
| `task.delay`, `task.wait` | `TimeService.Delay` ; pas d'attente bloquante |
| `RunService.Heartbeat` | `App.Heartbeat`, qui ralentit au repos |
| `ZIndex` global possible | Entre frères uniquement |
| `:Clone()` | N'existe pas : écrire une fonction de création |
