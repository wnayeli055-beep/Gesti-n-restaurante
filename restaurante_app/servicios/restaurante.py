# Clase que administra los productos y clientes del restaurante
class Restaurante:

    # Constructor de la clase
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Método para registrar productos
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Método para registrar clientes
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Método para mostrar los productos registrados
    def mostrar_productos(self):
        print("\n--- PRODUCTOS DEL RESTAURANTE ---")
        for producto in self.productos:
            print(producto)

    # Método para mostrar los clientes registrados
    def mostrar_clientes(self):
        print("\n--- CLIENTES DEL RESTAURANTE ---")
        for cliente in self.clientes:
            print(cliente)
            