# Escribe un programa que permita al usuario ingresar una lista y la invierta.

numeros = list(map(int, input("Ingresa varios numeros para hacer una lista: ").split()))

numeros.reverse()

print("Lista invertida:", numeros)