# Integrantes del Grupo #7:
# Almeida Quiñonez Justin Josue
# Lopez Lavid Angie Nicole
# Riveiro Romero Jamilet Estefania
# Rodriguez Párraga Marjorie Katherine

from servicio import Servicio

class ServicioFacial(Servicio):

    def __init__(self, nombre, duracion, precio, tipo_piel):
        super().__init__(nombre, duracion, precio)
        self.__tipo_piel = tipo_piel

    @property
    def tipo_piel(self):
        return self.__tipo_piel

    @tipo_piel.setter
    def tipo_piel(self, valor):
        self.__tipo_piel = valor

    def mostrar_detalles(self):
        return (
            "--- SERVICIO FACIAL ---\n"
            f"{super().mostrar_detalles()}\n"
            f"Tipo de piel: {self.tipo_piel}"
        )
