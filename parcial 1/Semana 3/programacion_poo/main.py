# ==========================================================
# Programa principal
# Sistema de gestión de mascotas usando POO
# Autor: Joel Alexander Zavala Pachay
# ==========================================================

# Se importa la clase Mascota desde el archivo mascota.py
from mascota import Mascota

# Creación de objetos (instancias) de la clase Mascota
mascota1 = Mascota("Firulais", "Perro", "15/03/2022")
mascota2 = Mascota("Michi", "Gato", "08/11/2023")

# Ejecución de los métodos de cada objeto
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
