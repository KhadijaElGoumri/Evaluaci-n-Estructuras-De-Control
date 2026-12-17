intentos = 0
clave_correcta = "python2026"

while intentos < 3:

    clave = input("Contraseña: ")
    intentos = intentos + 1

    if clave == clave_correcta:
        print("Acceso concedido en", intentos, "intentos")
        break

    else:
        if intentos < 3:
            quedan = 3 - intentos
            print("Contraseña incorrecta. Te quedan", quedan, "intentos.")

        else:
            print("Cuenta bloqueada")