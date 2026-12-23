import pygame
from pygame_easy_gui.core.Signal import LazySignal, FireLazy


class ButtonMixin:
    """
    Comportement commun aux boutons (TextButton, ImageButton).
    A placer AVANT la classe de base : class MonBouton(ButtonMixin, TextLabel)
    MouseButton1 = clic gauche, MouseButton2 = clic droit.
    """
    # Le survol / l'appui change la couleur ou l'image : la zone du bouton est redessinée
    _RenderAttributes = frozenset({"_Hovering", "_Pressed"})

    # Signaux créés au premier accès (voir LazySignal)
    MouseButton1Click = LazySignal()
    MouseButton1Down = LazySignal()
    MouseButton1Up = LazySignal()
    MouseButton2Click = LazySignal()
    MouseButton2Down = LazySignal()
    MouseButton2Up = LazySignal()
    Activated = LazySignal()

    def __init__(self):
        super().__init__()

        self.AutoButtonColor = True
        self.Active = True

    def _ApplyAutoColor(self, Color : tuple) -> tuple:
        """Assombrit la couleur au survol (15%) et au clic (30%) si AutoButtonColor"""
        if not (self.AutoButtonColor and self.Active and self._Hovering):
            return Color
        Factor = 0.7 if self._Pressed else 0.85
        return tuple(int(Channel * Factor) for Channel in Color[:3])

    def _GetBackgroundColor(self) -> tuple:
        return self._ApplyAutoColor(self.BackgroundColor3)

    def _OnMouseDown(self, Button : int, Pos : pygame.Vector2):
        if Button == 1:
            FireLazy(self, "MouseButton1Down")
        elif Button == 3:
            FireLazy(self, "MouseButton2Down")

    def _OnMouseUp(self, Button : int, Pos : pygame.Vector2, IsOver : bool):
        if Button == 1:
            FireLazy(self, "MouseButton1Up")
            if IsOver:
                FireLazy(self, "MouseButton1Click")
                FireLazy(self, "Activated")
        elif Button == 3:
            FireLazy(self, "MouseButton2Up")
            if IsOver:
                FireLazy(self, "MouseButton2Click")
