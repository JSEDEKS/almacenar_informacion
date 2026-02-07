# Programa 2: Procesar matriz con manejo de excepciones

while True:
    try:
        filas = int(input("Ingrese el número de filas: "))
        columnas = int(input("Ingrese el número de columnas: "))
        if filas <= 0 or columnas <= 0:
            print("Error: las dimensiones deben ser mayores que cero.")
        else:
            break
    except ValueError:
        print("Error: debe ingresar números enteros válidos.")

matriz = []

print("\nIngrese los valores de la matriz:")

for i in range(filas):
    fila = []
    for j in range(columnas):
        while True:
            try:
                valor = int(input(f"Valor [{i}][{j}]: "))
                fila.append(valor)
                break
            except ValueError:
                print("Error: debe ingresar un número entero.")
    matriz.append(fila)

# Mostrar matriz
print("\nMatriz ingresada:")
for fila in matriz:
    for valor in fila:
        print(f"{valor}\t", end="")
    print()

# Inicializar mayor y menor
mayor = matriz[0][0]
menor = matriz[0][0]
pos_mayor = (0, 0)
pos_menor = (0, 0)

# Recorrer matriz
for i in range(filas):
    for j in range(columnas):
        if matriz[i][j] > mayor:
            mayor = matriz[i][j]
            pos_mayor = (i, j)
        if matriz[i][j] < menor:
            menor = matriz[i][j]
            pos_menor = (i, j)

# Resultados
print("\nResultados:")
print(f"Valor mayor: {mayor} en la posición fila {pos_mayor[0]}, columna {pos_mayor[1]}")
print(f"Valor menor: {menor} en la posición fila {pos_menor[0]}, columna {pos_menor[1]}")
