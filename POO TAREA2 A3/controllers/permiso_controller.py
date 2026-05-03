# ============================================
# PROMPT UTILIZADO:
# "Necesito un controlador para Permiso con:
#  - create(): validar empleado, tipo, fechas, tipo D/H, tiempo
#  - Calcular descuento automáticamente
#  - Manejar entradas vacías con while True
#  - read(): listar permisos con nombres de empleado y tipo
#  - delete(): eliminar permiso"
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# controllers/permiso_controller.py
# PROPOSITO: Controlador para gestionar solicitudes de permiso
#           Este es el controlador MÁS IMPORTANTE porque contiene la lógica
#           de cálculo de descuentos y validación de fechas

from core import CrudInterface, JsonManager, LogMixin, ValidationMixin
from core.colores import Color
from models import Permiso

class PermisoController(CrudInterface, ValidationMixin, LogMixin):
    DATA_FILE = "data/permisos.json"
    
    def __init__(self):
        self.db = JsonManager(self.DATA_FILE)
        self.permisos = self.db.load()
    
    def create(self, id_empleado=None, id_tipo_permiso=None,
               fecha_desde=None, fecha_hasta=None, tipo=None, tiempo=None) -> bool:
        """
        Registra un nuevo permiso.
        
        ====================================================
        FLUJO DE REGISTRO DE PERMISO:
        ====================================================
        1. Seleccionar empleado (muestra lista)
        2. Seleccionar tipo de permiso (muestra lista)
        3. Ingresar fecha desde (valida no futura, no vacía)
        4. Ingresar fecha hasta (valida no futura, desde <= hasta)
        5. Ingresar tipo (D/H) (valida que sea D o H)
        6. Ingresar tiempo (valida positivo, no vacío)
        7. Mostrar resumen con descuento calculado
        8. Confirmar guardado
        9. Guardar en JSON
        
        ====================================================
        MANEJO DE ENTRADAS VACÍAS:
        ====================================================
        Cada campo usa un bucle while True que:
        - Si está vacío, muestra error y vuelve a pedir
        - Si es válido, sale del bucle
        - Si hay error de validación, muestra error y vuelve a pedir
        """
        from controllers.empleado_controller import EmpleadoController
        from controllers.tipo_permiso_controller import TipoPermisoController
        
        emp_ctrl = EmpleadoController()
        tipo_ctrl = TipoPermisoController()
        
        # ========== PASO 1: SELECCIONAR EMPLEADO ==========
        if id_empleado is None:
            print(f"\n{Color.CYAN}{'='*50}{Color.RESET}")
            print(f"{Color.VERDE}   REGISTRO DE PERMISO{Color.RESET}")
            print(f"{Color.CYAN}{'='*50}{Color.RESET}")
            print(f"{Color.AMARILLO}ID: [GENERADO AUTOMÁTICAMENTE]{Color.RESET}\n")
            
            # Mostrar lista de empleados
            emp_ctrl.read()
            try:
                id_empleado = int(input(f"\n{Color.AZUL}ID Empleado: {Color.RESET}"))
            except ValueError:
                self.log_error("ID inválido")
                return False
        
        # Verificar que el empleado existe
        empleado = emp_ctrl.find_by_id(id_empleado)
        if not empleado:
            self.log_error("Empleado no encontrado")
            return False
        
        # ========== PASO 2: SELECCIONAR TIPO DE PERMISO ==========
        if id_tipo_permiso is None:
            tipo_ctrl.read()  # Mostrar lista de tipos
            try:
                id_tipo_permiso = int(input(f"{Color.AZUL}ID Tipo Permiso: {Color.RESET}"))
            except ValueError:
                self.log_error("ID inválido")
                return False
        
        # Verificar que el tipo de permiso existe
        tipo_permiso = tipo_ctrl.find_by_id(id_tipo_permiso)
        if not tipo_permiso:
            self.log_error("Tipo de permiso no encontrado")
            return False
        
        # ========== PASO 3: FECHA DESDE (con validación) ==========
        if fecha_desde is None:
            while True:
                fecha_desde = input(f"{Color.AZUL}Fecha desde (YYYY-MM-DD): {Color.RESET}").strip()
                if not fecha_desde:
                    self.log_error("La fecha desde no puede estar vacía")
                    continue
                try:
                    self.validate_not_future_date(fecha_desde)  # No puede ser futura
                    break
                except ValueError as e:
                    self.log_error(str(e))
                    continue
            
            # ========== PASO 4: FECHA HASTA (con validación) ==========
            while True:
                fecha_hasta = input(f"{Color.AZUL}Fecha hasta (YYYY-MM-DD): {Color.RESET}").strip()
                if not fecha_hasta:
                    self.log_error("La fecha hasta no puede estar vacía")
                    continue
                try:
                    self.validate_not_future_date(fecha_hasta)
                    self.validate_fechas(fecha_desde, fecha_hasta)  # desde <= hasta
                    break
                except ValueError as e:
                    self.log_error(str(e))
                    continue
            
            # ========== PASO 5: TIPO (D/H) ==========
            while True:
                tipo_input = input(f"{Color.AZUL}Tipo (D/H): {Color.RESET}").strip().upper()
                if not tipo_input:
                    self.log_error("El tipo no puede estar vacío")
                    continue
                try:
                    self.validate_tipo_permiso(tipo_input)
                    tipo = tipo_input
                    break
                except ValueError as e:
                    self.log_error(str(e))
                    continue
            
            # ========== PASO 6: TIEMPO ==========
            while True:
                tiempo_input = input(f"{Color.AZUL}Tiempo (cantidad): {Color.RESET}").strip()
                if not tiempo_input:
                    self.log_error("El tiempo no puede estar vacío")
                    continue
                try:
                    tiempo_float = float(tiempo_input)
                    self.validate_positive_number(tiempo_float, "Tiempo")
                    tiempo = tiempo_float
                    break
                except ValueError as e:
                    self.log_error(str(e))
                    continue
        
        # ========== PASO 7: CREAR Y VALIDAR EL PERMISO ==========
        try:
            permiso = Permiso(None, id_empleado, id_tipo_permiso, 
                             fecha_desde, fecha_hasta, tipo, tiempo)
            permiso.validate()
        except ValueError as e:
            self.log_error(str(e))
            return False
        
        # ========== PASO 8: CALCULAR DESCUENTO ==========
        descuento = 0
        if not tipo_permiso.remunerado:
            if tipo == 'D':
                # Días: (sueldo / 30) × tiempo
                valor_dia = empleado.sueldo / 30
                descuento = round(valor_dia * tiempo, 2)
            else:
                # Horas: (sueldo / 240) × tiempo
                valor_hora = empleado.sueldo / 240
                descuento = round(valor_hora * tiempo, 2)
        
        # ========== PASO 9: MOSTRAR RESUMEN ==========
        print(f"\n{Color.CYAN}{'-'*50}{Color.RESET}")
        print(f"{Color.VERDE}Resumen del permiso:{Color.RESET}")
        print(f"  Empleado: {empleado.nombre}")
        print(f"  Tipo: {tipo_permiso.descripcion}")
        print(f"  Remunerado: {'Sí' if tipo_permiso.remunerado else 'No'}")
        print(f"  Desde: {fecha_desde}  Hasta: {fecha_hasta}")
        print(f"  Tipo: {'Días' if tipo == 'D' else 'Horas'}")
        print(f"  Cantidad: {tiempo}")
        if not tipo_permiso.remunerado:
            print(f"  {Color.ROJO}Descuento: ${descuento:.2f}{Color.RESET}")
        else:
            print(f"  {Color.VERDE}Descuento: $0.00{Color.RESET}")
        print(f"{Color.CYAN}{'-'*50}{Color.RESET}")
        
        # ========== PASO 10: CONFIRMAR ==========
        print(f"{Color.AZUL}¿Confirmar?{Color.RESET}")
        print(f"  {Color.VERDE}1.{Color.RESET} Sí")
        print(f"  {Color.ROJO}2.{Color.RESET} No")
        if input(f"{Color.AMARILLO}Opción: {Color.RESET}") != "1":
            self.log_warning("Registro cancelado")
            return False
        
        # ========== PASO 11: GUARDAR ==========
        permiso.id = self.db.generate_id()
        self.permisos.append(permiso.to_dict())
        self.db.save(self.permisos)
        self.log_success(f"Permiso registrado con ID: {permiso.id}")
        return True
    
    def read(self) -> list:
        """
        Lista todos los permisos con nombres de empleado y tipo.
        
        ¿CÓMO SE VE LA TABLA?
        ===============================================================================================
        ID  Empleado               Tipo                       Desde      Hasta      Tpo Tiempo
        ===============================================================================================
        1   MARCOS                 Vacaciones                 2026-05-01 2026-05-05 D   5.0
        2   MARCOS                 Llegada tarde              2026-05-03 2026-05-03 H   2.0
        ===============================================================================================
        """
        from controllers.empleado_controller import EmpleadoController
        from controllers.tipo_permiso_controller import TipoPermisoController
        emp_ctrl = EmpleadoController()
        tipo_ctrl = TipoPermisoController()
        
        if not self.permisos:
            print(f"\n{Color.AMARILLO}⚠️ No hay permisos registrados{Color.RESET}")
            return []
        
        print(f"\n{Color.CYAN}{'='*95}{Color.RESET}")
        print(f"{Color.VERDE}{'LISTA DE PERMISOS':^95}{Color.RESET}")
        print(f"{Color.CYAN}{'='*95}{Color.RESET}")
        print(f"{Color.AZUL}ID  Empleado               Tipo                       Desde      Hasta      Tpo Tiempo{Color.RESET}")
        print(f"{Color.CYAN}{'-'*95}{Color.RESET}")
        
        permisos_obj = []
        for p_data in self.permisos:
            permiso = Permiso.from_dict(p_data)
            empleado = emp_ctrl.find_by_id(permiso.id_empleado)
            nombre_emp = empleado.nombre if empleado else "Desconocido"
            tipo = tipo_ctrl.find_by_id(permiso.id_tipo_permiso)
            desc_tipo = tipo.descripcion if tipo else "?"
            print(f"{permiso.id:<3} {nombre_emp[:22]:<22} {desc_tipo[:24]:<24} {permiso.fecha_desde} {permiso.fecha_hasta} {permiso.tipo} {permiso.tiempo}")
            permisos_obj.append(permiso)
        
        print(f"{Color.CYAN}{'='*95}{Color.RESET}")
        return permisos_obj
    
    def delete(self, id_permiso=None) -> bool:
        """Elimina un permiso por su ID"""
        if id_permiso is None:
            self.read()
            try:
                id_permiso = int(input(f"\n{Color.AZUL}ID del permiso a eliminar: {Color.RESET}"))
            except ValueError:
                self.log_error("ID inválido")
                return False
        
        for i, p_data in enumerate(self.permisos):
            if p_data["id"] == id_permiso:
                self.permisos.pop(i)
                self.db.save(self.permisos)
                self.log_success(f"Permiso #{id_permiso} eliminado")
                return True
        self.log_error("Permiso no encontrado")
        return False
    
    def find_by_id(self, id_permiso):
        """Busca un permiso por su ID"""
        for p_data in self.permisos:
            if p_data["id"] == id_permiso:
                return Permiso.from_dict(p_data)
        return None
    
    def get_permisos_por_empleado(self, id_empleado):
        """
        Retorna todos los permisos de un empleado.
        Usa list comprehension (filtrado)
        """
        return [Permiso.from_dict(p) for p in self.permisos if p["id_empleado"] == id_empleado]
    
    def get_permisos_por_tipo(self, id_tipo_permiso):
        """Retorna todos los permisos de un tipo específico"""
        return [Permiso.from_dict(p) for p in self.permisos if p["id_tipo_permiso"] == id_tipo_permiso]
    
    # Nota: update() no se implementa porque los permisos no se modifican
    def update(self, id_permiso=None) -> bool:
        self.log_warning("Los permisos no se modifican. Elimine y cree uno nuevo.")
        return False