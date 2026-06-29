class CuentaBancaria:
    def __init__(self, saldo_inicial=0):
        self.saldo = saldo_inicial

    def consultar_saldo(self):
        return self.saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"Depósito exitoso. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("El monto a depositar debe ser positivo.")

    def retirar(self, monto):
        if monto > 0:
            if self.saldo >= monto:
                self.saldo -= monto
                print(f"Retiro exitoso. Nuevo saldo: ${self.saldo:.2f}")
            else:
                print("Saldo insuficiente para realizar el retiro.")
        else:
            print("El monto a retirar debe ser positivo.")

mi_cuenta = CuentaBancaria()

while True:
    print("\n--- Menú Bancario ---")
    print("1. Consultar Saldo")
    print("2. Depositar")
    print("3. Retirar")
    print("4. Salir")

    opcion = input("Seleccione una opción (1-4): ")

    if opcion == '1':
        print(f"Su saldo actual es: ${mi_cuenta.consultar_saldo():.2f}")
    elif opcion == '2':
        try:
            monto = float(input("Ingrese el monto a depositar: $"))
            mi_cuenta.depositar(monto)
        except ValueError:
            print("Por favor, ingrese un número válido.")
    elif opcion == '3':
        try:
            monto = float(input("Ingrese el monto a retirar: $"))
            mi_cuenta.retirar(monto)
        except ValueError:
            print("Por favor, ingrese un número válido.")
    elif opcion == '4':
        print("Gracias por usar nuestro servicio. ¡Hasta pronto!")
        break
    else:
        print("Opción no válida. Por favor, intente de nuevo.")

