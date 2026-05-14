# ==============================================================================
#GENERACIÓN DE TABLAS USANDO CICLO FOR
# ==============================================================================
print("--- GENERACIÓN CON CICLO FOR ---")
limite_tablas = int(input("Ingrese hasta qué tabla desea generar: "))
limite_multiplicacion = int(input("Ingrese hasta qué número desea multiplicar: "))

for tabla_begin in range(1, limite_tablas + 1):
    print("\n--------------------------------------")
    print(f"Tabla del #{tabla_begin}")
    print("--------------------------------------")

    for multiplicacion in range(1, limite_multiplicacion + 1):
        resultado = tabla_begin * multiplicacion
        print(f"{tabla_begin} * {multiplicacion} = {resultado}")

print("\nTablas generadas correctamente con FOR...\n")

# ==============================================================================
#GENERACIÓN DE TABLAS USANDO CICLO WHILE
# ==============================================================================
print("--- GENERACIÓN CON CICLO WHILE ---")
limite_tablas = int(input("Ingrese hasta qué tabla desea generar: "))
limite_multiplicacion = int(input("Ingrese hasta qué número desea multiplicar: "))

tabla = 1
while tabla <= limite_tablas:
    print("\n--------------------------------------")
    print(f"Tabla del #{tabla}")
    print("--------------------------------------")

    multiplicacion = 1
    while multiplicacion <= limite_multiplicacion:
        resultado = tabla * multiplicacion
        print(f"{tabla} * {multiplicacion} = {resultado}")
        multiplicacion += 1  # Incremento interno

    tabla += 1  # Incremento externo

print("\nTablas generadas correctamente con WHILE...\n")

# ==============================================================================
#GENERACIÓN DE TABLAS USANDO CICLO DO-WHILE (SIMULADO)
# ==============================================================================
print("--- GENERACIÓN CON CICLO DO-WHILE ---")
limite_tablas = int(input("Ingrese hasta qué tabla desea generar: "))
limite_multiplicacion = int(input("Ingrese hasta qué número desea multiplicar: "))

tabla = 1
while True:  # Estructura "Hacer" (Ejecuta al menos una vez)
    print("\n--------------------------------------")
    print(f"Tabla del #{tabla}")
    print("--------------------------------------")

    multiplicacion = 1
    while True:
        resultado = tabla * multiplicacion
        print(f"{tabla} * {multiplicacion} = {resultado}")

        multiplicacion += 1
        # Condición de salida del ciclo interno (Equivalente al While del Do-While)
        if multiplicacion > limite_multiplicacion:
            break

    tabla += 1
    # Condición de salida del ciclo externo
    if tabla > limite_tablas:
        break

print("\nTablas generadas correctamente con DO-WHILE...\n")

