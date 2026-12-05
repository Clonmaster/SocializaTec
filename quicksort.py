def particionar(arr, inicio, fin):
    """Partición de Lomuto: menores a la izquierda del pivote."""
    pivote = arr[fin]  # Seleccionamos el último elemento como pivote
    i = inicio - 1     # Frontera de los elementos menores

    for j in range(inicio, fin):
        if arr[j] <= pivote:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Colocamos el pivote en su posición definitiva
    arr[i + 1], arr[fin] = arr[fin], arr[i + 1]
    return i + 1

def quicksort(arr, inicio=0, fin=None):
    """Ordenamiento recursivo in-place O(n log n) promedio."""
    if fin is None:
        fin = len(arr) - 1
    if inicio < fin:
        idx_pivote = particionar(arr, inicio, fin)
        quicksort(arr, inicio, idx_pivote - 1)  # Subarreglo izquierdo
        quicksort(arr, idx_pivote + 1, fin)     # Subarreglo derecho
    return arr

# --- Prueba de ejecución ---
tiempos = [42, 17, 93, 8, 55, 29, 71]
print("Quicksort:", quicksort(tiempos))