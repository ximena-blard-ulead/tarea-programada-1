import logic.generador_modificado as g
import ui.menu_manager as m
import logic.lector_modificado as l

def procesar_opcion(option):
    if option == 1:
        print("Generando archivos...")
        ejecutar_generador()
    elif option == 2:
        print("Buscando registros...")
        ejecutar_lector()
    elif option == 3:
        print("\nMuchas gracias por usar nuestro programa. Nos vemos :)")
    else:
        print("\nOpción inválida. Intente de nuevo.")

def ejecutar_generador():
    cantidad = int(input("\n¿Cuántos registros desea generar? "))
    nombre_archivo = input("Nombre del archivo (.bin): ")

    g.generar_archivo(nombre_archivo, cantidad)

def seleccionar_tipo_busqueda():
    m.imprimir_menu_busqueda()
    return int(input("Seleccione opción: "))

def buscar_por_numero():
    archivo = input("\nNombre del archivo: ")
    numero = int(input("Número de empleado: "))

    resultado = l.buscar_por_numero(archivo, numero)

    if resultado:
        mostrar_registro(resultado)
    else:
        print("No se encontró el registro.")


def buscar_por_posicion():
    archivo = input("\nNombre del archivo: ")
    posicion = int(input("Posición del registro: "))

    resultado = l.read_record_at(archivo, posicion)
    mostrar_registro(resultado)

def ejecutar_lector():
    tipo = seleccionar_tipo_busqueda()

    if tipo == 1:
        buscar_por_numero()

    elif tipo == 2:
        buscar_por_posicion()

    else:
        print("\nOpción inválida.")

def mostrar_registro(reg):
    print("\n--- REGISTRO ---")
    for k, v in reg.items():
        print(f"{k}: {v}")