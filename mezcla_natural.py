import os


# Obtiene un registro del archivo y extrae su clave de ordenamiento.
# Si ya no existen registros, devuelve None.
def leer_registro(archivo):
    linea = archivo.readline()
    if not linea:
        return None

    registro = linea.rstrip("\n")
    clave = registro.split("|")[0].lower()

    return clave, registro


# Divide el archivo original en dos archivos temporales.
# Identifica los tramos naturales cuando la clave actual es menor
# que la anterior y cambia el archivo de destino.
def dividir_natural(archivo, temporal1, temporal2):
    tramos = 0

    with open(archivo, "r", encoding="utf-8") as origen, \
         open(temporal1, "w", encoding="utf-8") as f1, \
         open(temporal2, "w", encoding="utf-8") as f2:

        salida = f1
        anterior = None

        for linea in origen:
            registro = linea.rstrip("\n")

            if not registro:
                continuea

            clave = registro.split("|")[0].lower()

            if anterior is None:
                tramos = 1
            elif clave < anterior:
                salida = f2 if salida is f1 else f1
                tramos += 1

            salida.write(registro + "\n")
            anterior = clave

    return tramos


# Combina los registros de los dos archivos temporales.
# Compara sus claves y escribe primero el registro menor,
# respetando los tramos naturales encontrados en cada archivo.
def combinar_natural(temporal1, temporal2, archivo_salida):

    with open(temporal1, "r", encoding="utf-8") as f1, \
         open(temporal2, "r", encoding="utf-8") as f2, \
         open(archivo_salida, "w", encoding="utf-8") as resultado:

        r1 = leer_registro(f1)
        r2 = leer_registro(f2)

        while r1 is not None and r2 is not None:
            fin1 = False
            fin2 = False

            # Compara los registros mientras ambos tramos continúen.
            while not fin1 and not fin2:

                if r1[0] <= r2[0]:
                    resultado.write(r1[1] + "\n")
                    anterior1 = r1[0]
                    r1 = leer_registro(f1)

                    if r1 is None or r1[0] < anterior1:
                        fin1 = True

                else:
                    resultado.write(r2[1] + "\n")
                    anterior2 = r2[0]
                    r2 = leer_registro(f2)

                    if r2 is None or r2[0] < anterior2:
                        fin2 = True

            # Escribe los registros restantes del primer tramo.
            while not fin1:
                resultado.write(r1[1] + "\n")
                anterior1 = r1[0]
                r1 = leer_registro(f1)

                if r1 is None or r1[0] < anterior1:
                    fin1 = True

            # Escribe los registros restantes del segundo tramo.
            while not fin2:
                resultado.write(r2[1] + "\n")
                anterior2 = r2[0]
                r2 = leer_registro(f2)

                if r2 is None or r2[0] < anterior2:
                    fin2 = True

        # Copia los registros que todavía queden en cualquiera
        # de los dos archivos temporales.
        while r1 is not None:
            resultado.write(r1[1] + "\n")
            r1 = leer_registro(f1)

        while r2 is not None:
            resultado.write(r2[1] + "\n")
            r2 = leer_registro(f2)


# Recupera las publicaciones de la pila, las guarda en un archivo
# y aplica el algoritmo de mezcla natural para ordenarlas.
# Finalmente devuelve una lista con las publicaciones ordenadas.
def mezcla_natural_publicaciones(pila_feed, archivo_reporte="reporte_ordenado.txt", clave="estado"):

    publicaciones = []
    actual = pila_feed.cima

    # Recorre la pila y obtiene los datos de cada publicación.
    while actual is not None:
        publicaciones.append({
            "titulo": actual.titulo,
            "contenido": actual.contenido,
            "estado": actual.estado,
            "autor": actual.autor
        })

        actual = actual.siguiente

    if not publicaciones:
        return []

    # Guarda las publicaciones en el archivo principal.
    # Se utiliza el separador | para distinguir cada campo.
    with open(archivo_reporte, "w", encoding="utf-8") as archivo:
        for pub in publicaciones:
            orden = pub[clave].replace("|", " ").replace("\n", " ")
            titulo = pub["titulo"].replace("|", " ").replace("\n", " ")
            autor = pub["autor"].replace("|", " ").replace("\n", " ")
            estado = pub["estado"].replace("|", " ").replace("\n", " ")
            contenido = pub["contenido"].replace("|", " ").replace("\n", " ")

            archivo.write(
                f"{orden}|{titulo}|{autor}|{estado}|{contenido}\n"
            )

    # Repite la división y combinación hasta que solo exista
    # un tramo natural, lo que indica que el archivo está ordenado.
    while True:
        cantidad = dividir_natural(
            archivo_reporte, "f1.txt", "f2.txt"
        )

        if cantidad <= 1:
            break

        combinar_natural("f1.txt", "f2.txt", archivo_reporte)

    # Lee el archivo final y reconstruye las publicaciones
    # en una lista de diccionarios.
    resultado = []

    with open(archivo_reporte, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            datos = linea.rstrip("\n").split("|")

            if len(datos) == 5:
                resultado.append({
                    "titulo": datos[1],
                    "autor": datos[2],
                    "estado": datos[3],
                    "contenido": datos[4]
                })

    # Elimina los archivos temporales utilizados durante
    # el proceso de ordenamiento.
    for temporal in ("f1.txt", "f2.txt"):
        if os.path.exists(temporal):
            os.remove(temporal)

    return resultado
