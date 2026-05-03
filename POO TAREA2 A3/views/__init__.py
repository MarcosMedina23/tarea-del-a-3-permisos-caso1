# ============================================
# PROMPT UTILIZADO:
# "Necesito un archivo __init__.py para views que exporte la clase Menu."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# views/__init__.py
# PROPOSITO: Exportar el menú para importarlo con: from views import Menu

from .menu import Menu

__all__ = ["Menu"]