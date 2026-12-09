from quicksort import obtener_lista_publicaciones, quicksort


def busqueda_binaria_autor(pila_feed, autor_buscado):
    datos = obtener_lista_publicaciones(pila_feed)
    if not datos:
        return []

    lista_ordenada = quicksort(datos, clave="autor")
    objetivo = autor_buscado.strip().lower()

    inicio = 0
    fin = len(lista_ordenada) - 1
    indice_encontrado = -1

    while inicio <= fin:
        medio = (inicio + fin) // 2
        autor_medio = lista_ordenada[medio]["autor"].lower()

        if autor_medio == objetivo:
            indice_encontrado = medio
            break
        elif autor_medio < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1

    if indice_encontrado == -1:
        return []

    resultados = [lista_ordenada[indice_encontrado]]

    izq = indice_encontrado - 1
    while izq >= 0 and lista_ordenada[izq]["autor"].lower() == objetivo:
        resultados.append(lista_ordenada[izq])
        izq -= 1

    der = indice_encontrado + 1
    while der < len(lista_ordenada) and lista_ordenada[der]["autor"].lower() == objetivo:
        resultados.append(lista_ordenada[der])
        der += 1

    return resultados