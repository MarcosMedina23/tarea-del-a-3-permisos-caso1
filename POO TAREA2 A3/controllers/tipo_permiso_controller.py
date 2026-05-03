# ============================================
# PROMPT UTILIZADO:
# "Necesito un controlador para TipoPermiso con:
#  - 10 tipos predefinidos que se cargan automáticamente
#  - create(): mostrar solo los que NO existen para no duplicar
#  - read(): listar todos
#  - delete(): eliminar solo si no hay permisos asociados
#  - Validar que no se creen duplicados"
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# controllers/tipo_permiso_controller.py
# PROPOSITO: Controlador para gestionar tipos de permiso (Vacaciones, Médico, etc.)
#           Los tipos predefinidos se cargan automáticamente al iniciar
# controllers/tipo_permiso_controller.py
from core import CrudInterface, JsonManager, LogMixin, ValidationMixin
from core.colores import Color
from models import TipoPermiso

class TipoPermisoController(CrudInterface, ValidationMixin, LogMixin):
    DATA_FILE = "data/tipos_permisos.json"
    
    TIPOS_PREDEFINIDOS = [
        {"descripcion": "Vacaciones", "remunerado": True},
        {"descripcion": "Permiso médico", "remunerado": True},
        {"descripcion": "Maternidad/Paternidad", "remunerado": True},
        {"descripcion": "Luto", "remunerado": True},
        {"descripcion": "Asunto personal", "remunerado": False},
        {"descripcion": "Llegada tarde", "remunerado": False},
        {"descripcion": "Salida temprana", "remunerado": False},
        {"descripcion": "Estudio", "remunerado": True},
        {"descripcion": "Trámite personal", "remunerado": False},
        {"descripcion": "Emergencia familiar", "remunerado": False},
    ]
    
    def __init__(self):
        self.db = JsonManager(self.DATA_FILE)
        self.tipos = self.db.load()
        if not self.tipos:
            self._cargar_tipos_predefinidos()
    
    def _cargar_tipos_predefinidos(self):
        print(f"\n{Color.CYAN}📋 Cargando tipos de permiso predefinidos...{Color.RESET}")
        for tipo_data in self.TIPOS_PREDEFINIDOS:
            tipo = TipoPermiso(None, tipo_data["descripcion"], tipo_data["remunerado"])
            tipo.id = self.db.generate_id()
            self.tipos.append(tipo.to_dict())
        self.db.save(self.tipos)
        print(f"{Color.VERDE}✅ {len(self.TIPOS_PREDEFINIDOS)} tipos de permiso cargados{Color.RESET}\n")
    
    def create(self, descripcion=None, remunerado=None) -> bool:
        print(f"\n{Color.CYAN}{'='*60}{Color.RESET}")
        print(f"{Color.VERDE}{'   TIPO DE PERMISO   '}{Color.RESET}")
        print(f"{Color.CYAN}{'='*60}{Color.RESET}")
        print(f"{Color.AMARILLO}ID: [GENERADO AUTOMÁTICAMENTE]{Color.RESET}\n")
        
        descripciones_existentes = [t["descripcion"].lower() for t in self.tipos]
        
        tipos_no_existentes = []
        for i, tipo in enumerate(self.TIPOS_PREDEFINIDOS, 1):
            if tipo["descripcion"].lower() not in descripciones_existentes:
                tipos_no_existentes.append({
                    "numero": i,
                    "descripcion": tipo["descripcion"],
                    "remunerado": tipo["remunerado"]
                })
        
        print(f"{Color.VERDE}✨ Tipos de permiso DISPONIBLES PARA CREAR:{Color.RESET}")
        print(f"{Color.CYAN}{'-'*55}{Color.RESET}")
        
        if tipos_no_existentes:
            for t in tipos_no_existentes:
                rem_str = "Sí" if t["remunerado"] else "No"
                print(f"  {Color.VERDE}{t['numero']}.{Color.RESET} {t['descripcion']:<25} - {Color.AMARILLO}Remunerado: {rem_str}{Color.RESET}")
            last_option = len(tipos_no_existentes) + 1
            print(f"  {Color.VERDE}{last_option}.{Color.RESET} {Color.CYAN}Crear tipo personalizado{Color.RESET}")
        else:
            print(f"  {Color.AMARILLO}⚠️ Todos los tipos ya existen{Color.RESET}")
            print(f"  {Color.VERDE}1.{Color.RESET} {Color.CYAN}Crear tipo personalizado{Color.RESET}")
            last_option = 1
        
        print(f"{Color.CYAN}{'-'*55}{Color.RESET}\n")
        
        try:
            if tipos_no_existentes:
                opcion = int(input(f"{Color.AZUL}Seleccione una opción (1-{last_option}): {Color.RESET}"))
            else:
                opcion = int(input(f"{Color.AZUL}Seleccione una opción (1): {Color.RESET}"))
            
            if tipos_no_existentes and 1 <= opcion <= len(tipos_no_existentes):
                seleccionado = tipos_no_existentes[opcion - 1]
                descripcion = seleccionado["descripcion"]
                remunerado = seleccionado["remunerado"]
                print(f"\n{Color.VERDE}✓ Seleccionado: {descripcion}{Color.RESET}")
            elif opcion == last_option:
                print()
                descripcion = input(f"{Color.AZUL}Descripción del nuevo tipo: {Color.RESET}").strip()
                remunerado_input = input(f"{Color.AZUL}¿Remunerado? (S/N): {Color.RESET}").strip().upper()
                remunerado = remunerado_input == 'S'
                if descripcion.lower() in descripciones_existentes:
                    self.log_error(f"Ya existe un tipo con descripción '{descripcion}'")
                    return False
            else:
                self.log_error("Opción inválida")
                return False
        except ValueError:
            self.log_error("Debe ingresar un número válido")
            return False
        
        rem_str = "Sí" if remunerado else "No"
        print(f"\n{Color.CYAN}{'-'*40}{Color.RESET}")
        print(f"{Color.VERDE}Resumen:{Color.RESET}")
        print(f"  Descripción: {descripcion}")
        print(f"  Remunerado: {rem_str}")
        print(f"{Color.CYAN}{'-'*40}{Color.RESET}")
        print(f"{Color.AZUL}¿Desea guardar?{Color.RESET}")
        print(f"  {Color.VERDE}1.{Color.RESET} Sí")
        print(f"  {Color.ROJO}2.{Color.RESET} No")
        if input(f"{Color.AMARILLO}Opción: {Color.RESET}") != "1":
            self.log_warning("Registro cancelado")
            return False
        
        try:
            tipo = TipoPermiso(None, descripcion, remunerado)
            tipo.validate()
            tipo.id = self.db.generate_id()
            self.tipos.append(tipo.to_dict())
            self.db.save(self.tipos)
            self.log_success(f"Tipo creado con ID: {tipo.id}")
            return True
        except ValueError as e:
            self.log_error(str(e))
            return False
    
    def read(self) -> list:
        if not self.tipos:
            print(f"\n{Color.AMARILLO}⚠️ No hay tipos de permiso registrados{Color.RESET}")
            return []
        
        print(f"\n{Color.CYAN}{'='*65}{Color.RESET}")
        print(f"{Color.VERDE}{'   LISTA DE TIPOS DE PERMISO   '}{Color.RESET}")
        print(f"{Color.CYAN}{'='*65}{Color.RESET}")
        print(f"{Color.AZUL}ID     DESCRIPCIÓN                      REMUNERADO{Color.RESET}")
        print(f"{Color.CYAN}{'-'*65}{Color.RESET}")
        
        tipos_obj = []
        for t_data in self.tipos:
            tipo = TipoPermiso.from_dict(t_data)
            tipos_obj.append(tipo)
            rem_str = "✅ Sí" if tipo.remunerado else "❌ No"
            print(f" {Color.CYAN}{tipo.id:<5}{Color.RESET}  {tipo.descripcion[:35]:<35} {rem_str}")
        
        print(f"{Color.CYAN}{'='*65}{Color.RESET}")
        return tipos_obj
    
    # ========== MÉTODO UPDATE AGREGADO ==========
    def update(self, id_tipo=None) -> bool:
        """
        Actualizar un tipo de permiso.
        Como no se permite modificar tipos directamente (solo eliminar y crear nuevo),
        mostramos un mensaje de advertencia.
        
        ¿Por qué no permitimos modificar?
        - Los tipos de permiso tienen una identidad importante
        - Si cambias "Vacaciones" a "Otro", se perdería el historial
        - Mejor práctica: eliminar el viejo y crear uno nuevo
        """
        self.log_warning("Para actualizar un tipo de permiso, elimínelo y cree uno nuevo")
        return False
    
    def delete(self, id_tipo=None) -> bool:
        if id_tipo is None:
            self.read()
            try:
                id_tipo = int(input(f"\n{Color.AZUL}ID del tipo a eliminar: {Color.RESET}"))
            except ValueError:
                self.log_error("ID inválido")
                return False
        
        from controllers.permiso_controller import PermisoController
        perm_ctrl = PermisoController()
        permisos = perm_ctrl.get_permisos_por_tipo(id_tipo)
        
        if permisos:
            self.log_error(f"No se puede eliminar: hay {len(permisos)} permiso(s) asociado(s)")
            return False
        
        for i, t_data in enumerate(self.tipos):
            if t_data["id"] == id_tipo:
                tipo = TipoPermiso.from_dict(t_data)
                self.tipos.pop(i)
                self.db.save(self.tipos)
                self.log_success(f"Tipo '{tipo.descripcion}' eliminado")
                return True
        self.log_error("Tipo no encontrado")
        return False
    
    def find_by_id(self, id_tipo):
        for t_data in self.tipos:
            if t_data["id"] == id_tipo:
                return TipoPermiso.from_dict(t_data)
        return None