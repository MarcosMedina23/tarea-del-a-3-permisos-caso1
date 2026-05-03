# ============================================
# PROMPT UTILIZADO:
# "Necesito una clase Permiso con atributos: id, id_empleado, id_tipo_permiso,
#  fecha_desde, fecha_hasta, tipo (D/H), tiempo. Debe tener método
#  calcular_descuento() según si es remunerado o no."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# models/permiso.py
# PROPOSITO: Registrar la solicitud de permiso de un empleado

from datetime import datetime
from core import ValidationMixin

class Permiso(ValidationMixin):
    """
    Clase Permiso - Solicitud de permiso del personal.
    
    ====================================================
    EJEMPLO 1: PERMISO DE DÍAS (Vacaciones)
    ====================================================
    Empleado: Juan Pérez (sueldo $1000)
    Tipo: Vacaciones (Remunerado = Sí)
    fecha_desde: 2026-05-10
    fecha_hasta: 2026-05-14
    tipo: 'D' (días)
    tiempo: 5 días
    
    CÁLCULO DESCUENTO: 0 (porque es REMUNERADO)
    
    ====================================================
    EJEMPLO 2: PERMISO DE DÍAS NO REMUNERADO
    ====================================================
    Empleado: Juan Pérez (sueldo $1000)
    Tipo: Asunto personal (Remunerado = No)
    fecha_desde: 2026-05-10
    fecha_hasta: 2026-05-10
    tipo: 'D' (días)
    tiempo: 1 día
    
    CÁLCULO DESCUENTO:
    valor_día = sueldo / 30 = 1000 / 30 = $33.33
    descuento = valor_día × tiempo = 33.33 × 1 = $33.33
    
    ====================================================
    EJEMPLO 3: PERMISO DE HORAS NO REMUNERADO
    ====================================================
    Empleado: Juan Pérez (sueldo $1000)
    Tipo: Llegada tarde (Remunerado = No)
    fecha_desde: 2026-05-10
    fecha_hasta: 2026-05-10
    tipo: 'H' (horas)
    tiempo: 2 horas
    
    CÁLCULO DESCUENTO:
    valor_hora = sueldo / 240 = 1000 / 240 = $4.17
    descuento = valor_hora × tiempo = 4.17 × 2 = $8.33
    
    ====================================================
    EJEMPLO 4: PERMISO DE HORAS REMUNERADO
    ====================================================
    Empleado: Juan Pérez (sueldo $1000)
    Tipo: Permiso médico (Remunerado = Sí)
    fecha_desde: 2026-05-10
    fecha_hasta: 2026-05-10
    tipo: 'H' (horas)
    tiempo: 4 horas
    
    CÁLCULO DESCUENTO: 0 (porque es REMUNERADO)
    
    ====================================================
    ¿CUÁNDO USAR 'D' (DÍAS) y CUÁNDO USAR 'H' (HORAS)?
    ====================================================
    | TIPO | CUÁNDO USAR                    | EJEMPLO              |
    |------|--------------------------------|----------------------|
    | D    | Permiso de DÍAS COMPLETOS      | Vacaciones (5 días)  |
    | D    | Ausencia un día entero         | Permiso médico (1 día)|
    | H    | Llegada tarde (2 horas tarde)  | Llegar 2 horas tarde |
    | H    | Salida temprana                | Salir 3 horas antes  |
    """
    
    def __init__(self, id=None, id_empleado=None, id_tipo_permiso=None,
                 fecha_desde="", fecha_hasta="", tipo="D", tiempo=0):
        self._id = id
        self.id_empleado = id_empleado
        self.id_tipo_permiso = id_tipo_permiso
        self.fecha_desde = fecha_desde or datetime.now().strftime("%Y-%m-%d")
        self.fecha_hasta = fecha_hasta or self.fecha_desde
        self.tipo = tipo.upper() if tipo else "D"
        self.tiempo = float(tiempo) if tiempo else 0
    
    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self, valor):
        self._id = valor
    
    def validate(self):
        """Valida TODOS los datos del permiso"""
        self.validate_not_empty(self.id_empleado, "ID empleado")
        self.validate_not_empty(self.id_tipo_permiso, "ID tipo permiso")
        self.validate_not_future_date(self.fecha_desde)
        self.validate_not_future_date(self.fecha_hasta)
        self.validate_fechas(self.fecha_desde, self.fecha_hasta)
        self.validate_tipo_permiso(self.tipo)
        self.validate_positive_number(self.tiempo, "Tiempo")
        return True
    
    def calcular_descuento(self, sueldo_empleado, es_remunerado):
        """
        Calcula el descuento según el tipo de permiso.
        
        parámetros:
        - sueldo_empleado: sueldo mensual del empleado
        - es_remunerado: True si el permiso es remunerado (no descuenta)
        
        Retorna: monto del descuento en dólares
        
        ====================================================
        FÓRMULAS:
        ====================================================
        
        1. SI ES REMUNERADO:
           descuento = 0
           
        2. SI ES NO REMUNERADO + TIPO 'D' (DÍAS):
           descuento = (sueldo / 30) × tiempo
           
        3. SI ES NO REMUNERADO + TIPO 'H' (HORAS):
           descuento = (sueldo / 240) × tiempo
        
        ====================================================
        EJEMPLOS DE CÁLCULO:
        ====================================================
        
        Sueldo: $1000
        
        | Tipo    | Es Remunerado | Tiempo | Fórmula           | Descuento |
        |---------|---------------|--------|-------------------|-----------|
        | D (días)| Sí            | 5 días | 0                 | $0.00     |
        | D (días)| No            | 1 día  | 1000/30 × 1       | $33.33    |
        | H (horas)| Sí           | 4 horas| 0                 | $0.00     |
        | H (horas)| No           | 2 horas| 1000/240 × 2      | $8.33     |
        """
        if es_remunerado:
            return 0.0
        
        if self.tipo == 'D':
            # Descuento por días: sueldo mensual / 30 días
            valor_dia = sueldo_empleado / 30
            return round(valor_dia * self.tiempo, 2)
        else:  # tipo == 'H'
            # Descuento por horas: sueldo mensual / 240 horas
            valor_hora = sueldo_empleado / 240
            return round(valor_hora * self.tiempo, 2)
    
    def to_dict(self):
        """Convierte a diccionario para JSON"""
        return {
            "id": self.id,
            "id_empleado": self.id_empleado,
            "id_tipo_permiso": self.id_tipo_permiso,
            "fecha_desde": self.fecha_desde,
            "fecha_hasta": self.fecha_hasta,
            "tipo": self.tipo,
            "tiempo": self.tiempo
        }
    
    @staticmethod
    def from_dict(data):
        """Crea desde diccionario JSON"""
        return Permiso(
            id=data.get("id"),
            id_empleado=data.get("id_empleado"),
            id_tipo_permiso=data.get("id_tipo_permiso"),
            fecha_desde=data.get("fecha_desde", ""),
            fecha_hasta=data.get("fecha_hasta", ""),
            tipo=data.get("tipo", "D"),
            tiempo=data.get("tiempo", 0)
        )