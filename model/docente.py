from dataclasses import dataclass
from typing import Optional

@dataclass
class Docente:
    id: Optional[int] = None
    cedula: str = ""
    nombres: str = ""
    apellidos: str = ""
    email: Optional[str] = None
    depto_id: int = 0   # FK a departamento.id
