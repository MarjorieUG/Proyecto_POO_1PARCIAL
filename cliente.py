# Integrantes del Grupo #7:
# Almeida Quiñonez Justin Josue
# Lopez Lavid Angie Nicole
# Riveiro Romero Jamilet Estefania
# Rodriguez Párraga Marjorie Katherine

class Cliente:

    def __init__(self, identificacion, nombre, telefono):
        self.__identificacion = identificacion
        self.__nombre = nombre
        self.__telefono = telefono

    @property
    def identificacion(self):
        return self.__identificacion

    @identificacion.setter
    def identificacion(self, valor):
        self.__identificacion = valor

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        self.__telefono = valor

    def mostrar_datos(self):
        return (
            f"Identificación: {self.identificacion}\n"
            f"Nombre: {self.nombre}\n"
            f"Teléfono: {self.telefono}"
        )
