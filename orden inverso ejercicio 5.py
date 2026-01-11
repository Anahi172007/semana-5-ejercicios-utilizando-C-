# Clase Numeros
class Numeros:
    def __init__(self):
        self.lista = []

    def generar_numeros(self):
        for i in range(1, 11):
            self.lista.append(i)

    def mostrar_inverso(self):
        inverso = self.lista[::-1]
        print(", ".join(map(str, inverso)))


# Programa principal
numeros = Numeros()
numeros.generar_numeros()
numeros.mostrar_inverso()
