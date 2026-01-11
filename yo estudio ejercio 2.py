# Clase Curso
class Curso:
    def __init__(self):
        self.asignaturas = []

    def agregar_asignatura(self, asignatura):
        self.asignaturas.append(asignatura)

    def mostrar_asignaturas(self):
        for asignatura in self.asignaturas:
            print(f"Yo estudio {asignatura}")


# Programa principal
curso = Curso()

# Agregar asignaturas
curso.agregar_asignatura("Matemáticas")
curso.agregar_asignatura("Física")
curso.agregar_asignatura("Química")
curso.agregar_asignatura("Historia")
curso.agregar_asignatura("Lengua")

# Mostrar mensaje por pantalla
curso.mostrar_asignaturas()
