import traceback


class Connection:
    def __init__(self, Signal: "Signal", Callback):
        self._Signal = Signal
        self._Callback = Callback
        self.Connected = True

    def Disconnect(self):
        if self.Connected:
            self.Connected = False
            if self in self._Signal._Connections:
                self._Signal._Connections.remove(self)

    def __call__(self, *args, **kwargs):
        # Après `@Signal.Connect` (ou `@Signal`), le nom de la fonction désigne la Connection :
        # elle reste appelable comme la fonction d'origine.
        return self._Callback(*args, **kwargs)


class Signal:
    def __init__(self):
        self._Connections: list[Connection] = []

    def Connect(self, Callback) -> Connection:
        Conn = Connection(self, Callback)
        self._Connections.append(Conn)
        return Conn

    def Once(self, Callback) -> Connection:
        Holder = {}

        def Wrapper(*args, **kwargs):
            Holder["Conn"].Disconnect()
            Callback(*args, **kwargs)

        Conn = self.Connect(Wrapper)
        Holder["Conn"] = Conn
        return Conn

    def Fire(self, *args, **kwargs):
        # Une erreur dans un callback est affichée mais n'empêche pas les suivants de s'exécuter
        for Conn in list(self._Connections):
            if Conn.Connected:
                try:
                    Conn._Callback(*args, **kwargs)
                except Exception:
                    traceback.print_exc()

    def DisconnectAll(self):
        for Conn in list(self._Connections):
            Conn.Disconnect()

    def __call__(self, Callback):
        return self.Connect(Callback)


class LazySignal:
    """Déclare un signal créé seulement au premier accès (économise la mémoire des signaux jamais utilisés).

        class MonBouton(GuiObject):
            Clicked = LazySignal()      # au lieu de self.Clicked = Signal() dans __init__

    S'utilise ensuite comme un attribut normal : Bouton.Clicked.Connect(...).
    Pour le déclencher depuis la lib sans le créer inutilement : FireLazy(Bouton, "Clicked", ...).
    """
    __slots__ = ("Name",)

    def __set_name__(self, Owner, Name):
        self.Name = Name

    def __get__(self, Obj, Owner=None):
        if Obj is None:
            return self
        Created = Signal()
        Obj.__dict__[self.Name] = Created   # les accès suivants trouvent directement l'instance
        return Created


def FireLazy(Obj, Name : str, *args, **kwargs):
    """Déclenche le signal Name de Obj seulement s'il a déjà été créé (sinon personne n'y est connecté)"""
    Existing = Obj.__dict__.get(Name)
    if Existing is not None:
        Existing.Fire(*args, **kwargs)
