"""
Semana 2 - Programación Orientada a Objetos
Tema: Clase y objeto
Estudiante: Joel Zavala

Una clase es una plantilla que define los atributos (datos) y los
métodos (acciones) de algo del mundo real. Un objeto es una instancia
de esa clase: un caso concreto con sus propios valores.

En este programa la clase CuentaBancaria representa una cuenta de banco,
y cuenta1 y cuenta2 son dos objetos creados a partir de ella.
"""


class CuentaBancaria:
    """Representa una cuenta bancaria sencilla."""

    def __init__(self, titular, numero_cuenta, tipo, saldo):
        # Atributos: los datos que tiene cada cuenta
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.tipo = tipo
        self.saldo = saldo

    # Métodos: las acciones que puede realizar cada cuenta
    def mostrar_informacion(self):
        """Muestra los datos de la cuenta."""
        print(f"Titular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Tipo: {self.tipo}")
        print(f"Saldo: ${self.saldo:.2f}")
        print("-" * 35)

    def depositar(self, monto):
        """Suma dinero al saldo si el monto es válido."""
        if monto > 0:
            self.saldo += monto
            print(f"{self.titular} depositó ${monto:.2f}")
        else:
            print("El monto a depositar debe ser mayor que cero.")

    def retirar(self, monto):
        """Resta dinero del saldo si hay fondos suficientes."""
        if monto <= 0:
            print("El monto a retirar debe ser mayor que cero.")
        elif monto > self.saldo:
            print(f"{self.titular} no tiene saldo suficiente para retirar ${monto:.2f}")
        else:
            self.saldo -= monto
            print(f"{self.titular} retiró ${monto:.2f}")


# Creación de dos objetos diferentes a partir de la misma clase
cuenta1 = CuentaBancaria("Ana Torres", "1001", "Ahorros", 500)
cuenta2 = CuentaBancaria("Luis Mora", "1002", "Corriente", 150)

print("=== DATOS INICIALES ===")
cuenta1.mostrar_informacion()
cuenta2.mostrar_informacion()

print("\n=== MOVIMIENTOS ===")
cuenta1.depositar(200)
cuenta1.retirar(50)
cuenta2.depositar(100)
cuenta2.retirar(400)  # Supera el saldo disponible, por lo que se rechaza

print("\n=== DATOS FINALES ===")
cuenta1.mostrar_informacion()
cuenta2.mostrar_informacion()
