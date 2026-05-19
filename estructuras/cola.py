class NodoCola:

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class Cola:

    def __init__(self):
        self.frente = None
        self.final = None

    def encolar(self, dato):

        nuevo = NodoCola(dato)

        if self.final is None:
            self.frente = nuevo
            self.final = nuevo
            return

        self.final.siguiente = nuevo
        self.final = nuevo

    def desencolar(self):

        if self.frente is None:
            print("Cola vacía")
            return None

        dato = self.frente.dato
        self.frente = self.frente.siguiente

        if self.frente is None:
            self.final = None

        return dato
