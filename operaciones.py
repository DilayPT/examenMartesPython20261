# operaciones.py — Módulo de operaciones sobre usuarios del servicio


def consumo_total(usuario):
    """Calcula y retorna la suma total del consumo energético de un usuario."""
    total = 0
    for valor in usuario["consumoEnergetico"]:
        total += valor
    return total


def _clave_consumo(usuario):
    """Función auxiliar para usar como key en .sort()."""
    return consumo_total(usuario)


def ordenar_por_consumo(usuarios):
    """Ordena la lista de usuarios de menor a mayor según su consumo total."""
    usuarios.sort(key=_clave_consumo)
    return usuarios


def mostrar_usuarios(usuarios):
    """Imprime en consola la información de cada usuario en formato tabla."""
    print("-" * 70)
    print(f"{'ID':<5}{'Nombre':<22}{'Estrato':<10}{'Consumo KWH':<16}{'Estado'}")
    print("-" * 70)
    for u in usuarios:
        total = consumo_total(u)
        print(f"{u['id']:<5}{u['nombre']:<22}{u['estrato']:<10}{total:<16.2f}{u['estado']}")
    print("-" * 70)
