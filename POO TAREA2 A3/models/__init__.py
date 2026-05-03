# ============================================
# PROMPT UTILIZADO:
# "Necesito un archivo __init__.py para la carpeta models que exporte
#  todas las clases: Empleado, TipoPermiso, Permiso."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# models/__init__.py
# PROPOSITO: Exportar todos los modelos para importarlos con:
#            from models import Empleado, TipoPermiso, Permiso

from .empleado import Empleado
from .tipo_permiso import TipoPermiso
from .permiso import Permiso

__all__ = ["Empleado", "TipoPermiso", "Permiso"]