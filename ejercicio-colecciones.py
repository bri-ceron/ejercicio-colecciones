# Programa: Lista de estudiantes

# 1. Crear la colección (lista)
estudiantes = []

while True:
    print("\n--- MENÚ ---")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Eliminar estudiante")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    # 2. Agregar datos
    if opcion == "1":
        nombre = input("Ingrese el nombre del estudiante: ")
        estudiantes.append(nombre)
        print("Estudiante agregado correctamente")

    # 3. Mostrar información
    elif opcion == "2":
        print("\nLista de estudiantes:")
        for e in estudiantes:
            print(e)

    # 4. Buscar estudiante
    elif opcion == "3":
        buscar = input("Ingrese el nombre a buscar: ")
        if buscar in estudiantes:
            print("El estudiante está en la lista")
        else:
            print("Estudiante no encontrado")

    # 5. Eliminar estudiante
    elif opcion == "4":
        eliminar = input("Ingrese el nombre a eliminar: ")
        if eliminar in estudiantes:
            estudiantes.remove(eliminar)
            print("Estudiante eliminado")
        else:
            print("El estudiante no existe")

    # Salir del programa
    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida")