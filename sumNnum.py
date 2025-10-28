num = int(input("Ingrese un numero: \n"));

cont = 1;
sum = 0;

while cont <= num:
    sum += cont;
    cont += 1;

print("la suma de los numeros desde 1 hasta ", num , " es ", sum);