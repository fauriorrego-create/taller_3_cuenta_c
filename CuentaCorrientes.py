import random

class CuentaCorriente:
    def __init__(self, titular: str, SaldoDisponible: float):
        self.titular = titular
        self.NumeroDeCuenta = abs(random.randint(0, 10**9))
        self.SaldoDisponible = SaldoDisponible

    # Metodo para depositar dinero en la cuenta
    def set_Ingreso(self, ingreso: float):
        try:
            # Validación de tipo
            if not isinstance(ingreso, (int, float)):
                raise TypeError("El ingreso debe ser un número.")

            # Validación de valor
            elif ingreso <= 1000:
                raise ValueError("El monto debe superar los 1000.")

            # Si todo está bien, se suma al saldo
            self.SaldoDisponible += ingreso

        except (TypeError, ValueError) as e:
            print(f"Error: {e}")
        else:
            print(f" Ingreso realizado con éxito. Nuevo saldo: {self.SaldoDisponible}")

    # Metodo para retirar dinero de la cuenta
    def set_retiro(self, retiro: float):
        if retiro > self.SaldoDisponible:
            print("Fondos insuficientes para realizar el retiro")
        else:
            self.SaldoDisponible -= retiro

    # Metodo consultar saldo
    def get_saldo(self) -> str:
        return f"El saldo disponible es: {self.SaldoDisponible}"

    @staticmethod
    def transferencia(titular1, titular2, cantidad: float):
        try:
            if not isinstance(cantidad, (int, float)):
                raise TypeError("La cantidad debe ser un número.")
            if cantidad <= 1000:
                raise ValueError("La cantidad debe ser mayor a 1000.")
            if cantidad > titular1.SaldoDisponible:
                raise ValueError("Fondos insuficientes para realizar la transferencia.")
        except (TypeError, ValueError) as e:
            print(f"Error: {e}")
        else:
            titular1.SaldoDisponible -= cantidad
            titular2.SaldoDisponible += cantidad

    def get_datos_cuenta(self) -> str:
        return f"Titular: {self.titular}\n Numero de Cuenta: {self.NumeroDeCuenta}\n Saldo Disponible: {self.SaldoDisponible}"
