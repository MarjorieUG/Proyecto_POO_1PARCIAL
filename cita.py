
# Integrantes del grupo #7:
# Almeida Quiñonez Justin Josue
# Lopez Lavid Angie Nicole
# Riveiro Romero Jamilet Estefania
# Rodriguez Párraga Marjorie Katherine

from datetime import date, time
from cliente import Cliente
from servicio import Servicio

class Cita:

    def __init__(self, cliente, servicio, fecha, hora):
        self.__cliente = cliente
        self.__servicio = servicio
        self.__fecha = fecha
        self.__hora = hora

    @property
    def cliente(self):
        return self.__cliente

    @cliente.setter
    def cliente(self, valor):
        self.__cliente = valor

    @property
    def servicio(self):
        return self.__servicio

    @servicio.setter
    def servicio(self, valor):
        self.__servicio = valor

    @property
    def fecha(self):
        return self.__fecha

    @fecha.setter
    def fecha(self, valor):
        self.__fecha = valor

    @property
    def hora(self):
        return self.__hora

    @hora.setter
    def hora(self, valor):
        self.__hora = valor

    def mostrar_cita(self):
        return (
            "DATOS DE LA CITA\n"
            f"Cliente: {self.cliente.nombre}\n"
            f"Servicio: {self.servicio.nombre}\n"
            f"Duración: {self.servicio.duracion} minutos\n"
            f"Precio: ${self.servicio.precio:.2f}\n"
            f"Fecha: {self.fecha.strftime('%d/%m/%Y')}\n"
            f"Hora: {self.hora.strftime('%H:%M')}\n"
        )
