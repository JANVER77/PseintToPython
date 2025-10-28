cont = 1;
par = 0;
impar = 0;


while cont <= 5:
    num = int(input(f"Ingrese numero {cont}\n"));
    if num % 2 == 0:
        par += 1;
    elif num % 2 > 0:
        impar += 1;
    else:
        print("Dato invalido");
    cont += 1;

print(f"En los 5 numeros ingresados encontre {par} pares y {impar} impares");