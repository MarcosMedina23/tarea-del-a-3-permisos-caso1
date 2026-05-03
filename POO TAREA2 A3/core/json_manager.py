# ============================================
# PROMPT UTILIZADO:
# "Necesito una clase para manejar persistencia en archivos JSON.
#  Debe tener métodos load(), save(), generate_id(). Debe crear
#  automáticamente el directorio si no existe."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# core/json_manager.py
# PROPOSITO: Gestionar la persistencia de datos en archivos JSON
#            Permite guardar y cargar datos, y generar IDs automáticos

import json  # Para trabajar con formato JSON
import os    # Para verificar si archivos/directorios existen
from typing import List  # Para type hints de listas

class JsonManager:
    """
    Gestor de persistencia para archivos JSON.
    
    Ejemplo de uso:
        db = JsonManager("data/empleados.json")
        datos = db.load()           # Cargar datos
        db.save(datos)              # Guardar datos
        nuevo_id = db.generate_id() # Obtener próximo ID
    """
    
    def __init__(self, filename: str):
        """
        Constructor del gestor.
        filename: ruta del archivo JSON (ej: "data/empleados.json")
        """
        self.filename = filename
    
    def load(self) -> List[dict]:
        """
        Carga los datos desde el archivo JSON.
        Retorna: Lista de diccionarios (cada diccionario es un registro)
        
        Si el archivo no existe, retorna lista vacía [].
        Si el JSON está corrupto, retorna lista vacía.
        """
        # Verificar si el archivo existe
        if not os.path.exists(self.filename):
            return []  # Archivo no existe, retornar lista vacía
        
        try:
            # Abrir archivo en modo lectura con encoding UTF-8
            with open(self.filename, "r", encoding="utf-8") as file:
                return json.load(file)  # Convertir JSON a Python (lista de dicts)
        except json.JSONDecodeError:
            # Si el archivo está corrupto o vacío
            return []
    
    def save(self, data: List[dict]) -> bool:
        """
        Guarda los datos en el archivo JSON.
        data: Lista de diccionarios a guardar
        Retorna: True si se guardó correctamente, False si hubo error
        
        Crea automáticamente el directorio si no existe.
        """
        try:
            # Obtener el directorio del archivo (ej: "data" de "data/empleados.json")
            directory = os.path.dirname(self.filename)
            
            # Si el directorio no existe, crearlo (con todos los padres)
            if directory and not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
            
            # Abrir archivo en modo escritura con encoding UTF-8
            with open(self.filename, "w", encoding="utf-8") as file:
                # indent=2: sangría de 2 espacios para legibilidad
                # ensure_ascii=False: permite caracteres como tildes o eñes
                json.dump(data, file, indent=2, ensure_ascii=False)
            return True
        except Exception:
            # Si algo sale mal (permisos, disco lleno, etc.)
            return False
    
    def generate_id(self) -> int:
        """
        Genera un ID automático para un nuevo registro.
        Retorna: El siguiente ID disponible (máximo ID actual + 1)
        
        Ejemplo: Si existen IDs [1, 2, 3], retorna 4.
                 Si no hay datos, retorna 1.
        """
        data = self.load()  # Cargar todos los registros
        
        if not data:
            return 1  # No hay datos, empezar desde 1
        
        # Buscar el ID más alto entre todos los registros
        # item.get("id", 0): si no tiene "id", usar 0
        max_id = max(item.get("id", 0) for item in data)
        
        # Retornar el siguiente ID
        return max_id + 1