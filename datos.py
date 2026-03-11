# datos.py — Módulo de datos de usuarios del servicio

import random


def generar_consumos():
    """Genera una lista de 30 consumos aleatorios en KWH (entre 50.0 y 500.0)."""
    consumos = []
    for _ in range(30):
        valor = random.uniform(50.0, 500.0)
        # Redondear a 2 decimales sin usar round()
        valor = int(valor * 100) / 100
        consumos.append(valor)
    return consumos


def inicializar_usuarios():
    """Crea y retorna una lista de 10 usuarios del servicio con datos ficticios."""
    usuarios_servicio = [
        {
            "id": 1,
            "nombre": "Carlos Pérez",
            "documento": "1001234567",
            "estrato": 3,
            "consumoEnergetico": generar_consumos(),
            "estado": "ACTIVO"
        },
        {
            "id": 2,
            "nombre": "María García",
            "documento": "1009876543",
            "estrato": 4,
            "consumoEnergetico": generar_consumos(),
            "estado": "ACTIVO"
        },
        {
            "id": 3,
            "nombre": "Andrés López",
            "documento": "1005551234",
            "estrato": 2,
            "consumoEnergetico": generar_consumos(),
            "estado": "SUSPENDIDO"
        },
        {
            "id": 4,
            "nombre": "Laura Martínez",
            "documento": "1007778899",
            "estrato": 5,
            "consumoEnergetico": generar_consumos(),
            "estado": "ACTIVO"
        },
        {
            "id": 5,
            "nombre": "Jorge Rodríguez",
            "documento": "1003334455",
            "estrato": 1,
            "consumoEnergetico": generar_consumos(),
            "estado": "ACTIVO"
        },
        {
            "id": 6,
            "nombre": "Sofía Hernández",
            "documento": "1006667788",
            "estrato": 6,
            "consumoEnergetico": generar_consumos(),
            "estado": "SUSPENDIDO"
        },
        {
            "id": 7,
            "nombre": "Diego Ramírez",
            "documento": "1002223344",
            "estrato": 3,
            "consumoEnergetico": generar_consumos(),
            "estado": "ACTIVO"
        },
        {
            "id": 8,
            "nombre": "Valentina Torres",
            "documento": "1008889900",
            "estrato": 2,
            "consumoEnergetico": generar_consumos(),
            "estado": "ACTIVO"
        },
        {
            "id": 9,
            "nombre": "Felipe Gómez",
            "documento": "1004445566",
            "estrato": 4,
            "consumoEnergetico": generar_consumos(),
            "estado": "SUSPENDIDO"
        },
        {
            "id": 10,
            "nombre": "Camila Díaz",
            "documento": "1001112233",
            "estrato": 1,
            "consumoEnergetico": generar_consumos(),
            "estado": "ACTIVO"
        }
    ]

    return usuarios_servicio
