class Bus:

    def __init__(self, placa, capacidad, ruta):

        self.placa = placa
        self.capacidad = capacidad
        self.ruta = ruta

        self.estacion_actual = ruta.cabeza

    def avanzar(self):

        if self.estacion_actual and self.estacion_actual.siguiente:

            self.estacion_actual = self.estacion_actual.siguiente

            print(
                f"Bus {self.placa} avanzó a "
                f"{self.estacion_actual.dato}"
            )

        else:
            print("El bus llegó al final de la ruta")