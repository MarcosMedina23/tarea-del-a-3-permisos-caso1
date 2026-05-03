# ============================================
# PROMPT UTILIZADO:
# "Necesito un archivo __init__.py que exporte todos los módulos
#  de la carpeta core para poder importarlos fácilmente."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# core/__init__.py
# PROPOSITO: Exportar todos los módulos de core para importarlos con:
#            from core import Color, CrudInterface, JsonManager, etc.

from .colores import Color, gotoxy, limpiar_pantalla, pausar
from .decoradores import ask_continue, handle_errors
from .interfaces import CrudInterface
from .json_manager import JsonManager
from .mixins import ValidationMixin, LogMixin

# __all__ lista lo que se exporta con "from core import *"
__all__ = [
    "Color", "gotoxy", "limpiar_pantalla", "pausar",
    "ask_continue", "handle_errors", "CrudInterface",
    "JsonManager", "ValidationMixin", "LogMixin",
]