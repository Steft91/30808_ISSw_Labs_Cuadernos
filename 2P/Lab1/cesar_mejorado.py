def cifrado_cesar(texto, desplazamiento):
    resultado = ""

    for caracter in texto:
        if caracter.isalpha():
            base = ord('A') if caracter.isupper() else ord('a')
            nuevo_caracter = chr((ord(caracter) - base + desplazamiento) % 26 + base)
            resultado += nuevo_caracter
        else:
            resultado += caracter

    return resultado


def pedir_desplazamiento():
    while True:
        try:
            desplazamiento = int(input("Ingrese el desplazamiento: "))
            return desplazamiento
        except ValueError:
            print("Error: debe ingresar un número entero.")


def menu():
    while True:
        print("\n===== CÓDIGO CÉSAR =====")
        print("1. Cifrar mensaje")
        print("2. Descifrar mensaje")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mensaje = input("Ingrese el mensaje a cifrar: ")
            desplazamiento = pedir_desplazamiento()
            texto_cifrado = cifrado_cesar(mensaje, desplazamiento)
            print("Texto cifrado:", texto_cifrado)

        elif opcion == "2":
            mensaje = input("Ingrese el mensaje a descifrar: ")
            desplazamiento = pedir_desplazamiento()
            texto_descifrado = cifrado_cesar(mensaje, -desplazamiento)
            print("Texto descifrado:", texto_descifrado)

        elif opcion == "3":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


menu()