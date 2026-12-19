# Clase que representa un producto del restaurante
class Producto:
    def __init__(self, codigo, nombre, precio, categoria):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    # Método para mostrar la información del producto
    def __str__(self):
        return f"Código: {self.codigo} | Producto: {self.nombre} | Precio: ${self.precio:.2f} | Categoría: {self.categoria}"