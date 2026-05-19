from sistema import SistemaTransporte


def leer_entero(mensaje):

    while True:

        try:

            return int(input(mensaje))

        except ValueError:

            print("Debe ingresar un número válido")


def menu():

    sistema = SistemaTransporte()

    sistema.cargar_datos_iniciales()

    while True:

        try:

            print("\n=== SISTEMA DE TRANSPORTE ===")
            print("1. Agregar estación")
            print("2. Conectar estaciones")
            print("3. Buscar ruta")
            print("4. Crear bus")
            print("5. Mover buses")
            print("6. Mostrar historial")
            print("7. Mostrar estaciones")
            print("8. Mostrar conexiones")
            print("9. Agregar pasajero a cola")
            print("10. Atender pasajero")
            print("11. Mostrar ruta")
            print("12. Buscar estación")
            print("13. Salir")

            opcion = input(
                "Seleccione una opción: "
            ).strip()

            if opcion == "1":

                codigo = leer_entero(
                    "Código de estación: "
                )

                nombre = input(
                    "Nombre de estación: "
                ).strip()

                if not nombre:

                    print(
                        "El nombre no puede estar vacío"
                    )

                    continue

                sistema.agregar_estacion(
                    codigo,
                    nombre
                )

            elif opcion == "2":

                origen = input(
                    "Origen: "
                ).strip()

                destino = input(
                    "Destino: "
                ).strip()

                if not origen or not destino:

                    print(
                        "Debe ingresar ambas estaciones"
                    )

                    continue

                sistema.conectar_estaciones(
                    origen,
                    destino
                )

            elif opcion == "3":

                origen = input(
                    "Origen: "
                ).strip()

                destino = input(
                    "Destino: "
                ).strip()

                if not origen or not destino:

                    print(
                        "Debe ingresar ambas estaciones"
                    )

                    continue

                sistema.buscar_ruta(
                    origen,
                    destino
                )

            elif opcion == "4":

                placa = input(
                    "Placa: "
                ).strip()

                if not placa:

                    print(
                        "La placa no puede estar vacía"
                    )

                    continue

                capacidad = leer_entero(
                    "Capacidad: "
                )

                if capacidad <= 0:

                    print(
                        "La capacidad debe ser mayor a 0"
                    )

                    continue

                sistema.crear_bus(
                    placa,
                    capacidad
                )

            elif opcion == "5":

                sistema.mover_buses()

            elif opcion == "6":

                sistema.mostrar_historial()

            elif opcion == "7":

                sistema.mostrar_estaciones()

            elif opcion == "8":

                sistema.mostrar_conexiones()

            elif opcion == "9":

                nombre = input(
                    "Nombre del pasajero: "
                ).strip()

                if not nombre:

                    print(
                        "El nombre no puede estar vacío"
                    )

                    continue

                sistema.agregar_pasajero(
                    nombre
                )

            elif opcion == "10":

                sistema.atender_pasajero()

            elif opcion == "11":

                sistema.mostrar_ruta()

            elif opcion == "12":

                codigo = leer_entero(
                    "Código de estación: "
                )

                sistema.buscar_estacion(
                    codigo
                )

            elif opcion == "13":

                print("Saliendo...")
                break

            else:

                print("Opción inválida")

        except KeyboardInterrupt:

            print(
                "\nNo se puede cerrar el programa así"
            )

        except Exception as e:

            print(
                f"Ocurrió un error inesperado: {e}"
            )


if __name__ == "__main__":

    menu()