# 11 - Rendu et performances

[Sommaire](README.md) · Précédent : [Application](10-application.md) · Suivant : [Créer un composant](12-creer-un-composant.md)

## Principe

**Un objet qui ne change pas n'est jamais redessiné.**

```mermaid
flowchart LR
    P["Obj.Text = ..."] --> D["Ancienne et nouvelle zone<br/>de l'objet notées"]
    D --> M["Au rendu : zones<br/>fusionnées"]
    M --> R["Seuls les objets qui touchent<br/>ces zones sont redessinés"]
```

Réassigner la même valeur ne coûte rien. Au-delà de 24 zones, elles sont réunies en une ; au-delà de 60 % de l'écran, tout est redessiné.

## Ordre de dessin

Pour chaque objet : son fond, sa bordure et son contour, puis son texte ou son image, puis ses **enfants** par `ZIndex`, puis ce qui passe par-dessus (barres de défilement).

`ZIndex` ne compare que des **frères** : un enfant ne peut pas passer devant un objet placé au-dessus de son parent. Pour une fenêtre modale ou une infobulle, l'attacher directement au `ScreenGui`, ou à un `ScreenGui` de `DisplayOrder` supérieur.

## Trois façons d'afficher

| Situation | Appel |
| --- | --- |
| `Application` | Automatique |
| Jeu qui redessine l'écran à chaque frame | `Gui.Draw(Screen)` : la GUI est gardée dans un calque, collé d'un coup |
| Boucle maison, fond immobile | `Gui.Render(Screen, Background)` : ne touche que les zones modifiées |

```python
import pygame
from pygame_easy_gui import ScreenGui

pygame.init()
Screen = pygame.display.set_mode((800, 600))
Gui = ScreenGui()

Rects = Gui.Render(Screen, Background=(30, 30, 30))   # couleur, ou Surface de la taille de l'écran
pygame.display.update(Rects)                          # [] si rien n'a changé
```

## Quand forcer un redessin

| Tu as changé… | Appeler |
| --- | --- |
| Une propriété publique d'un widget ou d'un modificateur | Rien |
| `App.BackgroundColor3`, ou dessiné toi-même sur la fenêtre | `App.RequestRedraw()` |
| Le `Background` donné à `Render` | `Gui.ForceRedraw()` |
| Le contenu d'une `Surface` utilisée comme `Image` | `Label.ReloadImage()` |
| Un attribut privé dans ton propre composant | `self._MarkRenderDirty()`, ou [`_RenderAttributes`](12-creer-un-composant.md) |

## Caches

| Cache | Contenu | Limite |
| --- | --- | --- |
| Images | Fichiers chargés, partagés entre widgets | Aucune |
| Variantes d'images | Tailles, teintes | 16 par image |
| Texte | Rendu de chaque label | 1 par label |
| Polices | Par fichier et taille | Aucune, vidé par `pygame.quit()` |
| Fonds semi-transparents | Par taille, couleur, rayon | 128 |
| Dégradés | Par taille et réglages | 64 |

`pygame_easy_gui.render.ImageCache.Invalidate()` vide le cache d'images ; avec un chemin ou une `Surface` en argument, seulement cette image.

## Conseils

- Animer `Position` coûte moins qu'animer `Size` : une nouvelle taille oblige à refaire dégradé, image et texte.
- Éviter d'animer longtemps `TextSize`, ou `TextScaled` sur un widget dont la taille change sans cesse.
- Cacher (`Visible = False`) une page non affichée plutôt que la laisser sous une autre.
- Annuler les tweens sans fin dès qu'ils ne sont plus visibles.
