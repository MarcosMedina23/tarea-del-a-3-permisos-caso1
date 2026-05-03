# ============================================
# PROMPT UTILIZADO:
# "Necesito dos decoradores: uno que repita una función mientras el
#  usuario responda 's', y otro que capture errores de validación y
#  los muestre sin romper el programa."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# core/decoradores.py
# PROPOSITO: Decoradores reutilizables para funcionalidades transversales
#            - @ask_continue: repite una función hasta que el usuario cancele
#            - @handle_errors: captura errores y los muestra sin detener el programa

from .colores import Color  # Para colores en mensajes

def ask_continue(message="¿Desea continuar? (s/n): "):
    """
    DECORADOR: Repite la función decorada mientras el usuario responda 's'.
    
    ¿Cómo funciona?
    1. Ejecuta la función original
    2. Pregunta al usuario si quiere continuar
    3. Si responde 's', vuelve a ejecutar (repite)
    4. Si responde otra cosa, termina
    
    Ejemplo de uso:
        @ask_continue("¿Registrar otro producto? (s/n): ")
        def crear_producto():
            # código para crear producto
            
    Esto permite registrar múltiples productos sin salir del menú.
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            results = []  # Guarda todos los resultados de cada iteración
            while True:
                # Ejecutar la función original
                result = func(*args, **kwargs)
                if result is not None:
                    results.append(result)
                
                # Preguntar si continuar
                respuesta = input(f"{Color.AMARILLO}{message}{Color.RESET}").strip().lower()
                if respuesta != "s":
                    break  # Salir del bucle
            return results
        return wrapper
    return decorator

def handle_errors(func):
    """
    DECORADOR: Captura errores y los muestra sin detener el programa.
    
    ¿Qué errores captura?
    - ValueError: errores de validación (cédula inválida, sueldo negativo, etc.)
    - Exception: cualquier otro error inesperado
    
    Ejemplo sin decorador (se rompe):
        def dividir(a, b):
            return a / b  # Si b=0, el programa se detiene
    
    Ejemplo con decorador (muestra error y sigue):
        @handle_errors
        def dividir(a, b):
            return a / b  # Si b=0, muestra "Error inesperado" y sigue
    """
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            # Error de validación (por ejemplo, cédula inválida)
            print(f"{Color.ROJO}❌ Error de validación: {e}{Color.RESET}")
            return None
        except Exception as e:
            # Error inesperado (por ejemplo, división por cero)
            print(f"{Color.ROJO}❌ Error inesperado: {e}{Color.RESET}")
            return None
    return wrapper