from estructuras.nodo_arbol import NodoArbol


class ArbolBST:

    def __init__(self):
        self.raiz = None

    def insertar(self, estacion):
        self.raiz = self._insertar(self.raiz, estacion)

    def _insertar(self, nodo, estacion):

        if nodo is None:
            return NodoArbol(estacion)

        if estacion.codigo < nodo.estacion.codigo:
            nodo.izquierda = self._insertar(nodo.izquierda, estacion)
        else:
            nodo.derecha = self._insertar(nodo.derecha, estacion)

        return nodo

    def buscar(self, codigo):
        return self._buscar(self.raiz, codigo)

    def _buscar(self, nodo, codigo):

        if nodo is None:
            return None

        if nodo.estacion.codigo == codigo:
            return nodo.estacion

        if codigo < nodo.estacion.codigo:
            return self._buscar(nodo.izquierda, codigo)

        return self._buscar(nodo.derecha, codigo)

    def inorden(self):
        self._inorden(self.raiz)

    def _inorden(self, nodo):

        if nodo:
            self._inorden(nodo.izquierda)
            print(nodo.estacion.codigo, nodo.estacion.nombre)
            self._inorden(nodo.derecha)
