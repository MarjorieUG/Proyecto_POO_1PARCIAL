# Integrantes del Grupo #7:
# Almeida Quiñonez Justin Josue
# Lopez Lavid Angie Nicole
# Riveiro Romero Jamilet Estefania
# Rodriguez Párraga Marjorie Katherine

from datetime import date, time

from servicio_facial import ServicioFacial
from servicio_corporal import ServicioCorporal
from servicio_capilar import ServicioCapilar
from cliente import Cliente
from cita import Cita


def main():

    print("CENTRO DE ESTÉTICA Y SPA")

    # Crear los servicios
    servicio_facial = ServicioFacial(
        "Limpieza facial profunda", 60, 25.00, "Todo tipo de piel"
    )

    servicio_corporal = ServicioCorporal(
        "Masaje relajante", 50, 35.00, "Espalda y cuello"
    )

    servicio_capilar = ServicioCapilar(
        "Hidratación capilar", 45, 30.00, "Cabello seco"
    )

    # Aplicar polimorfismo
    servicios = [
        servicio_facial,
        servicio_corporal,
        servicio_capilar
    ]

    print("SERVICIOS DISPONIBLES")

    for servicio in servicios:
        print()
        print(servicio.mostrar_detalles())

    # Crear un cliente
    cliente = Cliente(
        "0951234567",
        "María López",
        "0991234567"
    )

    print("CLIENTE REGISTRADO")
    print(cliente.mostrar_datos())

    # Crear varias citas para el mismo cliente
    cita1 = Cita(
        cliente,
        servicio_facial,
        date(2026, 11, 28),
        time(10, 0)
    )

    cita2 = Cita(
        cliente,
        servicio_corporal,
        date(2026, 11, 29),
        time(11, 30)
    )

    cita3 = Cita(
        cliente,
        servicio_capilar,
        date(2026, 11, 30),
        time(14, 0)
    )

    citas = [cita1, cita2, cita3]

    print("CITAS REGISTRADAS")

    for cita in citas:
        print()
        print(cita.mostrar_cita())


if __name__ == "__main__":
    main()
