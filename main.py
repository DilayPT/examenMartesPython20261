# main.py — Punto de entrada del programa

from auth import registrar_usuario, login
from datos import inicializar_usuarios
from operaciones import ordenar_por_consumo, mostrar_usuarios
from menu import menu_principal


def main():
    """Flujo principal: registro → login → menú."""
    print("===== SISTEMA DE GESTIÓN DE SERVICIOS PÚBLICOS =====\n")

    # 1. Registro de usuario
    print("--- Registro de usuario ---")
    usuario = registrar_usuario()

    # 2. Login con 3 intentos
    print("\n--- Iniciar sesión ---")
    login(usuario)

    # 3. Inicializar datos de usuarios del servicio
    usuarios_servicio = inicializar_usuarios()

    # 4. Mostrar menú principal
    menu_principal(usuarios_servicio, ordenar_por_consumo, mostrar_usuarios)


main()
