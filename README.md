# Sistema de Gestión de Restaurante - Semana 9

**Estudiante:** Jorge Adrián Santamaría Muñoz  
**Asignatura:** Programación Orientada a Objetos 

---

## 1. Descripción del Sistema
El **Sistema de Restaurante** es una aplicación de consola en Python diseñada para representar la administración básica de los productos y usuarios de un establecimiento. La mejora principal de esta semana consiste en evolucionar el manejo de objetos individuales hacia la administración organizada de colecciones de objetos y datos, manteniendo un diseño modular.

---

## 2. Estructura del Proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```
---
## 3. Responsabilidad de sus Componentes

* **`modelos/producto.py`**: Contiene la clase `Producto`. Representa la información propia de cada producto del restaurante, gestionando atributos como código, nombre, categoría y precio.
* **`modelos/usuario.py`**: Contiene la clase `Usuario`. Representa la información general de una persona registrada en el sistema, como su identificación, nombre y correo.
* **`servicios/restaurante.py`**: Contiene la clase `Restaurante`. Es el servicio encargado de administrar las colecciones internas, ejecutar las operaciones de registro, búsqueda, actualización, eliminación y listado, y aplicar las reglas de negocio (como evitar identificaciones duplicadas).
* **`main.py`**: Constituye el punto de arranque del sistema. Muestra el menú interactivo, solicita la información mediante consola, crea los objetos necesarios y utiliza los métodos proporcionados por el servicio sin modificar sus listas de forma directa.
* **`README.md`**: Documenta la estructura, el funcionamiento general y la aplicación técnica de las estructuras de datos dentro del proyecto.

## 4. Uso de Estructuras de Datos 

* **Lista (list)**:
  * **Dónde se utilizó**: En el archivo `servicios/restaurante.py` (variables `self._productos` y `self._usuarios`).
  * **Para qué se utilizó**: Para administrar las colecciones dinámicas de los objetos. Las listas permiten agregar, recorrer, modificar y eliminar elementos (productos y usuarios) de forma constante durante la ejecución del programa.

* **Tupla (tuple)**:
  * **Dónde se utilizó**: En el archivo `main.py` (constante `OPCIONES_MENU`).
  * **Para qué se utilizó**: Para representar y almacenar información que debe mantenerse estable e inmutable durante toda la ejecución, en este caso, las cadenas de texto correspondientes a las opciones disponibles del menú principal.

* **Diccionario (dict)**:
  * **Dónde se utilizó**: En el archivo `main.py` (variable `acciones_menu`).
  * **Para qué se utilizó**: Para crear una relación coherente de clave → valor, asociando el número de opción ingresado por el usuario (clave) con la función específica que debe ejecutarse (valor), eliminando la necesidad de múltiples estructuras `if-elif` anidadas.

* **Conjunto (set)**:
  * **Dónde se utilizó**: En el archivo `servicios/restaurante.py` (método `obtener_categorias_unicas()`).
  * **Para qué se utilizó**: Para recopilar y mostrar las categorías de los productos registrados asegurando que se presenten sin elementos duplicados, ya que los conjuntos por definición solo almacenan valores únicos.

