# Pedimos al usuario una lista de números
numeros = list(map(int, input("Ingresa números separados por espacio: ").split()))

# Calculamos la suma usando la función sum()
suma_total = sum(numeros)

print("La suma de todos los elementos es:", suma_total)
