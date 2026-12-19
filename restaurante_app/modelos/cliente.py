# Clase que representa a un cliente del restaurante
class Cliente:

    # Constructor de la clase
    def __init__(self, codigo, nombre, numero_mesa):
        self.codigo = codigo
        self.nombre = nombre
        self.numero_mesa = numero_mesa

    # Método para mostrar la información del cliente
    def __str__(self):
        return f"Código: {self.codigo} | Cliente: {self.nombre} | Mesa: {self.numero_mesa}"
    