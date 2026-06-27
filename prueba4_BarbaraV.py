tareas=[]
#VALIDACION

def validar_descripcion(descripcion):
    return descripcion.strip() != ""

def validar_prioridad(prioridad):
    return 1 <= prioridad <= 10

def validar_tiempo_estimado(tiempo_estimado):
    return tiempo_estimado > 0

#MENU

def mostrar_menu():

    print("\n-------MENU PRINCIPAL---------")
    print("1. Agregar tarea")
    print("2. Buscar tarea")
    print("3. Eliminar tarea")
    print("4. Actualizar estado")
    print("5. Mostrar tareas")
    print("6. Salir")
    print("-----------------------")

def leer_opcion():

    while True:

        try:

            opcion=int(input("Seleccione una opcion (1-6): "))

            if 1<=opcion<=6:
                return opcion
            else:
                print("Seleccione una opcion valida entre 1 y 6")

        except ValueError:
            print("ERROR: Ingrese valores numericos validos")

#FUNCIONES DE TAREAS

def agregar_tarea(lista):

    descripcion=input("Ingrese la descripcion de la tarea: ")

    if not validar_descripcion(descripcion):
        print("Error: La descripcion no puede estar vacia")
        return

    try:

        prioridad=int(input("Ingrese la prioridad de la tarea (1-10): "))

        if not validar_prioridad(prioridad):
            print("Ingrese un numero valido entre 1 y 10")
            return

    except ValueError:
        print("ERROR: Ingrese solo numeros enteros")
        return

    try:

        tiempo_estimado=float(input("Ingrese el tiempo estimado: "))

        if not validar_tiempo_estimado(tiempo_estimado):
            print("El tiempo debe ser mayor que 0")
            return

    except ValueError:
        print("ERROR: Ingrese solo numeros")
        return

    tarea={
        "Descripcion":descripcion,
        "Prioridad":prioridad,
        "Tiempo estimado":tiempo_estimado,
        "Estado":False
    }

    lista.append(tarea)

    print("Tarea agregada correctamente")

def buscar_tarea(lista,descripcion):

    for i in range(len(lista)):

        if lista[i]["Descripcion"]==descripcion:
            return i

    return -1

def eliminar_tarea(lista):

    descripcion=input("Ingrese la descripcion de la tarea a eliminar: ")

    posicion=buscar_tarea(lista,descripcion)

    if posicion!=-1:
        lista.pop(posicion)
        print("Tarea eliminada correctamente")
    else:
        print("La tarea 'descripcion' no se encuentra registrada.")

def actualizar_estado(lista):

    for tarea in lista:

        if tarea["Prioridad"]>5:
            tarea["Estado"]=True
        else:
            tarea["Estado"]=False

    print("Estado actualizado correctamente")

def mostrar_tareas(lista):

    actualizar_estado(lista)

    if len(lista)==0:
        print("No existen tareas registradas")
        return

    print("\n===== LISTA DE TAREAS =====")

    for tarea in lista:

        estado="COMPLETADO" if tarea["Estado"] else "PENDIENTE"

        print("Descripcion:",tarea["Descripcion"])
        print("Prioridad:",tarea["Prioridad"])
        print("Tiempo estimado:",tarea["Tiempo estimado"])
        print("Estado:",estado)
        print("==========================")

#PROGRAMA PRINCIPAL

while True:

    mostrar_menu()

    opcion=leer_opcion()

    if opcion==1:

        agregar_tarea(tareas)

    elif opcion==2:

        descripcion=input("Ingrese la descripcion de la tarea a buscar: ")

        posicion=buscar_tarea(tareas,descripcion)

        if posicion!=-1:

            tarea=tareas[posicion]

            estado="COMPLETADO" if tarea["Estado"] else "PENDIENTE"

            print("\nTarea encontrada")
            print("Posicion:",posicion)
            print("Descripcion:",tarea["Descripcion"])
            print("Prioridad:",tarea["Prioridad"])
            print("Tiempo estimado:",tarea["Tiempo estimado"])
            print("Estado:",estado)

        else:

            print("Tarea no encontrada")

    elif opcion==3:

        eliminar_tarea(tareas)

    elif opcion==4:

        actualizar_estado(tareas)

    elif opcion==5:

        mostrar_tareas(tareas)

    elif opcion==6:

        print("Gracias por usar el sistema")
        break

    else:

        print("Ingrese una opcion valida")


