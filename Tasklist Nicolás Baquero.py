tareas = []

def mostrar_menu():
    '''Mostrar el menú principal'''
    print("\n--- MENÚ DE TAREAS ---")
    print("1. Añadir tarea")
    print("2. Ver tareas")
    print("3. Marcar tarea como hecha")
    print("4. Eliminar tarea")
    print("5. Salir")

def añadir_tarea():
    '''Añadir una nueva tarea a la lista'''
    tarea = input("Ingrese la tarea que desea añadir: ")
    tareas.append({"tarea": tarea, "hecha": False})
    print("Tarea añadida con éxito.") 

def ver_tareas():
    '''Mostrar todas las tareas con su estado'''
    if not tareas:
        print("No hay tareas registradas.")
    else:
        print("\n--- LISTA DE TAREAS ---")
        for i, tarea in enumerate(tareas, start=1):
            estado = "Hecha" if tarea["hecha"] else "Pendiente"
            print(f"{i}. {tarea['tarea']} - {estado}")

def marcar_tarea_hecha():
    '''Marcar una tarea como hecha'''
    ver_tareas()
    if tareas:
        try:
            num = int(input("Ingresa el número de la tarea a marcar como hecha: "))
            if 1 <= num <= len(tareas):
                tareas[num - 1]["hecha"] = True
                print("Tarea marcada como hecha.")
            else:
                print("Número inválido.")
        except ValueError:
            print("Debes ingresar un número válido.")

def eliminar_tarea():
    '''Eliminar una tarea de la lista'''
    ver_tareas()
    if tareas:
        try:
            num = int(input("Ingresa el número de la tarea a eliminar: "))
            if 1 <= num <= len(tareas):
                eliminada = tareas.pop(num - 1)
                print(f"Tarea '{eliminada['tarea']}' eliminada.")
            else:
                print("Número inválido.")
        except ValueError:
            print("Debes ingresar un número válido.")

while True:
    mostrar_menu()
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        añadir_tarea()
    elif opcion == "2":
        ver_tareas()
    elif opcion == "3":
        marcar_tarea_hecha()
    elif opcion == "4":
        eliminar_tarea()
    elif opcion == "5":
        print("Cerrando el programa")
        break
    else:
        print("Opción no válida. Intenta nuevamente.")
