from typing import List, Optional, Set, Tuple
from modelos.producto import Producto
from modelos.usuario import Usuario

class Restaurante:
    def __init__(self) -> None:
        # 1. ESTRUCTURA LISTA (list): Almacenamiento dinámico de objetos
        self._productos: List[Producto] = []
        self._usuarios: List[Usuario] = []
        
        # 2. ESTRUCTURA TUPLA (tuple): Información estable e inmutable del sistema (ej. Políticas/Información Institucional)
        self.INFORMACION_SISTEMA: Tuple[str, str, str] = (
            "Restaurante UEA",
            "v1.0.0",
            "Políticas: Precios incluyen IVA. Todos los usuarios deben estar identificados."
        )

    # --- Métodos para la gestión de Productos (LISTA) ---

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto_por_codigo(producto.codigo) is not None:
            return False  # Evita duplicados
        self._productos.append(producto)
        return True

    def buscar_producto_por_codigo(self, codigo: str) -> Optional[Producto]:
        for prod in self._productos:
            if prod.codigo == codigo:
                return prod
        return None

    def actualizar_producto(self, codigo: str, nuevo_nombre: str, nueva_categoria: str, nuevo_precio: float) -> bool:
        producto = self.buscar_producto_por_codigo(codigo)
        if producto is not None:
            producto.nombre = nuevo_nombre
            producto.categoria = nueva_categoria
            producto.precio = nuevo_precio
            return True
        return False

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto_por_codigo(codigo)
        if producto is not None:
            self._productos.remove(producto)
            return True
        return False

    def obtener_productos(self) -> List[Producto]:
        return self._productos.copy()

    # --- Métodos para la gestión de Usuarios (LISTA) ---

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario_por_id(usuario.identificacion) is not None:
            return False  # Evita duplicados
        self._usuarios.append(usuario)
        return True

    def buscar_usuario_por_id(self, identificacion: str) -> Optional[Usuario]:
        for usr in self._usuarios:
            if usr.identificacion == identificacion:
                return usr
        return None

    def obtener_usuarios(self) -> List[Usuario]:
        return self._usuarios.copy()

    # --- 3. ESTRUCTURA CONJUNTO (set): Categorías únicas sin duplicados ---

    def obtener_categorias_unicas(self) -> Set[str]:
        # Se construye un 'set' que extrae automáticamente las categorías sin repetir
        categorias_unicas: Set[str] = {prod.categoria for prod in self._productos}
        return categorias_unicas

    # --- Método para obtener la TUPLA de información estable ---

    def obtener_informacion_sistema(self) -> Tuple[str, str, str]:
        return self.INFORMACION_SISTEMA