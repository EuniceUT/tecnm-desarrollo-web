"""Repositorios del proyecto.

En el Hito 3 cada repositorio recibe la sesión de la petición (`get_db`);
ya no hay instancias globales en memoria.
"""
from .tablero_repo import TableroRepositorio
from .tarea_repo import TareaRepositorio
from .usuario_repo import UsuarioInterno, UsuarioRepositorio

__all__ = [
    "UsuarioInterno",
    "UsuarioRepositorio",
    "TableroRepositorio",
    "TareaRepositorio",
]
