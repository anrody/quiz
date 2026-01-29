def ConsultarSaldo(saldo):
    print(f"\nTu saldo actual es: ${saldo}\n")


def Depositar(saldo):
    try:
        monto = float(input("Ingresa el monto a depositar: $"))
        if monto > 0:
            saldo += monto
            print(f"Depósito exitoso. Nuevo saldo: ${saldo}\n")
        else:
            print("El monto debe ser mayor que cero.\n")
    except ValueError:
        print("Entrada inválida. Debes ingresar un número.\n")
    return saldo


def Retirar(saldo):
    try:
        monto = float(input("Ingresa el monto a retirar: $"))
        if monto <= 0:
            print("El monto debe ser mayor que cero.\n")
        elif monto > saldo:
            print("Fondos insuficientes.\n")
        else:
            saldo -= monto
            print(f"Retiro exitoso. Nuevo saldo: ${saldo}\n")
    except ValueError:
        print("Entrada inválida. Debes ingresar un número.\n")
    return saldo
 

def MostrarMenu():
    print("=== Cajero Automático ===")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("0. Salir")


def main():
    saldo = 1000
    opcion = -1

    while opcion != 0:
        MostrarMenu()
        try:
            opcion = int(input("Selecciona una opción: "))
        except ValueError:
            print("Por favor, ingresa un número válido.\n")
            continue

        if opcion == 1:
            ConsultarSaldo(saldo)
        elif opcion == 2:
            saldo = Depositar(saldo)
        elif opcion == 3:
            saldo = Retirar(saldo)
        elif opcion == 0:
            print("Gracias por usar el cajero automático. ¡Hasta luego!")
        else:
            print("Opción no válida. Intenta nuevamente.\n")
        
        
    
    


 

