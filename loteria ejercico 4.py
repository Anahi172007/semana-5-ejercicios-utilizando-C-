# Clase Loteria
class Loteria:
    def __init__(self):
        self.numeros = []

    def pedir_numeros(self):
        print("Ingrese los números ganadores de la lotería:")
        for i in range(6):  # Lotería primitiva: 6 números
            numero = int(input(f"Número {i + 1}: "))
            self.numeros.append(numero)

    def ordenar_numeros(self):
        self.numeros.sort()

    def mostrar_numeros(self):
        print("\nNúmeros ganadores ordenados:")
        for numero in self.numeros:
            print(numero, end=" ")


# Programa principal
loteria = Loteria()

loteria.pedir_numeros()
loteria.ordenar_numeros()
loteria.mostrar_numeros()
