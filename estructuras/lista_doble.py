from estructuras.nodo_lista import NodoLista


class ListaDoble:

    def __init__(self):
        self.cabeza = None

    def agregar(self, dato):

        nuevo = NodoLista(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            return

        actual = self.cabeza

        while actual.siguiente:
            actual = actual.siguiente

        actual.siguiente = nuevo
        nuevo.anterior = actual

    def mostrar(self):

        actual = self.cabeza

        while actual:
            print(actual.dato, end=" <-> ")
            actual = actual.siguiente

        print("None")
