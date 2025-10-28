saldo = 1000;
salir = False;
option = 0;

while not salir:
    option = int(input(f"""\nBienvenido al cajero\n
        Que deseas hacer, selecciona una opcion:
        1. Retirar
        2. Depositar
        3. Salir\n"""));
        
    if option == 1:
        retiro = int(input(f"Ingrese cantidad a retirar\n"));
        saldo -= retiro;
        print(f"""\nActualizacion de saldo
                    Saldo anterior:    ${saldo+retiro}.........................
                    Cantidad retirada: ${retiro}..........................
                    Nuevo saldo:       ${saldo}..........................\n""");

    elif option == 2:
        deposito = int(input(f"Ingrese cantidad a depositar\n"));
        saldo += deposito;
        print(f"""\nActualizacion de saldo
                    Saldo anterior:      ${saldo-deposito}.....................
                    Cantidad depositada: ${deposito}....................
                    Nuevo saldo          ${saldo}....................\n""");

    elif option == 3:
        print("\nGracias por usar nuestros servicios, regresa pronto");
        salir = True;


    else:
        print("Opcion no valida, intentalo de nuevo");