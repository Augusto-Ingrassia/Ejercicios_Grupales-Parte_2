# Escribe un programa que pida al usuario una lista de números y encuentre el mayor y el menor de ellos.

numeros = list(map(int, input("Ingresa números separados por espacio: ").split()))

mayor = max(numeros)
menor = min(numeros)

print("Lista ingresada:", numeros)
print("Número mayor:", mayor)
print("Número menor:", menor)