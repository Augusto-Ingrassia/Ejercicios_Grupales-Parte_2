# Escribe un programa que identifique y muestre los elementos que se repiten en una lista.

from collections import Counter

numeros = list(map(int, input("Ingresa números separados por espacio: ").split()))

conteo = Counter(numeros)
duplicados = [n for n, count in conteo.items() if count > 1]

print("Elementos repetidos:", duplicados)