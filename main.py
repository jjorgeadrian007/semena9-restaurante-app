from typing import Tuple, Dict, Callable
from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante

# ESTRUCTURA TUPLA (tuple): Representa información constante y estable de las opciones del menú
OPCIONES_MENU: Tuple[str, ...] = (
    "1. Registrar producto",
    "2. Buscar producto",
    "3. Actualizar producto",
    "4. Eliminar producto",
    "5. Listar productos",
    "6. Registrar usuario",
    "7. Listar usuarios",
    "8. Mostrar categorías únicas",
    "9. Salir"
)

def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE        ")
    print("========================================")
    for i in range(5):
        print(OPCIONES_MENU[i])
    print("----------------------------------------")
    for i in range(5, 7):
        print(OPCIONES_MENU[i])
    print("----------------------------------------")
    for i in range(7, 9):
        print(OPCIONES_MENU[i])
    print("========================================")

# --- Funciones de Interacción ---

def ejecutar_registrar_producto(servicio: Restaurante) -> None:
    print("\n--- Registrar Producto ---")
    codigo: str = input("Ingrese el código del producto: ").strip()
    if not codigo:
        print("Error: El código no puede estar vacío.")
        return
    nombre: str = input("Ingrese el nombre del producto: ").strip()
    categoria: str = input("Ingrese la categoría: ").strip()
    try:
        precio: float = float(input("Ingrese el precio: "))
        if precio <= 0:
            print("Error: El precio debe ser positivo.")
            return
    except ValueError:
        print("Error: Debe ingresar un valor numérico para el precio.")
        return

    nuevo_prod = Producto(codigo, nombre, categoria, precio)
    if servicio.registrar_producto(nuevo_prod):
        print("✔ Producto registrado correctamente.")
    else:
        print(f"Error: Ya existe un producto con el código '{codigo}'.")

def ejecutar_buscar_producto(servicio: Restaurante) -> None:
    print("\n--- Buscar Producto ---")
    codigo: str = input("Ingrese el código a buscar: ").strip()
    producto = servicio.buscar_producto_por_codigo(codigo)
    if producto:
        print(f"Resultado: {producto}")
    else:
        print("No se encontró ningún producto con ese código.")

def ejecutar_actualizar_producto(servicio: Restaurante) -> None:
    print("\n--- Actualizar Producto ---")
    codigo: str = input("Ingrese el código del producto a actualizar: ").strip()
    if servicio.buscar_producto_por_codigo(codigo) is None:
        print("Error: El producto especificado no existe.")
        return

    nombre: str = input("Ingrese el nuevo nombre: ").strip()
    categoria: str = input("Ingrese la nueva categoría: ").strip()
    try:
        precio: float = float(input("Ingrese el nuevo precio: "))
        if precio <= 0:
            print("Error: El precio debe ser positivo.")
            return
    except ValueError:
        print("Error: Ingrese un precio válido.")
        return

    if servicio.actualizar_producto(codigo, nombre, categoria, precio):
        print("✔ Producto actualizado correctamente.")

def ejecutar_eliminar_producto(servicio: Restaurante) -> None:
    print("\n--- Eliminar Producto ---")
    codigo: str = input("Ingrese el código del producto a eliminar: ").strip()
    if servicio.eliminar_producto(codigo):
        print("✔ Producto eliminado exitosamente.")
    else:
        print("Error: No se encontró un producto con ese código.")

def ejecutar_listar_productos(servicio: Restaurante) -> None:
    print("\n--- Lista de Productos ---")
    productos = servicio.obtener_productos()
    if not productos:
        print("No hay productos registrados.")
    else:
        for prod in productos:
            print(prod)

def ejecutar_registrar_usuario(servicio: Restaurante) -> None:
    print("\n--- Registrar Usuario ---")
    identificacion: str = input("Ingrese la identificación (ID): ").strip()
    if not identificacion:
        print("Error: La identificación no puede estar vacía.")
        return
    nombre: str = input("Ingrese el nombre completo: ").strip()
    correo: str = input("Ingrese el correo electrónico: ").strip()

    nuevo_usr = Usuario(identificacion, nombre, correo)
    if servicio.registrar_usuario(nuevo_usr):
        print("✔ Usuario registrado correctamente.")
    else:
        print(f"Error: Ya existe un usuario con la identificación '{identificacion}'.")

def ejecutar_listar_usuarios(servicio: Restaurante) -> None:
    print("\n--- Lista de Usuarios ---")
    usuarios = servicio.obtener_usuarios()
    if not usuarios:
        print("No hay usuarios registrados.")
    else:
        for usr in usuarios:
            print(usr)

def ejecutar_mostrar_categorias(servicio: Restaurante) -> None:
    print("\n--- Categorías Únicas de Productos ---")
    # Obtiene el CONJUNTO (set) generado en el servicio
    categorias: set = servicio.obtener_categorias_unicas()
    if not categorias:
        print("No hay categorías disponibles (registre productos primero).")
    else:
        for cat in categorias:
            print(f"• {cat}")

def main() -> None:
    servicio_restaurante = Restaurante()

    # Muestra información de la TUPLA al iniciar el programa
    nombre, version, politicas = servicio_restaurante.obtener_informacion_sistema()
    print(f"Iniciando {nombre} ({version})")
    print(f"{politicas}")

    # 4. ESTRUCTURA DICCIONARIO (dict): Relación clave -> valor asociando la opción seleccionada con su función
    acciones_menu: Dict[str, Callable[[Restaurante], None]] = {
        "1": ejecutar_registrar_producto,
        "2": ejecutar_buscar_producto,
        "3": ejecutar_actualizar_producto,
        "4": ejecutar_eliminar_producto,
        "5": ejecutar_listar_productos,
        "6": ejecutar_registrar_usuario,
        "7": ejecutar_listar_usuarios,
        "8": ejecutar_mostrar_categorias
    }

    while True:
        mostrar_menu()
        opcion: str = input("Seleccione una opción (1-9): ").strip()

        if opcion == "9":
            print("\n¡Gracias por utilizar el Sistema de Restaurante!")
            break
        elif opcion in acciones_menu:
            # Llama a la función asignada en el DICCIONARIO
            acciones_menu[opcion](servicio_restaurante)
        else:
            print("Opción no válida. Ingrese un número entre 1 y 9.")

if __name__ == "__main__":
    main()