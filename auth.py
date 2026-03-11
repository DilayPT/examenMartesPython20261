# auth.py — Módulo de autenticación (registro y login)


def registrar_usuario():
    """Registra un nuevo usuario pidiendo correo y contraseña."""
    correo = input("Ingrese su correo: ")
    password = input("Ingrese su contraseña: ")
    return {"correo": correo, "password": password}


def login(usuario_registrado):
    """
    Autentica al usuario con máximo 3 intentos.
    Recibe un diccionario con claves 'correo' y 'password'.
    Retorna True si el login es exitoso, o finaliza el programa si se agotan los intentos.
    """
    intentos = 3

    while intentos > 0:
        correo = input("Correo: ")
        password = input("Contraseña: ")

        # Verificar credenciales
        if correo == usuario_registrado["correo"] and password == usuario_registrado["password"]:
            print("Login exitoso")
            return True

        # Intento fallido
        intentos -= 1
        if intentos > 0:
            print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
        else:
            print("Cuenta bloqueada temporalmente")
            exit()
