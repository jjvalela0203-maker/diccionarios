estudiantes={
1: {"nombre": "carlos", "edad": 20, "estrato": 4},
2: {"nombre": "Maria", "edad": 22, "estrato": 3},
3: {"nombre": "Jose", "edad": 19, "estrato": 2},
4: {"nombre": "Ana", "edad": 21, "estrato": 5},
5: {"nombre": "Luis", "edad": 23, "estrato": 1},
6: {"nombre": "Elena", "edad": 20, "estrato": 4}
}

active=True
while active:
    print("\n--- MENÚ DE ESTUDIANTES ---")
    print("1. Agregar estudiante")
    print("2. Eliminar estudiante")
    print("3. Buscar estudiante")
    print("4. Salir")

    opcion = input("\nSeleccione una opción (1-4): ")

    if opcion == "1":
        ide = int(input("Ingrese el ID del nuevo estudiante: "))
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        estrato = int(input("Estrato: "))
        estudiantes[ide] = {"nombre": nombre, "edad": edad, "estrato": estrato}
        print(f"Estudiante {nombre} agregado con éxito.")

    elif opcion == "2":
        ide = int(input("Ingrese el ID del estudiante a eliminar: "))
        if ide in estudiantes:
            eliminado = estudiantes.pop(ide)
            print(f"Estudiante {eliminado['nombre']} eliminado.")
        else:
            print("Error: El ID no existe.")

    elif opcion == "3":
        ide = int(input("Ingrese el ID a buscar: "))
        if ide in estudiantes:
            print(f"Datos encontrados: {estudiantes[ide]}")
        else:
            print("Error: Estudiante no encontrado.")

    elif opcion == "4":
        print("Saliendo del sistema...")
        active = False
    else:
        print("Opción no válida, intente de nuevo.")