from pila import Pila
from quicksort import quicksort, obtener_lista_publicaciones
from arbol_binario import ArbolBinarioBusqueda
from mezcla_natural import mezcla_natural_publicaciones
from busquedas import busqueda_binaria_autor
import os

feed = Pila()

def crearPublicacion(nombre,apellido): #O(1)
    os.system('cls')
    print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                          SOCIALIZA-TEC                          ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(f"\n\t{nombre} {apellido}\t|\tPágina Principal\n")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                                                                 ░")
    print(" ░                       CREA TU PUBLICACIÓN                       ░")
    print(" ░                                                                 ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    titulo = input("\n\tTÍTULO: ")
    contenido = input("\n\t¿Qué estas pensando?\n\n\t")
    estado = input("\n\tESTADO: ")
    feed.push(titulo, contenido,estado,nombre + " " + apellido)
    return "\n\t\t¡ La publicación se ha realizado exitosamente :D !\n"
    
def verFeed(): #O(n)
    print(" ░                                                                 ░")
    print(" ░                     PUBLICACIONES RECIENTES                     ░")
    print(" ░                                                                 ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    feed.show()

def mostrar_publicaciones_ordenadas(lista, mensaje="NO HAY PUBLICACIONES"):
    if not lista:
        print(f"\n                        {mensaje}\n")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\n\n")
        return

    for pub in lista:
        print(f"\n\t Publicación de {pub['autor']}\n")
        print(f"\n\t - - {pub['titulo']} - -\n")
        print(f"\t{pub['contenido']}")
        print(f"\n\t\tEstado: {pub['estado']}\n")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\n\n")
    
def eliminarPublicacion(nombre, apellido):  # O(n)
    os.system('cls')
    print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                          SOCIALIZA-TEC                          ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
    print(" ░                                                                 ░")
    print(" ░                       ELIMINAR PUBLICACIÓN                      ░")
    print(" ░                                                                 ░")
    print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")

    usuario_actual = f"{nombre} {apellido}"
    titulo_propio = feed.peek_autor(usuario_actual)

    if titulo_propio is None:
        return "\tNO TIENES PUBLICACIONES PARA ELIMINAR\n"

    while True:
        delete = input(f"\n     ¿Estás seguro de eliminar tu última publicación ({titulo_propio})?\n\t1. Si\t2. No\n\t-> ").strip()
        if delete == "1":
            feed.pop_por_autor(usuario_actual)
            return "\tPublicación eliminada correctamente.\n"
        elif delete == "2":
            return ""
        else:
            print("ERROR - Entrada incorrecta")

def verPerfilUsuario(nombre_logueado, apellido_logueado, nodo_usuario):
    publicaciones_usuario = busqueda_binaria_autor(feed, nodo_usuario.nombre_completo)
    mensaje_error = ""

    while True:
        os.system('cls')
        print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(" ░                          SOCIALIZA-TEC                          ░")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(f"\n\t{nombre_logueado} {apellido_logueado}\t|\tPerfil de Estudiante\n")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(f"\n\tNombre : {nodo_usuario.nombre_completo}")
        print(f"\tCorreo : {nodo_usuario.correo}")
        print(f"\tPublicaciones realizadas: {len(publicaciones_usuario)}\n")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(" ░                                                                 ░")
        print(" ░                   PUBLICACIONES DEL ESTUDIANTE                  ░")
        print(" ░                                                                 ░")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")

        mostrar_publicaciones_ordenadas(publicaciones_usuario,"AÚN NO TIENE PUBLICACIONES")

        if mensaje_error:
            print(mensaje_error)
            mensaje_error = ""

        opcion = input("\t0. Volver al directorio\n\t\t-> ").strip()
        if opcion == "0":
            return
        else:
            mensaje_error = "\n\tERROR - Entrada incorrecta\n"

def directorioUsuarios(nombre, apellido):  # O(n)
    arbol_usuarios = ArbolBinarioBusqueda()
    mensaje_busqueda = ""

    while True:
        os.system('cls')
        print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(" ░                          SOCIALIZA-TEC                          ░")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(f"\n\t{nombre} {apellido}\t|\tUsuarios Registrados\n")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\n")

        arbol_usuarios.mostrar_in_order()

        print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")

        if mensaje_busqueda:
            print(mensaje_busqueda)
            mensaje_busqueda = ""

        opcion = input("\n\t1. Buscar estudiante por nombre\n\t0. Volver al feed\n\t\t-> ").strip()

        if opcion == "1":
            buscado = input("\n\tIngresa el nombre completo (Nombre Apellido): ").strip()
            encontrado = arbol_usuarios.buscar(buscado)
            if encontrado is not None:
                verPerfilUsuario(nombre, apellido, encontrado)
            else:
                mensaje_busqueda = f"\n\tNo se encontró ningún estudiante llamado '{buscado}'.\n"
        elif opcion == "0":
            return ""
        else:
            mensaje_busqueda = "\n\tERROR - Entrada incorrecta\n"

def ordenarPublicaciones(nombre, apellido):
    lista_ordenada = None
    criterio_texto = ""
    mensaje_orden = ""

    while True:
        os.system('cls')
        print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(" ░                          SOCIALIZA-TEC                          ░")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(f"\n\t{nombre} {apellido}\t|\tOrdenar Publicaciones\n")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")

        if lista_ordenada is not None:
            print(f"\n\t\t{criterio_texto}\n")
            print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
            mostrar_publicaciones_ordenadas(lista_ordenada)

        if mensaje_orden:
            print(mensaje_orden)
            mensaje_orden = ""

        op = input(
            "\n\t1. Ver publicaciones en orden alfabético del autor\n"
            "\t2. Generar reporte de publicaciones\n"
            "\t0. Volver al feed\n"
            "\t\t-> "
        ).strip()

        if op == "1":
            datos = obtener_lista_publicaciones(feed)
            lista_ordenada = quicksort(datos, clave="autor") if datos else []
            criterio_texto = "PUBLICACIONES ORDENADAS POR AUTOR (A - Z)"
        elif op == "2":
            lista_ordenada = mezcla_natural_publicaciones(feed, "reporte_ordenado.txt", clave="titulo")
            criterio_texto = "REPORTE DE PUBLICACIONES (A - Z)"
            if lista_ordenada:
                mensaje_orden = "\n\t¡Reporte 'reporte_ordenado.txt' generado exitosamente!\n"
            else:
                mensaje_orden = "\n\tNo hay publicaciones para generar el reporte.\n"
        elif op == "0":
            return ""
        else:
            mensaje_orden = "\n\tERROR - Entrada incorrecta\n"
def menu_feed(nombre,apellido):
    mensaje=""
    op=True
    while True:
        os.system('cls')
        print("\n ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(" ░                          SOCIALIZA-TEC                          ░")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        print(f"\n\t\t{nombre} {apellido}\t|\tPágina Principal\n")
        print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░")
        verFeed()
        
        if mensaje:
            print(mensaje)
            mensaje = ""
            
        if op is False:
            print("ERROR - Entrada incorrecta")
            
        op = input("\t\tSeleccione la opción\n\t\t1. Crear Publicación\n\t\t2. Eliminar última publicación\n\t\t3. Usuarios\n\t\t4. Ordenar Publicaciones\n\t\t0. Cerrar Sesión\n\t\t\t-> ").strip()
        if op=="1":
            mensaje = crearPublicacion(nombre,apellido)
        elif op=="2":
            mensaje = eliminarPublicacion(nombre,apellido)
        elif op == "3":
            mensaje = directorioUsuarios(nombre, apellido)
        elif op == "4":
            mensaje = ordenarPublicaciones(nombre, apellido)
        elif op == "0":
            return 4
        else:
            op=False
            
        