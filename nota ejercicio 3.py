# Clase Curso
class Curso:
    def __init__(self):
        self.asignaturas = []
        self.notas = []

    def agregar_asignatura(self, asignatura):
        self.asignaturas.append(asignatura)

    def pedir_notas(self):
        for asignatura in self.asignaturas:
            nota = float(input(f"Ingrese la nota de {asignatura}: "))
            self.notas.append(nota)

    def mostrar_resultados(self):
        for i in range(len(self.asignaturas)):
            print(f"En {self.asignaturas[i]} has sacado {self.notas[i]}")


# Programa principal
curso = Curso()

# Agregar asignaturas
curso.agregar_asignatura("Matemáticas")
curso.agregar_asignatura("Física")
curso.agregar_asignatura("Química")
curso.agregar_asignatura("Historia")
curso.agregar_asignatura("Lengua")

# Pedir notas al usuario
curso.pedir_notas()

# Mostrar resultados
curso.mostrar_resultados()
