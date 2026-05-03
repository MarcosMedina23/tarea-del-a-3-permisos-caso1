# ============================================
# PROMPT UTILIZADO:
# "Necesito una clase para manejar colores en consola, y funciones para
#  limpiar pantalla, posicionar cursor y pausar la ejecución. Que sea
#  compatible con Windows y Linux/Mac."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# core/colores.py
# PROPOSITO: Definir colores ANSI para la consola y funciones de control de pantalla
# VALIDACIONES: No tiene validaciones (solo utilidades visuales)

import os  # Para ejecutar comandos del sistema operativo (cls/clear)

class Color:
    """
    Clase con constantes de colores ANSI.
    Se usan con: print(f"{Color.ROJO}Texto rojo{Color.RESET}")
    """
    NEGRO = '\033[30m'      # Color negro
    ROJO = '\033[91m'       # Color rojo brillante (para errores)
    VERDE = '\033[92m'      # Color verde (para éxitos)
    AMARILLO = '\033[93m'   # Color amarillo (para advertencias)
    AZUL = '\033[94m'       # Color azul (para información)
    MORADO = '\033[95m'     # Color morado (para títulos)
    CYAN = '\033[96m'       # Color cyan (para bordes)
    BLANCO = '\033[97m'     # Color blanco (texto normal)
    NEGRITA = '\033[1m'     # Texto en negrita
    RESET = '\033[0m'       # Reinicia el color al original

def gotoxy(x: int, y: int):
    """
    Posiciona el cursor en la columna X y fila Y de la consola.
    Ejemplo: gotoxy(10, 5) mueve el cursor a la columna 10, fila 5
    """
    # \033[{y};{x}H es el código ANSI para posicionar cursor
    # end='' evita que se agregue un salto de línea
    print(f"\033[{y};{x}H", end='')

def limpiar_pantalla():
    """Limpia completamente la pantalla de la consola."""
    # os.name == 'nt' significa Windows (usa 'cls')
    # else: Linux/Mac (usa 'clear')
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar(mensaje: str = "Presione Enter para continuar..."):
    """
    Pausa la ejecución hasta que el usuario presione Enter.
    Ejemplo: pausar("Presiona una tecla...")
    """
    input(f"{Color.AMARILLO}{mensaje}{Color.RESET}")