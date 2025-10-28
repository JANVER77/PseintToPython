dia = int(input(F"""Ingrese dia de la semana
            1. Domingo
            2. Lunes
            3. Martes
            4. Miercoles
            5. Jueves
            6. Viernes
            7. Sabado \n"""));

if dia == 1:
    print("Es domingo");
elif dia == 2:
    print("Es lunes");
elif dia == 3:
    print("Es martes");
elif dia == 4:
    print("Es miercoles");
elif dia == 5:
    print("Es jueves");
elif dia == 6:
    print("Es viernes");
elif dia == 7:
    print("Es sabado")
else:
    print("Dato no valido");