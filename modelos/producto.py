"""
Archivo: modelos/producto.py
Responsabilidad: representar un producto del restaurante (plato o bebida).
"""


class Producto:
    """Representa un plato, bebida o producto que vende el restaurante."""

    def __init__(self, codigo, nombre, categoria, precio):
        # Atributos del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria      # Ej.: "Plato fuerte", "Bebida", "Postre"
        self.precio = precio            # Precio en dólares
        self.disponible = True          # Todo producto nuevo inicia disponible

    def marcar_agotado(self):
        """Cambia el estado del producto a no disponible."""
        self.disponible = False

    def __str__(self):
        """Representa el producto como texto para mostrarlo en consola."""
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre:<45} {self.categoria:<13} ${self.precio:>7.2f}  ({estado})"
