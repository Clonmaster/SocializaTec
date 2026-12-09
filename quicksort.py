def obtener_lista_publicaciones(pila_feed):
    lista = []
    nodo_actual = pila_feed.cima
    while nodo_actual is not None:
        lista.append({
            "titulo": nodo_actual.titulo,
            "contenido": nodo_actual.contenido,
            "estado": nodo_actual.estado,
            "autor": nodo_actual.autor
        })
        nodo_actual = nodo_actual.siguiente
    return lista


def particionar(arr, inicio, fin, clave):
    pivote = arr[fin][clave].lower()
    i = inicio - 1

    for j in range(inicio, fin):
        if arr[j][clave].lower() <= pivote:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[fin] = arr[fin], arr[i + 1]
    return i + 1


def quicksort(arr, inicio=0, fin=None, clave="titulo"):
    if fin is None:
        fin = len(arr) - 1
    if inicio < fin:
        idx_pivote = particionar(arr, inicio, fin, clave)
        quicksort(arr, inicio, idx_pivote - 1, clave)
        quicksort(arr, idx_pivote + 1, fin, clave)
    return arr
