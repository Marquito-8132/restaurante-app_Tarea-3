# Sistema básico de gestión de restaurante (POO en Python)

**Estudiante:** Marco Vinicio Ambo Estrada

## Descripción

Sistema básico que representa un restaurante ecuatoriano, **Sabor Bodoques** (Riobamba), aplicando Programación Orientada a Objetos. El proyecto está organizado en módulos para separar responsabilidades: los **modelos** representan los datos del sistema y el **servicio** administra las operaciones principales.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

## Clases implementadas

| Clase | Archivo | Atributos | Métodos |
| --- | --- | --- | --- |
| `Producto` | `modelos/producto.py` | `codigo`, `nombre`, `categoria`, `precio`, `disponible` | `marcar_agotado()`, `__str__()` |
| `Cliente` | `modelos/cliente.py` | `documento`, `nombre`, `telefono`, `pedidos` | `agregar_a_pedido()`, `calcular_total()`, `__str__()` |
| `Restaurante` | `servicios/restaurante.py` | `nombre`, `direccion`, `productos`, `clientes` | `agregar_producto()`, `agregar_cliente()`, `buscar_producto()`, `tomar_pedido()`, `mostrar_productos()`, `mostrar_clientes()`, `__str__()` |

## Responsabilidad de cada archivo

- **`modelos/producto.py`:** representa un plato, bebida o postre con su precio en dólares y su disponibilidad.
- **`modelos/cliente.py`:** representa a un cliente y guarda los productos de su pedido.
- **`servicios/restaurante.py`:** gestiona la carta y los clientes, toma pedidos verificando que el producto exista y esté disponible, y muestra la información.
- **`main.py`:** punto de arranque. Crea el restaurante, 6 productos y 3 clientes, los registra, toma pedidos y muestra la carta y la cuenta de cada cliente.

## Importaciones entre módulos

`main.py` importa las clases desde sus carpetas:

```python
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante
```

Los archivos `__init__.py` indican que `modelos` y `servicios` son paquetes de Python.

## Reflexión: importancia de modularizar y separar responsabilidades

Al desarrollar este sistema comprendí que dividir un programa en módulos facilita mucho su comprensión. En lugar de tener todo el código en un solo archivo, cada clase está en su propio lugar y cumple una función clara: `Producto` y `Cliente` solo representan datos, mientras que `Restaurante` se encarga de gestionarlos. Así, si necesito cambiar la forma en que se muestra un producto, sé exactamente qué archivo modificar sin afectar el resto del sistema.

Separar responsabilidades también hace que el código sea más fácil de mantener y reutilizar. Por ejemplo, la clase `Cliente` podría usarse en otro proyecto, como un sistema de reservas, sin cambios. Además, si el restaurante creciera y necesitara nuevas funciones, como facturación o inventario, bastaría con agregar nuevos módulos en lugar de reescribir lo que ya funciona.

Considero que modularizar es una práctica fundamental en el desarrollo de software profesional, porque permite trabajar en equipo, encontrar errores con mayor rapidez y construir sistemas que puedan crecer de forma ordenada.

## Cómo ejecutarlo

Requiere Python 3. Desde la carpeta `restaurante_app`:

```
python main.py
```
