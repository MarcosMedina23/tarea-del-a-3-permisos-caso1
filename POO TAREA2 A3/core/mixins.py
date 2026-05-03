# ============================================
# PROMPT UTILIZADO:
# "Necesito un Mixin de validaciones que incluya:
#  - validación de cédula ecuatoriana (10 dígitos, módulo 10)
#  - validación de nombres (solo letras y espacios)
#  - validación de sueldo (mínimo 460, máximo 10000)
#  - validación de fechas (no futuras, desde <= hasta)
#  - validación de tipo de permiso (D o H)
#  También necesito un LogMixin para mensajes de éxito/error."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# core/mixins.py
# PROPOSITO: Proporcionar validaciones reutilizables para TODAS las clases
#            Un Mixin es una clase que NO se usa sola, sino que se hereda

import re  # Expresiones regulares (para validar nombres)
from datetime import datetime  # Para manejar fechas
from .colores import Color  # Para colores en mensajes

class ValidationMixin:
    """
    MIXIN DE VALIDACIONES.
    
    ¿Qué es un Mixin?
    Es una clase que no se instancia sola, sino que se "mezcla" con otras.
    Ejemplo: class Empleado(ValidationMixin):  # Hereda todas las validaciones
    
    Así, cualquier clase puede usar estos métodos sin repetir código.
    """
    
    @staticmethod
    def validate_not_empty(value, field_name):
        """
        VALIDACIÓN 1: Campo no vacío.
        
        Ejemplo: validate_not_empty(cedula, "Cédula")
        Si cedula está vacío → lanza ValueError: "Cédula no puede estar vacío"
        """
        if not str(value).strip():
            # .strip() elimina espacios al inicio y final
            raise ValueError(f"{field_name} no puede estar vacío")
        return True
    
    @staticmethod
    def validate_positive_number(value, field_name):
        """
        VALIDACIÓN 2: Número positivo (> 0).
        
        Ejemplo: validate_positive_number(sueldo, "Sueldo")
        Si sueldo es 0 o negativo → lanza ValueError
        """
        if float(value) <= 0:
            raise ValueError(f"{field_name} debe ser mayor a 0")
        return True
    
    @staticmethod
    def validate_cedula_ecuador(cedula):
        """
        VALIDACIÓN 3: Cédula ecuatoriana (10 dígitos + módulo 10)
        
        ALGORITMO DEL MÓDULO 10:
        
        EJEMPLO: Cédula "0944206267"
        
        Paso 1: Verificar que sean 10 dígitos y solo números
        Paso 2: Los primeros 2 dígitos son provincia (01-24) → 09 es válido
        Paso 3: Coeficientes fijos: [2,1,2,1,2,1,2,1,2]
        Paso 4: Multiplicar cada dígito por su coeficiente:
               0×2=0, 9×1=9, 4×2=8, 4×1=4, 2×2=4, 0×1=0, 6×2=12, 2×1=2, 6×2=12
        Paso 5: Si resultado >= 10, restar 9:
               0, 9, 8, 4, 4, 0, 3, 2, 3
        Paso 6: Sumar: 0+9+8+4+4+0+3+2+3 = 33
        Paso 7: Residuo de la suma / 10: 33 % 10 = 3
        Paso 8: Si residuo = 0 → verificador = 0, sino → verificador = 10 - residuo
               Verificador = 10 - 3 = 7
        Paso 9: El último dígito de la cédula DEBE ser 7 → 0944206267 ✅ VÁLIDA
        
        Retorna True si es válida, False si no.
        """
        # Verificar que no esté vacío y solo contenga números
        if not cedula or not cedula.isdigit():
            return False
        
        # Verificar longitud exacta de 10 dígitos
        if len(cedula) != 10:
            return False
        
        # Verificar provincia (los 2 primeros dígitos entre 01 y 24)
        provincia = int(cedula[:2])
        if provincia < 1 or provincia > 24:
            return False
        
        # Coeficientes fijos para el algoritmo
        coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
        total = 0
        
        # Calcular suma ponderada de los primeros 9 dígitos
        for i in range(9):
            valor = int(cedula[i]) * coeficientes[i]
            total += valor if valor < 10 else valor - 9
        
        # Calcular dígito verificador esperado
        digito_verificador = int(cedula[9])
        residuo = total % 10
        calculado = 10 - residuo if residuo != 0 else 0
        
        # Comparar
        return digito_verificador == calculado
    
    @staticmethod
    def validate_text_only(value, field_name):
        """
        VALIDACIÓN 4: Solo letras, espacios, tildes y eñes.
        
        Ejemplo: validate_text_only(nombre, "Nombre")
        "Daniel Pérez" ✅ válido
        "Daniel123" ❌ inválido (tiene números)
        """
        # Expresión regular: ^ = inicio, $ = fin
        # a-z = letras minúsculas, A-Z = mayúsculas
        # áéíóúñÑüÜ = letras con tilde y eñes
        # \s = espacios
        if not value or not re.match(r'^[a-zA-ZáéíóúñÑüÜ\s]+$', value):
            raise ValueError(f"{field_name} debe contener solo letras y espacios")
        return True
    
    @staticmethod
    def validate_salary_range(sueldo, min_sueldo=460, max_sueldo=10000):
        """
        VALIDACIÓN 5: Rango de sueldo.
        
        Mínimo: $460 (básico ecuatoriano 2024)
        Máximo: $10000 (límite de la cooperativa)
        
        Ejemplo: validate_salary_range(500) ✅ válido
                 validate_salary_range(400) ❌ inválido (menor al básico)
        """
        if sueldo < min_sueldo:
            raise ValueError(f"El sueldo no puede ser menor al básico (${min_sueldo})")
        if sueldo > max_sueldo:
            raise ValueError(f"El sueldo no puede exceder ${max_sueldo}")
        return True
    
    @staticmethod
    def validate_not_future_date(date_str):
        """
        VALIDACIÓN 6: Fecha no futura.
        
        Ejemplo: Si hoy es 03/05/2026:
        - "2026-05-03" ✅ válido (es hoy)
        - "2026-05-02" ✅ válido (es pasado)
        - "2026-05-04" ❌ inválido (es futuro)
        
        Formato requerido: YYYY-MM-DD (ej: 2026-05-03)
        """
        try:
            fecha = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Formato de fecha inválido. Use YYYY-MM-DD")
        
        # datetime.now().date() = fecha actual (sin hora)
        if fecha > datetime.now().date():
            raise ValueError("La fecha no puede ser futura")
        return True
    
    @staticmethod
    def validate_fechas(fecha_desde, fecha_hasta):
        """
        VALIDACIÓN 7: fecha_desde <= fecha_hasta.
        
        Ejemplo:
        - Desde: 2026-05-01, Hasta: 2026-05-10 ✅ válido
        - Desde: 2026-05-10, Hasta: 2026-05-01 ❌ inválido (desde es mayor)
        """
        d1 = datetime.strptime(fecha_desde, "%Y-%m-%d").date()
        d2 = datetime.strptime(fecha_hasta, "%Y-%m-%d").date()
        
        if d1 > d2:
            raise ValueError("La fecha desde no puede ser mayor a la fecha hasta")
        return True
    
    @staticmethod
    def validate_tipo_permiso(tipo):
        """
        VALIDACIÓN 8: Tipo de permiso (D o H).
        
        D = Días (permiso por días completos)
        H = Horas (permiso por horas)
        
        EJEMPLOS DE PERMISO:
        _________________________________________________________
        | TIPO | SIGNIFICADO         | EJEMPLO                |
        |------|---------------------|------------------------|
        | D    | Días completos      | Vacaciones (5 días)    |
        | D    | Días completos      | Permiso médico (2 días)|
        | H    | Horas               | Llegada tarde (2 horas)|
        | H    | Horas               | Salida temprana (3 hrs)|
        _________________________________________________________
        """
        if tipo not in ['D', 'H']:
            raise ValueError("Tipo debe ser 'D' (días) o 'H' (horas)")
        return True

class LogMixin:
    """
    MIXIN DE LOGGING (mensajes).
    
    Proporciona métodos para mostrar mensajes con colores.
    """
    
    def log_success(self, message):
        """Mensaje de éxito en VERDE con emoji ✅"""
        print(f"{Color.VERDE}✅ {message}{Color.RESET}")
    
    def log_error(self, message):
        """Mensaje de error en ROJO con emoji ❌"""
        print(f"{Color.ROJO}❌ {message}{Color.RESET}")
    
    def log_warning(self, message):
        """Mensaje de advertencia en AMARILLO con emoji ⚠️"""
        print(f"{Color.AMARILLO}⚠️ {message}{Color.RESET}")
    
    def log_info(self, message):
        """Mensaje informativo en AZUL con emoji ℹ️"""
        print(f"{Color.AZUL}ℹ️ {message}{Color.RESET}")