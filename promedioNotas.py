cont = 1;
notas = 0;
promedio = 0;

while cont <= 3:
    notas += float(input(f"Ingrese nota {cont}\n"));
    promedio = notas//cont;
    if 10 <= promedio < 0:
        print("Dato no valido");
        break;
    cont +=1;
if 10 >= promedio >= 6:
    print("Has aprobado con ", promedio);
else:
    print("Has reprobado con ", promedio);
