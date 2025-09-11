# Escribe un programa que permita al usuario ingresar una lista de números y calcule el promedio de los elementos.

numeros = list(map(int, input("Ingresa varios numeros para hacer una lista: ").split()))

promedio = sum(numeros) / len(numeros)

print("Promedio de la lista: ", promedio)