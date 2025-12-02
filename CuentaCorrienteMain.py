from CuentaCorrientes import CuentaCorriente


def main():
    cuenta1 = CuentaCorriente("Luis Zapata", 2000)
    cuenta2 = CuentaCorriente("Adrian Berrio", 2500)

    CuentaCorriente.transferencia(cuenta1, cuenta2, 15000)

    print(cuenta1.get_datos_cuenta())
    print(cuenta2.get_datos_cuenta())

    cuenta1.set_Ingreso(150)
    cuenta1.set_Ingreso(-200)  
    cuenta1.set_Ingreso("cien")  
    print(cuenta1.get_saldo())


if __name__ == "__main__":
    main()
