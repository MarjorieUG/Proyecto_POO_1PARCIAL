# Integrantes del Grupo #7:
# Almeida Quiñonez Justin Josue
# Lopez Lavid Angie Nicole
# Riveiro Romero Jamilet Estefania
# Rodriguez Párraga Marjorie Katherine

from servicio import Servicio

class ServicioCorporal(Servicio):

    def __init__(self, nombre, duracion, precio, zona_cuerpo):
        super().__init__(nombre, duracion, precio)
        self.__zona_cuerpo = zona_cuerpo

    @property
    def zona_cuerpo(self):
        return self.__zona_cuerpo

    @zona_cuerpo.setter
    def zona_cuerpo(self, valor):
        self.__zona_cuerpo = valor

    def mostrar_detalles(self):
        return (
            "--- SERVICIO CORPORAL ---\n"
            f"{super().mostrar_detalles()}\n"
            f"Zona del cuerpo: {self.zona_cuerpo}"
        )
