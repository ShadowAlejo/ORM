import datetime as dt
from dataclasses import dataclass
from typing import Optional
from orm.annotations import Table, Id, Column

@Table("estudiante")
@dataclass
class Estudiante:
    id: Optional[int] = Id("id")
    cedula: str = Column("cedula", nullable=False)
    nombres: str = Column("nombres", nullable=False)
    apellidos: str = Column("apellidos", nullable=False)
    email: Optional[str] = Column("email", nullable=True)
    fecha_nacimiento: Optional[dt.date] = Column("fecha_nacimiento", nullable=True)
