# ============================================
# PROMPT UTILIZADO:
# "Necesito una clase Empleado con atributos: id, cédula, nombre, sueldo.
#  Debe tener propiedad valor_hora = sueldo / 240. Debe validar cédula,
#  nombre y sueldo usando ValidationMixin."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# models/empleado.py
# PROPOSITO: Representar a un empleado del sistema

from core import ValidationMixin
from core.colores import Color

class Empleado(ValidationMixin):
    """
    Clase Empleado - Representa a una persona que puede solicitar permisos.
    
    ATRIBUTOS:
    - id: Identificador único (se genera automáticamente)
    - cedula: 10 dígitos, validada con módulo 10 (solo personas naturales)
    - nombre: Solo letras, espacios y tildes
    - sueldo: Entre $460 (básico) y $10000 (máximo)
    - valor_hora: Propiedad calculada = sueldo / 240 (NO se guarda en JSON)
    """
    
    def __init__(self, id=None, cedula="", nombre="", sueldo=0):
        """
        Constructor del empleado.
        El ID se asigna después (cuando se guarda en JSON)
        """
        self._id = id                      # ID privado (con getter/setter)
        self.cedula = cedula               # Cédula (10 dígitos)
        self.nombre = nombre               # Nombre (solo letras)
        self.sueldo = float(sueldo) if sueldo else 0  # Sueldo (float)
    
    @property
    def id(self):
        """Getter del ID - permite acceso como empleado.id (sin paréntesis)"""
        return self._id
    
    @id.setter
    def id(self, valor):
        """Setter del ID - permite asignación como empleado.id = 5"""
        self._id = valor
    
    @property
    def valor_hora(self):
        """
        PROPIEDAD CALCULADA: valor hora del empleado.
        
        FÓRMULA: sueldo / 240 horas mensuales
        EJEMPLO: Si sueldo = $800, valor_hora = 800/240 = $3.33
        
        Nota: Esto es una propiedad, NO se guarda en JSON.
        """
        return round(self.sueldo / 240, 2)
    
    def validate(self):
        """
        Valida TODOS los campos del empleado.
        
        EJEMPLO DE USO:
            empleado = Empleado(cedula="0944206267", nombre="Juan", sueldo=800)
            empleado.validate()  # Si algo falla, lanza ValueError
        """
        self.validate_not_empty(self.cedula, "Cédula")
        self.validate_not_empty(self.nombre, "Nombre")
        self.validate_text_only(self.nombre, "Nombre")
        self.validate_positive_number(self.sueldo, "Sueldo")
        self.validate_salary_range(self.sueldo)
        
        if not self.validate_cedula_ecuador(self.cedula):
            raise ValueError(f"{Color.ROJO}Cédula inválida (10 dígitos, módulo 10){Color.RESET}")
        
        return True
    
    def to_dict(self):
        """
        Convierte el objeto a diccionario para guardar en JSON.
        
        EJEMPLO:
            empleado = Empleado(id=1, cedula="0944206267", nombre="Juan", sueldo=800)
            empleado.to_dict() → 
            {"id": 1, "cedula": "0944206267", "nombre": "Juan", "sueldo": 800.0}
        """
        return {
            "id": self.id,
            "cedula": self.cedula,
            "nombre": self.nombre,
            "sueldo": self.sueldo
        }
    
    @staticmethod
    def from_dict(data):
        """
        Crea un objeto Empleado desde un diccionario (cargado de JSON).
        
        EJEMPLO:
            data = {"id": 1, "cedula": "0944206267", "nombre": "Juan", "sueldo": 800}
            empleado = Empleado.from_dict(data)
        """
        return Empleado(
            id=data.get("id"),
            cedula=data.get("cedula", ""),
            nombre=data.get("nombre", ""),
            sueldo=data.get("sueldo", 0)
        )