import inspect


class Field:
    # Descriptor: prüft jede Zuweisung gegen den Typ

    def __init__(self, typ):
        self.typ = typ

    # Hook aus dem Datenmodell: liefert den Attributnamen
    def __set_name__(self, owner, name):
        self.name = name
        self.slot = "_" + name

    # Lesen: Wert aus dem versteckten Slot holen
    def __get__(self, obj, owner=None):
        if obj is None:
            return self
        return getattr(obj, self.slot)

    # Schreiben: erst prüfen, dann in den Slot legen
    def __set__(self, obj, value):
        if not isinstance(value, self.typ):
            raise TypeError(f"{self.name}: {self.typ.__name__} erwartet")
        setattr(obj, self.slot, value)


class Model:
    # Basisklasse: macht aus Annotationen echte Felder

    # läuft automatisch bei jeder Unterklasse
    def __init_subclass__(cls, **kw):
        super().__init_subclass__(**kw)
        for name, typ in inspect.get_annotations(cls).items():
            field = Field(typ)
            field.__set_name__(cls, name)   # Klasse steht schon: selbst rufen
            setattr(cls, name, field)

    # jede Zuweisung läuft durch Field.__set__
    def __init__(self, **kw):
        for name, value in kw.items():
            setattr(self, name, value)


class User(Model):
    name: str
    age: int