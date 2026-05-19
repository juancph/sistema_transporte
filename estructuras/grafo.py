class Grafo:

    def __init__(self):

        self.vertices = {}

    def agregar_vertice(self, vertice):

        if vertice in self.vertices:

            print("La estación ya existe")
            return

        self.vertices[vertice] = []

    def agregar_arista(self, origen, destino):

        if origen not in self.vertices:

            print(f"La estación {origen} no existe")
            return

        if destino not in self.vertices:

            print(f"La estación {destino} no existe")
            return

        if destino in self.vertices[origen]:

            print("La conexión ya existe")
            return

        self.vertices[origen].append(destino)
        self.vertices[destino].append(origen)

        print("Conexión creada correctamente")

    def mostrar(self):

        for vertice in self.vertices:

            print(f"{vertice} -> {self.vertices[vertice]}")

    def bfs(self, inicio, destino):

        if inicio not in self.vertices:

            print(f"{inicio} no existe")
            return None

        if destino not in self.vertices:

            print(f"{destino} no existe")
            return None

        visitados = []
        cola = [[inicio]]

        while cola:

            camino = cola.pop(0)

            nodo = camino[-1]

            if nodo == destino:

                return camino

            if nodo not in visitados:

                visitados.append(nodo)

                for vecino in self.vertices[nodo]:

                    nuevo_camino = list(camino)

                    nuevo_camino.append(vecino)

                    cola.append(nuevo_camino)

        return None