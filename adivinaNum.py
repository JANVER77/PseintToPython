numSecr = 5;

salir = False;

while not salir:
    numUser = int(input("ingrese un numero: \n"));
    if numUser == numSecr:
        print("Has acertado");
        salir = True;

    elif numUser > numSecr:
        print("El numero es menor");

    elif numUser < numSecr:
        print("El numero es mayor");

    else:
        print("Dato no valido");