from estructuras.lista_doble import ListaDoble
from estructuras.cola import Cola
from estructuras.arbol_bst import ArbolBST
from estructuras.grafo import Grafo
from modelos.estacion import Estacion
from estructuras.pila import Pila
from modelos.bus import Bus


class SistemaTransporte:

    def __init__(self):
        self.ruta = ListaDoble()
        self.cola_pasajeros = Cola()
        self.arbol_estaciones = ArbolBST()
        self.grafo_estaciones = Grafo()
        self.historial = Pila()
        self.buses = []

    def cargar_datos_iniciales(self):

        estaciones = [
            Estacion(50, "Portal Norte"),
            Estacion(20, "Calle 100"),
            Estacion(80, "Calle 72"),
            Estacion(10, "Museo Nacional")
        ]

        for estacion in estaciones:
            self.arbol_estaciones.insertar(estacion)
            self.ruta.agregar(estacion.nombre)
            self.grafo_estaciones.agregar_vertice(estacion.nombre)

        self.grafo_estaciones.agregar_arista("Portal Norte", "Calle 100")
        self.grafo_estaciones.agregar_arista("Calle 100", "Calle 72")
        self.grafo_estaciones.agregar_arista("Calle 72", "Museo Nacional")

    def mostrar_estaciones(self):
        self.arbol_estaciones.inorden()

    def mostrar_conexiones(self):
        self.grafo_estaciones.mostrar()

    def agregar_pasajero(self, nombre):
        self.cola_pasajeros.encolar(nombre)
        print(f"{nombre} agregado a la cola")

    def atender_pasajero(self):
        pasajero = self.cola_pasajeros.desencolar()

        if pasajero:
            print(f"Atendiendo a {pasajero}")

    def mostrar_ruta(self):
        self.ruta.mostrar()

    def buscar_estacion(self, codigo):
        estacion = self.arbol_estaciones.buscar(codigo)

        if estacion:
            print(f"Estación encontrada: {estacion.nombre}")
        else:
            print("No encontrada")


    def agregar_estacion(self, codigo, nombre):

        existente = self.arbol_estaciones.buscar(codigo)

        if existente:

            print("Ya existe una estación con ese código")
            return

        if nombre in self.grafo_estaciones.vertices:

            print("Ya existe una estación con ese nombre")
            return

        estacion = Estacion(codigo, nombre)

        self.arbol_estaciones.insertar(estacion)

        self.grafo_estaciones.agregar_vertice(nombre)

        self.ruta.agregar(nombre)

        self.historial.apilar(
            f"Se agregó estación {nombre}"
        )

        print(f"Estación {nombre} agregada")



    def conectar_estaciones(self, origen, destino):

        self.grafo_estaciones.agregar_arista(
            origen,
            destino
        )

        self.historial.apilar(
            f"Conexión creada entre {origen} y {destino}"
        )

        print("Conexión creada")


    def buscar_ruta(self, origen, destino):

        camino = self.grafo_estaciones.bfs(
            origen,
            destino
        )

        if camino:

            print("\nRuta encontrada:")

            for estacion in camino:

                print(estacion)

        else:

            print("No existe ruta")


    def mostrar_historial(self):

        self.historial.mostrar()



    def crear_bus(self, placa, capacidad):

        for bus in self.buses:

            if bus.placa == placa:

                print("Ya existe un bus con esa placa")
                return

        bus = Bus(
            placa,
            capacidad,
            self.ruta
        )

        self.buses.append(bus)

        self.historial.apilar(
            f"Bus {placa} creado"
        )

        print("Bus creado")


    def mover_buses(self):

        for bus in self.buses:

            bus.avanzar()