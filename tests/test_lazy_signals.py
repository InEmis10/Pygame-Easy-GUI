from pygame_easy_gui import ScreenGui, TextButton, TextLabel, Udim2, Signal, LazySignal, FireLazy, GuiObject
from conftest import Click

LAZY_NAMES = ("MouseEnter", "MouseLeave", "MouseMoved", "MouseWheel", "InputBegan", "InputEnded",
              "MouseButton1Click", "MouseButton1Down", "MouseButton1Up",
              "MouseButton2Click", "MouseButton2Down", "MouseButton2Up", "Activated",
              "TextChanged", "AttributeChanged", "_ChangedSignal")


def test_SignalsNotCreatedUntilAccessed():
    Button = TextButton()
    Button.Text = "Hello"                    # déclenche TextChanged et Changed en interne
    Button.SetAttribute("Health", 10)       # déclenche AttributeChanged en interne
    for Name in LAZY_NAMES:
        assert Name not in Button.__dict__, Name


def test_AccessReturnsSameSignal():
    Button = TextButton()
    First = Button.MouseButton1Click
    assert isinstance(First, Signal)
    assert Button.MouseButton1Click is First
    assert TextButton().MouseButton1Click is not First   # un signal par instance


def test_LazySignalStillFires(MousePos):
    Gui = ScreenGui()
    Button = TextButton.New(Gui, Size=Udim2(0, 100, 0, 50), Position=Udim2(0, 100, 0, 100))
    Log = []
    Button.MouseButton1Click.Connect(lambda: Log.append("Click"))
    Button.TextChanged.Connect(Log.append)
    Button.Changed.Connect(lambda Name: Log.append(("Changed", Name)))

    MousePos[0] = (150, 120)
    Click(Gui, (150, 120))
    Button.Text = "New"
    assert Log == ["Click", "New", ("Changed", "Text")]
    # Les signaux jamais utilisés n'ont toujours pas été créés
    assert "MouseButton2Click" not in Button.__dict__


def test_DestroyDisconnectsLazySignals():
    Label = TextLabel()
    Log = []
    Label.TextChanged.Connect(Log.append)
    Label.Destroy()
    FireLazy(Label, "TextChanged", "x")
    assert Log == []


def test_CustomLazySignal():
    class MyObject(GuiObject):
        Clicked = LazySignal()

    Obj = MyObject()
    FireLazy(Obj, "Clicked", 1)             # jamais créé : ne fait rien
    assert "Clicked" not in Obj.__dict__
    Log = []
    Obj.Clicked.Connect(Log.append)
    FireLazy(Obj, "Clicked", 2)
    assert Log == [2]
    assert isinstance(MyObject.Clicked, LazySignal)
