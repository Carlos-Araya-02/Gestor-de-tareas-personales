# Programa: Gestor de tareas personales
# Descripción: Permite agregar, completar y eliminar tareas.
# Autor: Carlos Araya
# Fecha: Octubre 2025

# Lista para almacenar las tareas
tareas = []

def mostrar_tareas():
    """Muestra todas las tareas con su estado."""
    if not tareas:
        print("\nNo hay tareas registradas.")
    else:
        print("\nLista de tareas:")
        for i, tarea in enumerate(tareas, start=1):
            estado = "Completada" if tarea["completada"] else "Pendiente"
            print(f"{i}. {tarea['descripcion']} - {estado}")

def agregar_tarea():
    """Agrega una nueva tarea."""
    descripcion = input("\nIngresa la descripción de la tarea: ").strip()
    if descripcion:
        tareas.append({"descripcion": descripcion, "completada": False})
        print("Tarea agregada exitosamente.")
    else:
        print("La descripción no puede estar vacía.")

def completar_tarea():
    """Marca una tarea como completada."""
    mostrar_tareas()
    if tareas:
        try:
            num = int(input("\nIngresa el número de la tarea a marcar como completada: "))
            if 1 <= num <= len(tareas):
                tareas[num - 1]["completada"] = True
                print("Tarea marcada como completada.")
            else:
                print("Número de tarea inválido.")
        except ValueError:
            print("Debes ingresar un número válido.")

def eliminar_tarea():
    """Elimina una tarea de la lista."""
    mostrar_tareas()
    if tareas:
        try:
            num = int(input("\nIngresa el número de la tarea a eliminar: "))
            if 1 <= num <= len(tareas):
                eliminada = tareas.pop(num - 1)
                print(f"Tarea '{eliminada['descripcion']}' eliminada correctamente.")
            else:
                print("Número de tarea inválido.")
        except ValueError:
            print("Debes ingresar un número válido.")

def menu():
    """Muestra el menú principal del programa."""
    while True:
        print("\n===== GESTOR DE TAREAS =====")
        print("1. Agregar tarea")
        print("2. Marcar tarea como completada")
        print("3. Eliminar tarea")
        print("4. Mostrar tareas")
        print("5. Salir")
        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            agregar_tarea()
        elif opcion == "2":
            completar_tarea()
        elif opcion == "3":
            eliminar_tarea()
        elif opcion == "4":
            mostrar_tareas()
        elif opcion == "5":
            print("\nGracias por usar el gestor de tareas. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta nuevamente.")

# Ejecutar el programa
menu()
