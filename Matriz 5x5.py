matriz = []

print("Ingrese los 25 números separados por espacio:")
# Lectura de 25 números de una sola vez
valores = list(map(int, input().split()))

# Asignación a la matriz de 5x5
for i in range(5):
    fila = valores[i * 5 : (i + 1) * 5]
    matriz.append(fila)

print("\nMatriz ingresada:")
for fila in matriz:
    for valor in fila:
        print(valor, end="\t")
    print()