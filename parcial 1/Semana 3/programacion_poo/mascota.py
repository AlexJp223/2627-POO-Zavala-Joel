# ==========================================================
# Clase Mascota
# Autor: Joel Alexander Zavala Pachay
# ----------------------------------------------------------
# Abstracción: la clase representa una mascota tomando solo
# los datos necesarios para el sistema (nombre, especie, fecha de nacimiento)
# y los comportamientos que nos interesan.
# ==========================================================


class Mascota:
    """Representa una mascota con sus datos básicos."""

    def __init__(self, nombre, especie, fecha_nacimiento):
        # Atributos del objeto: cada mascota guarda sus propios datos
        self.nombre = nombre
        self.especie = especie
        self.fecha_nacimiento = fecha_nacimiento

    def mostrar_informacion(self):
        """Método que muestra la información de la mascota."""
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre              : {self.nombre}")
        print(f"Especie             : {self.especie}")
        print(f"Fecha de nacimiento : {self.fecha_nacimiento}")

    def hacer_sonido(self):
        """Método que muestra el sonido según la especie de la mascota."""
        sonidos = {
            "perro": "¡Guau guau!",
            "gato": "¡Miau!",
            "pajaro": "¡Pío pío!",
            "pájaro": "¡Pío pío!",
            "vaca": "¡Muuu!",
        }
        # Si la especie no está en el diccionario se muestra un sonido genérico
        sonido = sonidos.get(self.especie.lower(), "hace un sonido")
        print(f"{self.nombre} dice: {sonido}")
