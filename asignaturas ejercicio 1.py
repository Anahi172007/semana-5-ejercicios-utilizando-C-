# Clase Curso
class Curso:
    def __init__(self):
        self.asignaturas = []

    def agregar_asignatura(self, asignatura):
        self.asignaturas.append(asignatura)

    def mostrar_asignaturas(self):
        print("Asignaturas del curso:")
        for asignatura in self.asignaturas:
            print("- " + asignatura)


# Programa principal
curso = Curso()

curso.agregar_asignatura("Matemáticas")
curso.agregar_asignatura("Física")
curso.agregar_asignatura("Química")
curso.agregar_asignatura("Historia")
curso.agregar_asignatura("Lengua")

curso.mostrar_asignaturas()

