"""
Archivo: servicios/restaurante.py
Responsabilidad: gestionar las operaciones principales del sistema:
registrar productos y clientes, tomar pedidos y mostrar la información.


Nombre: Marco Ambo
"""

# Importaciones desde la carpeta modelos
from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Administra los productos y clientes registrados en el restaurante."""

    def __init__(self, nombre, direccion):
        # Atributos del restaurante
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []   # Lista de objetos Producto
        self.clientes = []    # Lista de objetos Cliente

    def agregar_producto(self, producto: Producto):
        """Registra un producto en la carta del restaurante."""
        self.productos.append(producto)
        print(f"  Producto registrado: {producto.nombre}")

    def agregar_cliente(self, cliente: Cliente):
        """Registra un cliente en el sistema."""
        self.clientes.append(cliente)
        print(f"  Cliente registrado: {cliente.nombre}")

    def buscar_producto(self, codigo):
        """Devuelve el producto con el código indicado, o None si no existe."""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def tomar_pedido(self, cliente: Cliente, codigos):
        """Agrega al pedido del cliente los productos indicados por su código."""
        print(f"\n  Pedido de {cliente.nombre}:")
        for codigo in codigos:
            producto = self.buscar_producto(codigo)
            if producto is None:
                print(f"    - Código {codigo}: no existe en la carta.")
            elif not producto.disponible:
                print(f"    - {producto.nombre}: está agotado.")
            else:
                cliente.agregar_a_pedido(producto)
                print(f"    + {producto.nombre} agregado.")

    def mostrar_productos(self):
        """Muestra la carta completa del restaurante."""
        print(f"\n=== Carta de {self.nombre} ===")
        for producto in self.productos:
            print(f"  {producto}")   # Usa el método __str__ de Producto

    def mostrar_clientes(self):
        """Muestra los clientes registrados y el total de su pedido."""
        print(f"\n=== Clientes de {self.nombre} ===")
        for cliente in self.clientes:
            print(f"  {cliente}")    # Usa el método __str__ de Cliente
            if cliente.pedidos:
                for producto in cliente.pedidos:
                    print(f"      - {producto.nombre:<45} ${producto.precio:>7.2f}")
                print(f"      Total a pagar: ${cliente.calcular_total():.2f}")
            else:
                print("      Sin pedidos.")

    def __str__(self):
        """Representa el restaurante como texto."""
        return (f"Restaurante {self.nombre} - {self.direccion} | "
                f"{len(self.productos)} productos, {len(self.clientes)} clientes")