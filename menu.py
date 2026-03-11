# menu.py — Módulo del menú principal


def menu_principal(usuarios, ordenar_por_consumo, mostrar_usuarios):
    """Muestra el menú principal en bucle hasta que el usuario elija salir."""
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Ver usuarios ordenados por consumo (menor a mayor)")
        print("2. Salir")
        print("==========================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ordenar_por_consumo(usuarios)
            mostrar_usuarios(usuarios)
        elif opcion == "2":
            print("Hasta luego")
            break
        else:
            print("Opción no válida. Intente de nuevo.")
