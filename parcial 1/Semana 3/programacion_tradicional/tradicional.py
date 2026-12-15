# ==========================================================
# Programación Tradicional
# Sistema básico de gestión de mascotas
# Autor: Joel Zavala
# ----------------------------------------------------------
# En este programa NO se usan clases ni objetos.
# La información se guarda en variables y se procesa
# mediante funciones independientes.
# ==========================================================


def solicitar_edad():
    """Pide la edad por teclado y valida que sea un número entero positivo."""
    while True:
        edad = input("Ingrese la edad de la mascota (en años): ")
        if edad.isdigit():
            return int(edad)
        print("Edad no válida. Ingrese un número entero positivo.")


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    print("===== REGISTRO DE MASCOTA =====")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = solicitar_edad()

    # Se retornan los datos como variables separadas
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la información de la mascota."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} año(s)")


# ==========================================================
# Programa principal
# ==========================================================

# 1. Registrar la mascota (los datos se guardan en variables)
nombre, especie, edad = registrar_mascota()

# 2. Mostrar la información registrada
mostrar_mascota(nombre, especie, edad)
