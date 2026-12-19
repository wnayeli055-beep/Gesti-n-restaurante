# Importación de las clases del proyecto
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creación del objeto restaurante
restaurante = Restaurante("Tradición y sabor")

# Creación de objetos de la clase Producto
producto1 = Producto("P001", "Encebollado", 3.75, "Plato principal")
producto2 = Producto("P002", "Tigrillo", 3.00, "Plato principal")
producto3 = Producto("P003", "Avena", 1.00, "Bebida")
producto4 = Producto("P004", "flan de coco", 2.50, "Postre")

# Creación de objetos de la clase Cliente
cliente1 = Cliente("C001", "Alba Paccha", 1)
cliente2 = Cliente("C002", "Paul Robles", 2)
cliente3 = Cliente("C003", "Camila Ruiz", 3)

# Registro de productos en el restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_producto(producto4)

# Registro de clientes en el restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)
restaurante.agregar_cliente(cliente3)

# Presentación de la información en consola
print("========================================")
print("    SISTEMA DE GESTION DE RESTAURANTE")
print("========================================")
print(f"Restaurante: {restaurante.nombre}")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()

print("\n========================================")
print("       FIN DEL PROGRAMA")
print("========================================")
