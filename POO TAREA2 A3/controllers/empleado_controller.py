# ============================================
# PROMPT UTILIZADO:
# "Necesito un controlador para Empleado con CRUD completo:
#  - create(): crear empleado con validaciones y confirmación
#  - read(): listar empleados en tabla
#  - update(): actualizar nombre o sueldo
#  - delete(): eliminar solo si no tiene permisos asociados
#  - find_by_id(), find_by_cedula(): búsquedas
#  Usar ValidationMixin, LogMixin, CrudInterface, JsonManager"
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# controllers/empleado_controller.py
# PROPOSITO: Controlador para gestionar TODAS las operaciones CRUD de empleados
#           Este es el "puente" entre la interfaz (menú) y los datos (JSON)

import re  # Para expresiones regulares (validación de nombre)
from core import CrudInterface, JsonManager, LogMixin, ValidationMixin
from core.colores import Color
from models import Empleado

class EmpleadoController(CrudInterface, ValidationMixin, LogMixin):
    """
    Controlador de empleados.
    
    ¿QUÉ HACE UN CONTROLADOR?
    - Recibe peticiones desde el menú
    - Valida los datos
    - Crea/modifica/elimina objetos
    - Guarda/carga desde JSON
    - Retorna resultados al menú
    
    HEREDA DE:
    - CrudInterface: obliga a tener create, read, update, delete, find_by_id
    - ValidationMixin: tiene validaciones (cédula, nombre, sueldo...)
    - LogMixin: tiene métodos log_success, log_error, log_warning, log_info
    """
    
    DATA_FILE = "data/empleados.json"  # Ruta del archivo JSON
    
    def __init__(self):
        """Inicializa el controlador cargando los datos del JSON"""
        self.db = JsonManager(self.DATA_FILE)  # Gestor de persistencia
        self.empleados = self.db.load()        # Lista de empleados (diccionarios)
    
    # ==================== CREATE ====================
    
    def create(self, cedula=None, nombre=None, sueldo=None) -> bool:
        """
        Crea un nuevo empleado.
        
        ¿CÓMO FUNCIONA?
        1. Si no se pasan parámetros, los solicita por consola
        2. Valida: cédula (10 dígitos + módulo 10), nombre (solo letras), sueldo (460-10000)
        3. Muestra el valor hora calculado
        4. Pregunta "¿Desea guardar? 1. Sí 2. No"
        5. Si confirma, guarda en JSON y retorna True
        
        EJEMPLO DE USO (desde menú):
            empleado_ctrl.create()
        
        RETORNA: True si se creó exitosamente, False si hubo error
        """
        # Si no se pasaron parámetros (caso normal), pedir por consola
        if cedula is None:
            # ========== ENCABEZADO DEL FORMULARIO ==========
            print(f"\n{Color.CYAN}{'='*50}{Color.RESET}")
            print(f"{Color.VERDE}   REGISTRO DE EMPLEADO{Color.RESET}")
            print(f"{Color.CYAN}{'='*50}{Color.RESET}")
            print(f"{Color.AMARILLO}ID: [GENERADO AUTOMÁTICAMENTE]{Color.RESET}\n")
            print(f"{Color.CYAN}NOTA: La cédula debe tener 10 dígitos (persona natural){Color.RESET}\n")
            
            # ========== PEDIR DATOS ==========
            cedula = input(f"{Color.AZUL}Cédula (10 dígitos): {Color.RESET}").strip()
            nombre = input(f"{Color.AZUL}Nombre completo: {Color.RESET}").strip()
            
            # ========== VALIDACIÓN DE NOMBRE ==========
            # Expresión regular: solo letras may/min, tildes, eñes, espacios
            if not re.match(r'^[a-zA-ZáéíóúñÑüÜ\s]+$', nombre):
                self.log_error("El nombre solo debe contener letras y espacios")
                return False
            
            # ========== VALIDACIÓN DE LONGITUD DE CÉDULA ==========
            if len(cedula) != 10:
                self.log_error("La cédula debe tener EXACTAMENTE 10 dígitos")
                return False
            
            # ========== VALIDACIÓN DE QUE SEA SOLO NÚMEROS ==========
            if not cedula.isdigit():
                self.log_error("La cédula debe contener solo números")
                return False
            
            # ========== VALIDACIÓN DE SUELDO ==========
            try:
                sueldo = float(input(f"{Color.AZUL}Sueldo: ${Color.RESET}"))
                if sueldo < 460:
                    self.log_error("El sueldo no puede ser menor al básico ($460)")
                    return False
                if sueldo > 10000:
                    self.log_error("El sueldo no puede exceder $10000")
                    return False
            except ValueError:
                self.log_error("Sueldo inválido")
                return False
            
            # ========== MOSTRAR VALOR HORA CALCULADO ==========
            valor_hora = round(sueldo / 240, 2)
            print(f"\n{Color.CYAN}{'-'*50}{Color.RESET}")
            print(f"{Color.VERDE}Valor hora calculado: ${valor_hora:.2f}{Color.RESET}")
            print(f"{Color.CYAN}{'-'*50}{Color.RESET}")
            
            # ========== CONFIRMACIÓN ANTES DE GUARDAR ==========
            print(f"{Color.AZUL}¿Desea guardar este empleado?{Color.RESET}")
            print(f"  {Color.VERDE}1.{Color.RESET} Sí")
            print(f"  {Color.ROJO}2.{Color.RESET} No")
            opcion = input(f"{Color.AMARILLO}Opción: {Color.RESET}")
            if opcion != "1":
                self.log_warning("Registro cancelado")
                return False
        
        # ========== GUARDAR EN JSON ==========
        try:
            # Verificar que la cédula no esté duplicada
            if self._cedula_existe(cedula):
                self.log_error("Ya existe un empleado con esta cédula")
                return False
            
            # Crear objeto Empleado (sin ID aún)
            empleado = Empleado(None, cedula, nombre, sueldo)
            empleado.validate()  # Ejecuta todas las validaciones del modelo
            
            # Generar ID automático y asignar
            empleado.id = self.db.generate_id()
            
            # Agregar a la lista y guardar en archivo JSON
            self.empleados.append(empleado.to_dict())
            self.db.save(self.empleados)
            
            self.log_success(f"Empleado creado con ID: {empleado.id}")
            return True
            
        except ValueError as e:
            self.log_error(str(e))
            return False
    
    # ==================== READ ====================
    
    def read(self) -> list:
        """
        Lista todos los empleados en formato tabla.
        
        ¿CÓMO SE VE LA TABLA?
        ================================================================================
        ID     CÉDULA      NOMBRE                     SUELDO     VALOR HORA
        ================================================================================
        1      0944206267   MARCOS                     $799.00    $3.33
        2      0912345678   ANA PEREZ                  $1200.00   $5.00
        ================================================================================
        
        RETORNA: Lista de objetos Empleado (para usar en otras funciones)
        """
        if not self.empleados:
            print(f"\n{Color.AMARILLO}⚠️ No hay empleados registrados{Color.RESET}")
            return []
        
        # Encabezado de la tabla
        print(f"\n{Color.CYAN}{'='*80}{Color.RESET}")
        print(f"{Color.VERDE}{'LISTA DE EMPLEADOS':^80}{Color.RESET}")
        print(f"{Color.CYAN}{'='*80}{Color.RESET}")
        print(f"{Color.AZUL}ID     CÉDULA      NOMBRE                     SUELDO     VALOR HORA{Color.RESET}")
        print(f"{Color.CYAN}{'-'*80}{Color.RESET}")
        
        empleados_obj = []
        for emp_data in self.empleados:
            empleado = Empleado.from_dict(emp_data)
            empleados_obj.append(empleado)
            # Formato: {id:<6} alinea a la izquierda con 6 espacios
            # {sueldo:>8,.2f} alinea a la derecha, 8 espacios, con comas
            print(f"{empleado.id:<6} {empleado.cedula:<11} {empleado.nombre[:25]:<25} ${empleado.sueldo:>8,.2f}   ${empleado.valor_hora:>8,.2f}")
        
        print(f"{Color.CYAN}{'='*80}{Color.RESET}")
        return empleados_obj
    
    # ==================== UPDATE ====================
    
    def update(self, id_empleado=None) -> bool:
        """
        Actualiza los datos de un empleado existente.
        
        ¿CÓMO FUNCIONA?
        1. Muestra la lista de empleados
        2. Pide el ID del empleado a actualizar
        3. Muestra los datos actuales
        4. Pide nuevos valores (Enter para mantener)
        5. Valida los nuevos datos
        6. Guarda los cambios
        
        EJEMPLO DE CONVERSACIÓN:
            ID a actualizar: 1
            Nombre actual: MARCOS
            Nuevo nombre (Enter para mantener): MARCOS ANTONIO
            Sueldo actual: $799.00
            Nuevo sueldo (Enter para mantener): 850
            ✅ Empleado actualizado
        """
        if id_empleado is None:
            self.read()  # Mostrar lista primero
            try:
                id_empleado = int(input(f"\n{Color.AZUL}ID a actualizar: {Color.RESET}"))
            except ValueError:
                self.log_error("ID inválido")
                return False
        
        # Buscar el empleado por su ID
        for i, emp_data in enumerate(self.empleados):
            if emp_data["id"] == id_empleado:
                empleado = Empleado.from_dict(emp_data)
                
                print(f"\n{Color.CYAN}Actualizando:{Color.RESET}")
                print(f"  Nombre: {empleado.nombre}")
                nuevo_nombre = input(f"  {Color.AZUL}Nuevo nombre (Enter para mantener): {Color.RESET}").strip()
                
                print(f"  Sueldo: ${empleado.sueldo:.2f}")
                nuevo_sueldo = input(f"  {Color.AZUL}Nuevo sueldo (Enter para mantener): {Color.RESET}").strip()
                
                # ========== VALIDAR NUEVO NOMBRE ==========
                if nuevo_nombre:
                    if not re.match(r'^[a-zA-ZáéíóúñÑüÜ\s]+$', nuevo_nombre):
                        self.log_error("Nombre solo letras")
                        return False
                    empleado.nombre = nuevo_nombre
                
                # ========== VALIDAR NUEVO SUELDO ==========
                if nuevo_sueldo:
                    try:
                        nuevo_sueldo_val = float(nuevo_sueldo)
                        if nuevo_sueldo_val < 460 or nuevo_sueldo_val > 10000:
                            self.log_error("Sueldo fuera de rango (460-10000)")
                            return False
                        empleado.sueldo = nuevo_sueldo_val
                    except ValueError:
                        self.log_error("Sueldo inválido")
                        return False
                
                # Guardar cambios
                try:
                    empleado.validate()
                    self.empleados[i] = empleado.to_dict()
                    self.db.save(self.empleados)
                    self.log_success("Empleado actualizado")
                    return True
                except ValueError as e:
                    self.log_error(str(e))
                    return False
        
        self.log_error("Empleado no encontrado")
        return False
    
    # ==================== DELETE ====================
    
    def delete(self, id_empleado=None) -> bool:
        """
        Elimina un empleado.
        
        REGLA DE NEGOCIO:
        Un empleado NO puede eliminarse si tiene PERMISOS asociados.
        Esto evita perder referencias en la base de datos.
        
        ¿CÓMO FUNCIONA?
        1. Muestra la lista de empleados
        2. Pide el ID del empleado a eliminar
        3. Verifica si tiene permisos asociados
        4. Si NO tiene permisos, elimina
        5. Si tiene permisos, muestra error y no elimina
        """
        if id_empleado is None:
            self.read()
            try:
                id_empleado = int(input(f"\n{Color.AZUL}ID a eliminar: {Color.RESET}"))
            except ValueError:
                self.log_error("ID inválido")
                return False
        
        # ========== VERIFICAR SI TIENE PERMISOS ASOCIADOS ==========
        # Importar aquí para evitar import circular
        from controllers.permiso_controller import PermisoController
        permiso_ctrl = PermisoController()
        permisos = permiso_ctrl.get_permisos_por_empleado(id_empleado)
        
        if permisos:
            self.log_error(f"No se puede eliminar: El empleado tiene {len(permisos)} permiso(s) registrado(s)")
            return False
        
        # Buscar y eliminar
        for i, emp_data in enumerate(self.empleados):
            if emp_data["id"] == id_empleado:
                empleado = Empleado.from_dict(emp_data)
                self.empleados.pop(i)  # Eliminar de la lista
                self.db.save(self.empleados)  # Guardar cambios
                self.log_success(f"Empleado '{empleado.nombre}' eliminado")
                return True
        
        self.log_error("Empleado no encontrado")
        return False
    
    # ==================== MÉTODOS DE BÚSQUEDA ====================
    
    def find_by_id(self, id_empleado):
        """
        Busca un empleado por su ID.
        
        EJEMPLO:
            empleado = emp_ctrl.find_by_id(1)
            if empleado:
                print(empleado.nombre)  # MARCOS
        
        RETORNA: Objeto Empleado o None si no existe
        """
        for emp_data in self.empleados:
            if emp_data["id"] == id_empleado:
                return Empleado.from_dict(emp_data)
        return None
    
    def find_by_cedula(self, cedula):
        """
        Busca un empleado por su cédula.
        
        Útil para verificar si ya existe una cédula.
        """
        for emp_data in self.empleados:
            if emp_data["cedula"] == cedula:
                return Empleado.from_dict(emp_data)
        return None
    
    def _cedula_existe(self, cedula):
        """
        MÉTODO PRIVADO (empieza con _)
        Verifica si ya existe un empleado con esa cédula.
        
        EJEMPLO:
            if self._cedula_existe("0944206267"):
                print("Ya existe")
        """
        return any(emp.get("cedula") == cedula for emp in self.empleados)