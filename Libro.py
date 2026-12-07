class Libro:
    """Representa un libro de una biblioteca con sus datos y control de préstamo."""

    def __init__(self, titulo, autor, numero_paginas, disponible=True):
        # Atributos descriptivos (4 en total, cumple el mínimo de 3)
        self.titulo = titulo
        self.autor = autor
        self.numero_paginas = numero_paginas
        self.disponible = disponible

    def mostrar_detalles(self):
        """Muestra la información del libro y su disponibilidad actual."""
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título: {self.titulo} | Autor: {self.autor} | Páginas: {self.numero_paginas} | Estado: {estado}")

    def prestar_libro(self):
        """Marca el libro como prestado si está disponible."""
        if self.disponible:
            self.disponible = False
            print(f"Se realizó el préstamo de '{self.titulo}'.")
        else:
            print(f"No se puede prestar '{self.titulo}' porque ya está prestado.")

    def devolver_libro(self):
        """Devuelve el libro y lo deja disponible nuevamente."""
        if not self.disponible:
            self.disponible = True
            print(f"Se devolvió '{self.titulo}' y ya está disponible.")
        else:
            print(f"'{self.titulo}' ya figuraba como disponible.")


def main():
    # Creación de dos objetos diferentes a partir de la clase Libro
    libro_uno = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro_dos = Libro("El principito", "Antoine de Saint-Exupéry", 96)

    print("=== Estado inicial de los libros ===")
    libro_uno.mostrar_detalles()
    libro_dos.mostrar_detalles()

    print("\n=== Pruebas de préstamo y devolución ===")
    libro_uno.prestar_libro()
    libro_uno.prestar_libro()  # Verificación cuando ya no está disponible
    libro_dos.prestar_libro()
    libro_uno.devolver_libro()

    print("\n=== Estado final de los libros ===")
    libro_uno.mostrar_detalles()
    libro_dos.mostrar_detalles()


if __name__ == "__main__":
    main()