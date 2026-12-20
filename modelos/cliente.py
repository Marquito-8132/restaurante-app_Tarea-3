"""
Archivo: modelos/cliente.py
Responsabilidad: representar a un cliente del restaurante.
"""


class Cliente:
    """Representa a una persona que realiza pedidos en el restaurante."""

    def __init__(self, documento, nombre, telefono):
        # Atributos del cliente
        self.documento = documento
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []   # Lista de productos que el cliente ha pedido

    def agregar_a_pedido(self, producto):
        """Agrega un producto al pedido del cliente."""
        self.pedidos.append(producto)

    def calcular_total(self):
        """Suma el precio de todos los productos pedidos por el cliente."""
        return sum(producto.precio for producto in self.pedidos)

    def __str__(self):
        """Representa al cliente como texto para mostrarlo en consola."""
        return f"{self.nombre} (Doc. {self.documento}) - Tel. {self.telefono}"
