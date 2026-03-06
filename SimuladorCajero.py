i=0
saldo=1000
saldo_inicial=(f"${saldo:,.2f}")
num_operaciones= int(input("Ingrese numero de operaciones: "))
while (i<num_operaciones):
    print("Menú:")
    print("1. Consultar saldo.")
    print("2. Retiro dinero.")
    print("3. Despositar dinero.")
    operacion=int(input("Eliga la operacion a realizar: "))
    if operacion==1:
        print (saldo_inicial)
    elif operacion==2:
        while  True:
            monto_a_retirar=float(input("Ingrese monto a retirar: $"))
            if monto_a_retirar>saldo:
                print("Fondos insuficientes")
            elif monto_a_retirar<0:
                print("Error: Ingrese un valor correcto")
            elif (monto_a_retirar>0 and monto_a_retirar<=saldo):
                print(f"Su saldo actual es : ${saldo-monto_a_retirar:,.2f}")
                break
    elif operacion==3:
            while True:
                monto_a_consignar=float(input("Ingrese monto a consignar: $"))
                if monto_a_consignar<0:
                    print("Error: Ingrese un valor correcto.")
                elif monto_a_consignar>0:
                    print(f"Su saldo actual es: ${saldo+monto_a_consignar:,.2f}")
                    break
    else:
        print("Opcion invalida.")    
    i+=1
print("Gracias por usar el cajero automatico\n")