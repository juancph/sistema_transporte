class NodoPila:

    def __init__(self, dato):

        self.dato = dato
        self.siguiente = None


class Pila:

    def __init__(self):

        self.tope = None

    def apilar(self, dato):

        nuevo = NodoPila(dato)

        nuevo.siguiente = self.tope

        self.tope = nuevo

    def desapilar(self):

        if self.tope is None:
            return None

        dato = self.tope.dato

        self.tope = self.tope.siguiente

        return dato

    def mostrar(self):

        actual = self.tope

        while actual:

            print(actual.dato)

            actual = actual.siguiente