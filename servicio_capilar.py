# Integrantes del Grupo #7:
# Almeida Quiñonez Justin Josue
# Lopez Lavid Angie Nicole
# Riveiro Romero Jamilet Estefania
# Rodriguez Párraga Marjorie Katherine

from servicio import Servicio

class ServicioCapilar(Servicio):

    def __init__(self, nombre, duracion, precio, tipo_cabello):
        super().__init__(nombre, duracion, precio)
        self.__tipo_cabello = tipo_cabello

    @property
    def tipo_cabello(self):
        return self.__tipo_cabello

    @tipo_cabello.setter
    def tipo_cabello(self, valor):
        self.__tipo_cabello = valor

    def mostrar_detalles(self):
        return (
            "--- SERVICIO CAPILAR ---\n"
            f"{super().mostrar_detalles()}\n"
            f"Tipo de cabello: {self.tipo_cabello}"
        )
