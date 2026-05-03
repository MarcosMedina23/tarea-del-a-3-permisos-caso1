# ============================================
# PROMPT UTILIZADO:
# "Necesito una interfaz abstracta para operaciones CRUD (Create, Read,
#  Update, Delete) que obligue a todas las clases que la hereden a 
#  implementar estos métodos. Usa typing para type hints."
# ============================================

# IA utilizada: ChatGPT (OpenAI) - Modelo GPT-4

# core/interfaces.py
# PROPOSITO: Definir el CONTRATO que TODOS los controladores deben cumplir
#            Esto garantiza que todos tengan los mismos métodos CRUD

from abc import ABC, abstractmethod  # ABC = Clase Base Abstracta
from typing import List, Optional, Any  # Type hints para tipos de datos

class CrudInterface(ABC):
    """
    Interfaz abstracta para operaciones CRUD.
    
    TODA clase que maneje registros (empleados, permisos, etc.) debe
    implementar estos métodos. Python obligará a implementarlos.
    
    Ejemplo de uso:
        class MiController(CrudInterface):
            def create(self, ...): pass
            def read(self): pass
            ...
    """
    
    @abstractmethod
    def create(self, *args, **kwargs) -> bool:
        """
        Crea un nuevo registro.
        Retorna True si se creó exitosamente, False si hubo error.
        
        *args y **kwargs permiten recibir cualquier número de parámetros
        """
        pass
    
    @abstractmethod
    def read(self) -> List[Any]:
        """
        Lista todos los registros.
        Retorna una lista de objetos (cada objeto es un registro).
        Si no hay registros, retorna lista vacía [].
        """
        pass
    
    @abstractmethod
    def update(self, id_registro, *args, **kwargs) -> bool:
        """
        Actualiza un registro existente.
        id_registro: ID del registro a actualizar
        Retorna True si se actualizó correctamente
        """
        pass
    
    @abstractmethod
    def delete(self, id_registro) -> bool:
        """
        Elimina un registro.
        id_registro: ID del registro a eliminar
        Retorna True si se eliminó correctamente
        """
        pass
    
    @abstractmethod
    def find_by_id(self, id_registro) -> Optional[Any]:
        """
        Busca un registro por su ID.
        Retorna el objeto si existe, o None si no se encuentra.
        Optional[Any] significa: puede ser un objeto o None
        """
        pass