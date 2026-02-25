import ui.menu_manager as m
import ui.controller as c
def ejecutar_app():
    option = 0

    while option != 3:
        #imprimir menu
        m.imprimir_menu_principal()
        option = int(input("Seleccione una opción: "))
        #procesar opcion en el controller
        c.procesar_opcion(option)