# ==========================================================
# Programación Tradicional
# Sistema básico de gestión de mascotas
# Autor: Joel Alexander Zavala Pachay
# ----------------------------------------------------------
# En este programa NO se usan clases ni objetos.
# La información se guarda en variables y se procesa
# mediante funciones independientes.
# ==========================================================

# Se usa datetime solo para validar el formato de la fecha
from datetime import datetime


def solicitar_fecha_nacimiento():
    """Pide la fecha de nacimiento por teclado y valida el formato dd/mm/aaaa."""
    while True:
        fecha_nacimiento = input("Ingrese la fecha de nacimiento (dd/mm/aaaa): ")
        try:
            datetime.strptime(fecha_nacimiento, "%d/%m/%Y")
            return fecha_nacimiento
        except ValueError:
            print("Fecha no válida. Use el formato dd/mm/aaaa, por ejemplo 15/03/2022.")


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    print("===== REGISTRO DE MASCOTA =====")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    fecha_nacimiento = solicitar_fecha_nacimiento()

    # Se retornan los datos como variables separadas
    return nombre, especie, fecha_nacimiento


def mostrar_mascota(nombre, especie, fecha_nacimiento):
    """Muestra de forma organizada la información de la mascota."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre              : {nombre}")
    print(f"Especie             : {especie}")
    print(f"Fecha de nacimiento : {fecha_nacimiento}")


# ==========================================================
# Programa principal
# ==========================================================

# 1. Registrar la mascota (los datos se guardan en variables)
nombre, especie, fecha_nacimiento = registrar_mascota()

# 2. Mostrar la información registrada
mostrar_mascota(nombre, especie, fecha_nacimiento)
