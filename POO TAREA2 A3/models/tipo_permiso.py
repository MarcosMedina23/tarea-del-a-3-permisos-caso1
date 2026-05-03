# ============================================
# PROMPT UTILIZADO:
# "Necesito una clase TipoPermiso con atributos: id, descripción, remunerado.
#  Debe validar que la descripción no esté vacía y solo contenga letras."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# models/tipo_permiso.py
# PROPOSITO: Definir los tipos de permiso (Vacaciones, Médico, etc.)

from core import ValidationMixin

class TipoPermiso(ValidationMixin):
    """
    Clase TipoPermiso - Define las características de un permiso.
    
    TIPOS DE PERMISO PREDEFINIDOS:
    _________________________________________________________
    | ID | DESCRIPCIÓN           | REMUNERADO | DESCUENTA? |
    |----|-----------------------|------------|------------|
    | 1  | Vacaciones            | Sí         | No         |
    | 2  | Permiso médico        | Sí         | No         |
    | 3  | Maternidad/Paternidad | Sí         | No         |
    | 4  | Luto                  | Sí         | No         |
    | 5  | Asunto personal       | No         | Sí         |
    | 6  | Llegada tarde         | No         | Sí         |
    | 7  | Salida temprana       | No         | Sí         |
    | 8  | Estudio               | Sí         | No         |
    | 9  | Trámite personal      | No         | Sí         |
    | 10 | Emergencia familiar   | No         | Sí         |
    _________________________________________________________
    
    ¿Qué significa REMUNERADO?
    - REMUNERADO (Sí): El empleado SÍ recibe sueldo durante el permiso
    - NO REMUNERADO (No): El empleado NO recibe sueldo (se descuenta)
    """
    
    def __init__(self, id=None, descripcion="", remunerado=False):
        self._id = id
        self.descripcion = descripcion
        
        # Convertir a bool si viene como string 'S' o 'N'
        # Ejemplo: "S" → True, "N" → False
        self.remunerado = remunerado if isinstance(remunerado, bool) else (remunerado.upper() == 'S')
    
    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self, valor):
        self._id = valor
    
    @property
    def remunerado_str(self):
        """Propiedad para mostrar texto legible: 'Sí' o 'No'"""
        return "Sí" if self.remunerado else "No"
    
    def validate(self):
        """Valida que la descripción no esté vacía y solo tenga letras"""
        self.validate_not_empty(self.descripcion, "Descripción")
        self.validate_text_only(self.descripcion, "Descripción")
        return True
    
    def to_dict(self):
        """Convierte a diccionario para JSON"""
        return {
            "id": self.id,
            "descripcion": self.descripcion,
            "remunerado": self.remunerado
        }
    
    @staticmethod
    def from_dict(data):
        """Crea desde diccionario JSON"""
        return TipoPermiso(
            id=data.get("id"),
            descripcion=data.get("descripcion", ""),
            remunerado=data.get("remunerado", False)
        )