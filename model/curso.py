from dataclasses import dataclass
from typing import Optional

@dataclass
class Curso:
    id: Optional[int] = None
    codigo: str = ""
    nombre: str = ""
    creditos: int = 0
    docente_id: Optional[int] = None  # FK nullable
