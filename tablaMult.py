num = int(input("Ingrese un numero:\n"));

cont = 1;

print(f"""
                            Tabla de multiplicar del {num}\n""");

while cont <= 10:

    print(f"""              {num} x {cont} = {num*cont}""");
    cont += 1;