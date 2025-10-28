num = int(input("ingrese un numero:\n"));
cont = 1;
fact = 1 ;
while cont <= num:
    fact *= cont;
    cont += 1;

print("factorial de ", num, "es: ", fact);