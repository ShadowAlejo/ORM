import datetime as dt
from dataclasses import dataclass
from typing import Optional, Literal
from orm.annotations import Table, Pk, Column

EstadoMatricula = Literal["ACTIVA", "RETIRADA"]

@Table("matricula")
@dataclass
class Matricula:
    estudiante_id: int = Pk("estudiante_id")
    curso_id: int = Pk("curso_id")
    fecha_matricula: Optional[dt.datetime] = Column("fecha_matricula", nullable=False)
    estado: EstadoMatricula = Column("estado", nullable=False)
