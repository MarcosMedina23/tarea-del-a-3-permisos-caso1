# ============================================
# PROMPT UTILIZADO:
# "Necesito un archivo __init__.py para controllers que exporte
#  todos los controladores: EmpleadoController, TipoPermisoController,
#  PermisoController"
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# controllers/__init__.py
# PROPOSITO: Exportar todos los controladores para importarlos con:
#            from controllers import EmpleadoController, TipoPermisoController, PermisoController

from .empleado_controller import EmpleadoController
from .tipo_permiso_controller import TipoPermisoController
from .permiso_controller import PermisoController

__all__ = ["EmpleadoController", "TipoPermisoController", "PermisoController"]