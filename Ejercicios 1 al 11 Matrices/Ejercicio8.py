#Crea un programa que genere una matriz identidad de tamaño n. Una matriz identidad
#es una matriz cuadrada donde los elementos de la diagonal principal son 1 y el resto
#son 0.
import numpy as np
def tamanoMatriz():
    while True:
        try:
            tam = int(input())
            if tam > 0:
                return tam
            else:
                print("No puede ingresar valores nulos o negativos")
        except ValueError:
            print("Error, no ingreso un numero")

def crearMatriz(tam):
    matriz = np.identity(tam, dtype=int)
    print(f"Asi quedaria la matriz identidad de tamaño {tam} \n {matriz}")

print("Ingrese el tamaño de la matriz")
tamano = tamanoMatriz()
crearMatriz(tamano)