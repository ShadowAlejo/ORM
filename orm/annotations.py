# orm/annotations.py
from dataclasses import field

def Table(name: str):
    # decorator para clase: guarda el nombre de tabla en un atributo
    def deco(cls):
        cls.__table__ = name
        return cls
    return deco

def Column(name: str, *, nullable: bool = True):
    return field(default=None, metadata={"column": name, "nullable": nullable})

def Id(name: str = "id"):
    return field(default=None, metadata={"column": name, "pk": True, "generated": True})

def Pk(name: str):
    # para PK no autogenerada (ej. PK compuesta)
    return field(metadata={"column": name, "pk": True, "generated": False})
