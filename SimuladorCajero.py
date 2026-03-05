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
        monto_a_retirar=float(input("Ingrese monto a retirar: $"))
        while  (monto_a_retirar>0):
            if monto_a_retirar>saldo:
                print("Fondos insuficientes")
            elif (monto_a_retirar>0 and monto_a_retirar<=saldo):
                print(f"Su saldo actual es : ${saldo-monto_a_retirar:,.2f}")
            break
        else:
            print("Error: digita un valor correcto")
    i+=1