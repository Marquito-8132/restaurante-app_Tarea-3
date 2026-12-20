"""
Archivo: main.py
Punto de arranque del programa: crea los objetos y demuestra el
funcionamiento del sistema de gestión del restaurante.


Nombre: Marco Ambo
"""

# Importación de las clases desde sus módulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# ----- 1. Crear el servicio principal -----
restaurante = Restaurante("Sabor Bodoques", "Calle Estados Unidos y Guatemala-Riobamba")

# ----- 2. Crear productos -----
producto1 = Producto("P01", "Menestra de Lenteja con chuleta a la parrilla", "Plato fuerte", 3.25)
producto2 = Producto("P02", "Seco de Pollo con ensalada y Arroz", "Plato fuerte", 2.50)
producto3 = Producto("B01", "Avena con maracuyá", "Bebida", 1.00)
producto4 = Producto("D01", "Cheese Cake de Maracuyá", "Postre", 3.25)
producto5 = Producto("P03", "Ceviche de pollo con cuero de chancho", "Plato fuerte", 3.50)
producto6 = Producto("B02", "Jugo de naranjilla", "Bebida", 1.00)

# ----- 3. Crear clientes -----
cliente1 = Cliente("1012345678", "Laura Gómez", "0936256487")
cliente2 = Cliente("1098765432", "Andrés Pérez", "0997852364")
cliente3 = Cliente("0912345678", "María Mendoza", "0992796312")

# ----- 4. Agregar los objetos al restaurante -----
print("=== Registro de datos ===")
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_producto(producto4)
restaurante.agregar_producto(producto5)
restaurante.agregar_producto(producto6)
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)
restaurante.agregar_cliente(cliente3)

# ----- 5. Gestionar información -----
producto4.marcar_agotado()   # El postre se agota

restaurante.tomar_pedido(cliente1, ["P01", "B01"])
restaurante.tomar_pedido(cliente2, ["P02", "D01", "B01"])   # D01 está agotado
restaurante.tomar_pedido(cliente3, ["P03", "B02"])

# ----- 6. Mostrar la información de forma organizada -----
print()
print(restaurante)           # Usa el método __str__ de Restaurante
restaurante.mostrar_productos()
restaurante.mostrar_clientes()