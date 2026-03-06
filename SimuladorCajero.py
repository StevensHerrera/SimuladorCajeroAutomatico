i=0
saldo=1000
saldo_inicial=(f"${saldo:,.2f}")
while True:
    try:
        num_operaciones= int(input("\nIngrese numero de operaciones: "))
        if num_operaciones<0:
            print("\nIngrese un valor positivo.")
            continue
        break
    except ValueError:
            print("\nIngrese un valor numerico")  
while (i<num_operaciones):
        print("\nMenú:\n")
        print("1. Consultar saldo.")
        print("2. Retiro dinero.")
        print("3. Despositar dinero.")
        print("4. Salir.")
        operacion=int(input("\nEliga la operacion a realizar: "))
        if operacion==1:
            print (saldo_inicial)
        elif operacion==2:
            while  True:
                monto_a_retirar=float(input("\nIngrese monto a retirar: $"))
                if monto_a_retirar>saldo:
                    print("\nFondos insuficientes")
                elif monto_a_retirar<0:
                    print("\nError: Ingrese un valor correcto")
                elif (monto_a_retirar>0 and monto_a_retirar<=saldo):
                    print(f"\nSu saldo actual es : ${saldo-monto_a_retirar:,.2f}")
                    break
        elif operacion==3:
                while True:
                    monto_a_consignar=float(input("\nIngrese monto a consignar: $"))
                    if monto_a_consignar<0:
                        print("\nError: Ingrese un valor correcto.")
                    elif monto_a_consignar>0:
                        print(f"\nSu saldo actual es: ${saldo+monto_a_consignar:,.2f}")
                        break
        elif operacion==4:
            print("\nHaz salido del menú")
        else:
            print("Opcion invalida.")    
        i+=1
print("\nGracias por usar el cajero automatico\n")