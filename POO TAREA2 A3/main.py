# ============================================
# PROMPT UTILIZADO:
# "Necesito un main.py con barra de carga visual y que ejecute el menú.
#  Usar time.sleep para simular carga y gotoxy para posicionar."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# main.py
# PROPOSITO: Punto de entrada del sistema
#           Muestra una barra de carga y luego ejecuta el menú principal

import sys
import os
import time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core import Color, limpiar_pantalla, gotoxy
from views import Menu

def mostrar_carga():
    """
    Muestra una barra de carga visual.
    
    ¿CÓMO FUNCIONA?
    1. Limpia la pantalla
    2. Muestra "Cargando sistema..."
    3. Itera de 0 a 100
    4. Dibuja una barra progresiva: █ (sólido) y ░ (vacío)
    5. Time.sleep(0.02) crea el efecto de animación
    """
    limpiar_pantalla()
    gotoxy(25, 10)
    print(f"{Color.CYAN}Cargando sistema de permisos...{Color.RESET}")
    
    for i in range(101):
        gotoxy(25, 12)
        # i // 2: 0,0,1,1,2,2... (calcula cuántos █)
        # 50 - i//2: cuántos ░ (completa hasta 50 caracteres)
        barra = "█" * (i // 2) + "░" * (50 - i // 2)
        print(f"{Color.VERDE}{barra}{Color.RESET} {i}%")
        time.sleep(0.02)  # Pausa breve para efecto de carga
    
    time.sleep(0.5)  # Pausa final antes de entrar al sistema

def main():
    """Función principal del programa"""
    mostrar_carga()  # Primero muestra la barra de carga
    app = Menu()     # Crea el menú
    app.ejecutar()   # Ejecuta el bucle principal

if __name__ == "__main__":
    main()