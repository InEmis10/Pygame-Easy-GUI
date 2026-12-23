import pygame
from pygame_easy_gui.core.Signal import LazySignal


class InputMixin:
    """
    Signaux et hooks d'entrée communs à tous les GuiObject.
    Seuls les objets avec Active = True reçoivent les événements souris (et bloquent ce qu'il y a dessous).
    Les hooks _On... sont appelés par l'EventManager : les redéfinir pour créer un composant interactif.
    """
    _CanFocus = False

    # Signaux créés au premier accès (voir LazySignal)
    MouseEnter = LazySignal()
    MouseLeave = LazySignal()
    MouseMoved = LazySignal()   # (X, Y)
    MouseWheel = LazySignal()   # (X, Y) : Y > 0 = molette vers le haut
    InputBegan = LazySignal()   # (pygame.Event)
    InputEnded = LazySignal()   # (pygame.Event)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self._Hovering = False
        self._Pressed = False

    def _CapturesPoint(self, Pos : pygame.Vector2) -> bool:
        """True = l'objet reçoit le clic à ce point même si un enfant est dessus (ex: barre de défilement)"""
        return False

    def _OnMouseDown(self, Button : int, Pos : pygame.Vector2):
        pass

    def _OnMouseUp(self, Button : int, Pos : pygame.Vector2, IsOver : bool):
        pass

    def _OnMouseDrag(self, Pos : pygame.Vector2):
        pass

    def _OnMouseWheel(self, X : int, Y : int) -> bool:
        """Retourne True si la molette a été utilisée (sinon elle remonte au parent)"""
        return False

    def _OnFocus(self):
        pass

    def _OnFocusLost(self, EnterPressed : bool):
        pass

    def _OnKeyDown(self, Event : pygame.event.Event):
        pass

    def _OnTextInput(self, Text : str):
        pass
