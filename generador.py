import secrets
import string


# Funcion para generar una contraseña segura
def generar_contrasena(longitud, mayusculas, minusculas,
                       numeros, especiales):

    caracteres = ""
    obligatorios = []

    # Seleccionar los tipos de caracteres
    if mayusculas:
        caracteres += string.ascii_uppercase
        obligatorios.append(secrets.choice(string.ascii_uppercase))

    if minusculas:
        caracteres += string.ascii_lowercase
        obligatorios.append(secrets.choice(string.ascii_lowercase))

    if numeros:
        caracteres += string.digits
        obligatorios.append(secrets.choice(string.digits))

    if especiales:
        caracteres += string.punctuation
        obligatorios.append(secrets.choice(string.punctuation))

    # Comprobar que exista al menos un tipo de caracter
    if not caracteres:
        return None

    # Comprobar que la longitud sea suficiente
    if longitud < len(obligatorios):
        return None

    # Completar la contraseña con caracteres aleatorios
    restantes = [
        secrets.choice(caracteres)
        for _ in range(longitud - len(obligatorios))
    ]

    # Mezclar los caracteres para mayor aleatoriedad
    resultado = obligatorios + restantes
    secrets.SystemRandom().shuffle(resultado)

    return "".join(resultado)


# Programa principal
def main():

    print("\n================================")
    print(" GENERADOR DE CONTRASEÑAS SEGURAS")
    print("================================")

    while True:

        # Solicitar la longitud
        try:
            longitud = int(input("\nIngrese la longitud (8 a 64): "))

            if longitud < 8 or longitud > 64:
                print("Error: elija una longitud entre 8 y 64.")
                continue

        except ValueError:
            print("Error: debe ingresar un numero entero.")
            continue

        # Seleccionar los tipos de caracteres
        mayusculas = input("¿Incluir mayusculas? (s/n): ").lower() == "s"
        minusculas = input("¿Incluir minusculas? (s/n): ").lower() == "s"
        numeros = input("¿Incluir numeros? (s/n): ").lower() == "s"
        especiales = input("¿Incluir caracteres especiales? (s/n): ").lower() == "s"

        # Generar la contraseña
        contrasena = generar_contrasena(
            longitud, mayusculas, minusculas,
            numeros, especiales
        )

        if contrasena is None:
            print("\nNo se pudo generar la contraseña.")
            print("Seleccione al menos un tipo de caracter.")
            continue

        print("\nSu contraseña generada es:")
        print(contrasena)

        # Preguntar si desea generar otra contraseña
        repetir = input("\n¿Desea generar otra? (s/n): ").lower()

        if repetir != "s":
            print("\nGracias por utilizar el programa.")
            break


# Ejecutar el programa
if __name__ == "_main_":
    main()