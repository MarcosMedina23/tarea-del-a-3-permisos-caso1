# ============================================
# PROMPT UTILIZADO:
# "Necesito un menú principal con colores, gotoxy, limpiar_pantalla.
#  Debe tener submenús para: Empleados, Tipos de Permiso, Permisos.
#  Las estadísticas deben usar funciones de orden superior (map, filter, reduce)
#  para mostrar totales, promedios, etc."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# views/menu.py
# PROPOSITO: Interfaz de usuario con menús, colores y posicionamiento de cursor
#           Usa funciones de orden superior para estadísticas

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core import Color, gotoxy, limpiar_pantalla, pausar
from controllers import EmpleadoController, TipoPermisoController, PermisoController
from functools import reduce  # Para sumar listas

class Menu:
    """Clase principal de menús con interfaz visual mejorada"""
    
    def __init__(self):
        """Inicializa los controladores"""
        self.emp_ctrl = EmpleadoController()
        self.tipo_ctrl = TipoPermisoController()
        self.perm_ctrl = PermisoController()
    
    # ==================== MENÚ PRINCIPAL ====================
    
    def mostrar_menu_principal(self):
        """Dibuja el menú principal con colores y centrado"""
        limpiar_pantalla()
        
        # Título centrado
        titulo = " SISTEMA DE REGISTRO DE PERMISOS DEL PERSONAL "
        ancho = 60
        x_titulo = (ancho - len(titulo)) // 2
        
        gotoxy(x_titulo, 2)
        print(f"{Color.CYAN}{'='*len(titulo)}{Color.RESET}")
        gotoxy(x_titulo, 3)
        print(f"{Color.AZUL}{Color.NEGRITA}{titulo}{Color.RESET}")
        gotoxy(x_titulo, 4)
        print(f"{Color.CYAN}{'='*len(titulo)}{Color.RESET}")
        
        opciones = [
            ("1", "👨‍💼 GESTIÓN DE EMPLEADOS"),
            ("2", "📋 TIPOS DE PERMISO"),
            ("3", "📝 REGISTRO DE PERMISOS"),
            ("4", "📊 ESTADÍSTICAS"),
            ("5", "🔍 CONSULTAR PERMISOS POR EMPLEADO"),
            ("0", "🚪 SALIR")
        ]
        
        y = 7
        for num, texto in opciones:
            gotoxy(5, y)
            print(f"{Color.VERDE}{num}{Color.RESET}. {Color.AMARILLO}{texto}{Color.RESET}")
            y += 2
        
        gotoxy(5, y + 2)
        print(f"{Color.CYAN}{'─'*50}{Color.RESET}")
        
        gotoxy(5, y + 3)
        return input(f"{Color.AZUL}➤ Elija una opción: {Color.RESET}").strip()
    
    # ==================== SUBMENÚ EMPLEADOS ====================
    
    def submenu_empleados(self):
        """Submenú para gestión de empleados"""
        while True:
            limpiar_pantalla()
            
            titulo = " GESTIÓN DE EMPLEADOS "
            x_titulo = 25
            gotoxy(x_titulo, 2)
            print(f"{Color.CYAN}{'='*30}{Color.RESET}")
            gotoxy(x_titulo + 2, 3)
            print(f"{Color.VERDE}{titulo}{Color.RESET}")
            gotoxy(x_titulo, 4)
            print(f"{Color.CYAN}{'='*30}{Color.RESET}")
            
            opciones = [
                ("1", "➕ Crear empleado"),
                ("2", "📋 Listar empleados"),
                ("3", "✏️ Actualizar empleado"),
                ("4", "🗑️ Eliminar empleado"),
                ("0", "🔙 Volver")
            ]
            
            y = 7
            for num, texto in opciones:
                gotoxy(10, y)
                print(f"{Color.AZUL}{num}{Color.RESET}. {texto}")
                y += 1
            
            gotoxy(10, y + 1)
            opcion = input(f"{Color.AMARILLO}Opción: {Color.RESET}").strip()
            
            if opcion == "1":
                limpiar_pantalla()
                self.emp_ctrl.create()
                pausar()
            elif opcion == "2":
                limpiar_pantalla()
                self.emp_ctrl.read()
                pausar()
            elif opcion == "3":
                limpiar_pantalla()
                self.emp_ctrl.update()
                pausar()
            elif opcion == "4":
                limpiar_pantalla()
                self.emp_ctrl.delete()
                pausar()
            elif opcion == "0":
                break
            else:
                gotoxy(10, y + 2)
                print(f"{Color.ROJO}❌ Opción inválida{Color.RESET}")
                pausar()
    
    # ==================== SUBMENÚ TIPOS DE PERMISO ====================
    
    def submenu_tipos(self):
        """Submenú para gestión de tipos de permiso"""
        while True:
            limpiar_pantalla()
            
            titulo = " TIPOS DE PERMISO "
            x_titulo = 25
            gotoxy(x_titulo, 2)
            print(f"{Color.CYAN}{'='*30}{Color.RESET}")
            gotoxy(x_titulo + 2, 3)
            print(f"{Color.VERDE}{titulo}{Color.RESET}")
            gotoxy(x_titulo, 4)
            print(f"{Color.CYAN}{'='*30}{Color.RESET}")
            
            opciones = [
                ("1", "➕ Crear tipo de permiso"),
                ("2", "📋 Listar tipos"),
                ("3", "🗑️ Eliminar tipo"),
                ("0", "🔙 Volver")
            ]
            
            y = 7
            for num, texto in opciones:
                gotoxy(10, y)
                print(f"{Color.AZUL}{num}{Color.RESET}. {texto}")
                y += 1
            
            gotoxy(10, y + 1)
            opcion = input(f"{Color.AMARILLO}Opción: {Color.RESET}").strip()
            
            if opcion == "1":
                limpiar_pantalla()
                self.tipo_ctrl.create()
                pausar()
            elif opcion == "2":
                limpiar_pantalla()
                self.tipo_ctrl.read()
                pausar()
            elif opcion == "3":
                limpiar_pantalla()
                self.tipo_ctrl.delete()
                pausar()
            elif opcion == "0":
                break
            else:
                gotoxy(10, y + 2)
                print(f"{Color.ROJO}❌ Opción inválida{Color.RESET}")
                pausar()
    
    # ==================== SUBMENÚ PERMISOS ====================
    
    def submenu_permisos(self):
        """Submenú para registro de permisos"""
        while True:
            limpiar_pantalla()
            
            titulo = " REGISTRO DE PERMISOS "
            x_titulo = 25
            gotoxy(x_titulo, 2)
            print(f"{Color.CYAN}{'='*30}{Color.RESET}")
            gotoxy(x_titulo + 2, 3)
            print(f"{Color.VERDE}{titulo}{Color.RESET}")
            gotoxy(x_titulo, 4)
            print(f"{Color.CYAN}{'='*30}{Color.RESET}")
            
            opciones = [
                ("1", "📝 Registrar permiso"),
                ("2", "📋 Listar permisos"),
                ("3", "🗑️ Eliminar permiso"),
                ("0", "🔙 Volver")
            ]
            
            y = 7
            for num, texto in opciones:
                gotoxy(10, y)
                print(f"{Color.AZUL}{num}{Color.RESET}. {texto}")
                y += 1
            
            gotoxy(10, y + 1)
            opcion = input(f"{Color.AMARILLO}Opción: {Color.RESET}").strip()
            
            if opcion == "1":
                limpiar_pantalla()
                self.perm_ctrl.create()
                pausar()
            elif opcion == "2":
                limpiar_pantalla()
                self.perm_ctrl.read()
                pausar()
            elif opcion == "3":
                limpiar_pantalla()
                self.perm_ctrl.delete()
                pausar()
            elif opcion == "0":
                break
            else:
                gotoxy(10, y + 2)
                print(f"{Color.ROJO}❌ Opción inválida{Color.RESET}")
                pausar()
    
    # ==================== ESTADÍSTICAS (CON FUNCIONES DE ORDEN SUPERIOR) ====================
    
    def mostrar_estadisticas(self):
        """
        Muestra estadísticas usando funciones de orden superior:
        - map(): transforma listas (extrae sueldos, tiempos)
        - filter(): filtra elementos (permisos remunerados)
        - reduce(): suma totales (nómina total, días totales)
        """
        limpiar_pantalla()
        
        titulo = " ESTADÍSTICAS DE PERMISOS "
        ancho = 60
        x_titulo = (ancho - len(titulo)) // 2
        
        gotoxy(x_titulo, 2)
        print(f"{Color.CYAN}{'='*len(titulo)}{Color.RESET}")
        gotoxy(x_titulo, 3)
        print(f"{Color.MORADO}{Color.NEGRITA}{titulo}{Color.RESET}")
        gotoxy(x_titulo, 4)
        print(f"{Color.CYAN}{'='*len(titulo)}{Color.RESET}")
        
        # ========== ESTADÍSTICAS DE EMPLEADOS ==========
        # Acceder directamente a los datos SIN llamar a read() para no imprimir
        empleados_data = self.emp_ctrl.empleados
        gotoxy(5, 6)
        print(f"{Color.VERDE}📊 EMPLEADOS:{Color.RESET}")
        gotoxy(5, 7)
        print(f"   Total empleados: {len(empleados_data)}")
        
        if empleados_data:
            # 🟢 FUNCIÓN DE ORDEN SUPERIOR: map()
            # Extrae todos los sueldos de la lista de empleados
            # map(lambda e: e["sueldo"], empleados_data) → [799, 1200, 1500, ...]
            sueldos = list(map(lambda e: e["sueldo"], empleados_data))
            
            # 🟢 FUNCIÓN DE ORDEN SUPERIOR: reduce()
            # Suma todos los sueldos para obtener la nómina total
            # reduce(lambda a,b: a+b, sueldos) → 799 + 1200 + 1500 = 3499
            total_sueldos = reduce(lambda a, b: a + b, sueldos, 0)
            promedio_sueldo = total_sueldos / len(empleados_data)
            
            gotoxy(5, 8)
            print(f"   Total nómina: ${total_sueldos:,.2f}")
            gotoxy(5, 9)
            print(f"   Promedio sueldo: ${promedio_sueldo:.2f}")
            gotoxy(5, 10)
            print(f"   Sueldo más alto: ${max(sueldos):,.2f}")
            gotoxy(5, 11)
            print(f"   Sueldo más bajo: ${min(sueldos):,.2f}")
        
        # ========== ESTADÍSTICAS DE TIPOS DE PERMISO ==========
        tipos_data = self.tipo_ctrl.tipos
        gotoxy(5, 13)
        print(f"{Color.VERDE}📋 TIPOS DE PERMISO:{Color.RESET}")
        gotoxy(5, 14)
        print(f"   Total tipos: {len(tipos_data)}")
        
        if tipos_data:
            # 🟢 FUNCIÓN DE ORDEN SUPERIOR: filter()
            # Filtra los tipos que son remunerados (remunerado == True)
            # filter(lambda t: t["remunerado"], tipos_data) → solo los que son True
            remunerados = list(filter(lambda t: t["remunerado"], tipos_data))
            no_remunerados = list(filter(lambda t: not t["remunerado"], tipos_data))
            
            gotoxy(5, 15)
            print(f"   Permisos remunerados: {len(remunerados)}")
            gotoxy(5, 16)
            print(f"   Permisos no remunerados: {len(no_remunerados)}")
        
        # ========== ESTADÍSTICAS DE PERMISOS ==========
        permisos_data = self.perm_ctrl.permisos
        gotoxy(5, 18)
        print(f"{Color.VERDE}📝 PERMISOS:{Color.RESET}")
        gotoxy(5, 19)
        print(f"   Total permisos: {len(permisos_data)}")
        
        if permisos_data:
            # 🟢 FUNCIÓN DE ORDEN SUPERIOR: map()
            # Extrae los tiempos de todos los permisos
            tiempos = list(map(lambda p: p["tiempo"], permisos_data))
            
            # 🟢 FUNCIÓN DE ORDEN SUPERIOR: reduce()
            # Suma todos los tiempos para obtener el total solicitado
            total_tiempo = reduce(lambda a, b: a + b, tiempos, 0)
            gotoxy(5, 20)
            print(f"   Total horas/días solicitados: {total_tiempo}")
            
            # Calcular descuento total
            descuento_total = 0
            for p in permisos_data:
                empleado = self.emp_ctrl.find_by_id(p["id_empleado"])
                tipo = self.tipo_ctrl.find_by_id(p["id_tipo_permiso"])
                if empleado and tipo and not tipo.remunerado:
                    if p["tipo"] == 'D':
                        descuento_total += (empleado.sueldo / 30) * p["tiempo"]
                    else:
                        descuento_total += (empleado.sueldo / 240) * p["tiempo"]
            
            gotoxy(5, 21)
            print(f"   Monto total descontado: ${descuento_total:,.2f}")
        
        gotoxy(5, 23)
        print(f"{Color.CYAN}{'─'*50}{Color.RESET}")
        pausar()
    
    # ==================== CONSULTAR PERMISOS POR EMPLEADO ====================
    
    def consultar_permisos_por_empleado(self):
        """Consulta interactiva de permisos por empleado"""
        limpiar_pantalla()
        
        # Mostrar empleados disponibles
        empleados = self.emp_ctrl.read()  # read() imprime la tabla
        if not empleados:
            gotoxy(10, 7)
            print(f"{Color.AMARILLO}⚠️ No hay empleados registrados{Color.RESET}")
            pausar()
            return
        
        try:
            id_empleado = int(input(f"\n{Color.AMARILLO}ID del empleado: {Color.RESET}"))
        except ValueError:
            print(f"{Color.ROJO}❌ ID inválido{Color.RESET}")
            pausar()
            return
        
        empleado = self.emp_ctrl.find_by_id(id_empleado)
        if not empleado:
            print(f"{Color.ROJO}❌ Empleado no encontrado{Color.RESET}")
            pausar()
            return
        
        permisos = self.perm_ctrl.get_permisos_por_empleado(id_empleado)
        
        limpiar_pantalla()
        gotoxy(5, 2)
        print(f"{Color.CYAN}{'='*70}{Color.RESET}")
        gotoxy(20, 3)
        print(f"{Color.VERDE}PERMISOS DE: {empleado.nombre}{Color.RESET}")
        gotoxy(5, 4)
        print(f"{Color.CYAN}{'='*70}{Color.RESET}")
        
        if not permisos:
            gotoxy(15, 6)
            print(f"{Color.AMARILLO}⚠️ Este empleado no tiene permisos registrados{Color.RESET}")
        else:
            y = 6
            for p in permisos:
                tipo = self.tipo_ctrl.find_by_id(p.id_tipo_permiso)
                desc_tipo = tipo.descripcion if tipo else "?"
                gotoxy(5, y)
                print(f"ID: {p.id} | {desc_tipo} | {p.fecha_desde} a {p.fecha_hasta} | {p.tipo} {p.tiempo}")
                y += 1
        
        pausar()
    
    # ==================== EJECUTOR PRINCIPAL ====================
    
    def ejecutar(self):
        """Bucle principal del programa"""
        while True:
            opcion = self.mostrar_menu_principal()
            
            if opcion == "1":
                self.submenu_empleados()
            elif opcion == "2":
                self.submenu_tipos()
            elif opcion == "3":
                self.submenu_permisos()
            elif opcion == "4":
                self.mostrar_estadisticas()
            elif opcion == "5":
                self.consultar_permisos_por_empleado()
            elif opcion == "0":
                limpiar_pantalla()
                gotoxy(20, 10)
                print(f"{Color.VERDE}👋 ¡Gracias por usar el sistema!{Color.RESET}")
                pausar()
                limpiar_pantalla()
                break
            else:
                gotoxy(15, 20)
                print(f"{Color.ROJO}❌ Opción inválida{Color.RESET}")
                pausar()