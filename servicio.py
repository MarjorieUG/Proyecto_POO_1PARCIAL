# Integrantes del Grupo #7:
# Almeida Quiñonez Justin Josue
# Lopez Lavid Angie Nicole
# Riveiro Romero Jamilet Estefania
# Rodriguez Párraga Marjorie Katherine

class Servicio:

    def __init__(self, nombre, duracion, precio):
        self.__nombre = nombre
        self.__duracion = duracion
        self.__precio = precio

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def duracion(self):
        return self.__duracion

    @duracion.setter
    def duracion(self, valor):
        self.__duracion = valor

    @property
    def precio(self):
        return self.__precio

    @precio.setter
    def precio(self, valor):
        self.__precio = valor

    def mostrar_detalles(self):
        return (
            f"Servicio: {self.nombre}\n"
            f"Duración: {self.duracion} minutos\n"
            f"Precio: ${self.precio:.2f}"
        )
