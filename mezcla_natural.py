def leer_int(f):
    linea = f.readline()
    return int(linea.strip()) if linea else None

def particionar_natural(origen, f1_p, f2_p):
    """Detecta tramos ascendentes naturales y cuenta cuántos existen."""
    tramos = 0
    with open(origen, "r") as src, open(f1_p, "w") as f1, open(f2_p, "w") as f2:
        destino = f1
        anterior = None
        for linea in src:
            val = int(linea.strip())
            if anterior is None:
                tramos = 1
            elif val < anterior:  # Fin del tramo natural: cambiamos de archivo
                destino = f2 if destino is f1 else f1
                tramos += 1
            destino.write(f"{val}\n")
            anterior = val
    return tramos

def fusionar_natural(f1_p, f2_p, destino):
    """Intercala un tramo completo de F1 con un tramo completo de F2."""
    with open(f1_p, "r") as f1, open(f2_p, "r") as f2, open(destino, "w") as out:
        v1, v2 = leer_int(f1), leer_int(f2)
        while v1 is not None and v2 is not None:
            fin1 = fin2 = False
            while not fin1 and not fin2:
                if v1 <= v2:
                    out.write(f"{v1}\n"); ant1 = v1; v1 = leer_int(f1)
                    if v1 is None or v1 < ant1: fin1 = True
                else:
                    out.write(f"{v2}\n"); ant2 = v2; v2 = leer_int(f2)
                    if v2 is None or v2 < ant2: fin2 = True
            while not fin1:
                out.write(f"{v1}\n"); ant1 = v1; v1 = leer_int(f1)
                if v1 is None or v1 < ant1: fin1 = True
            while not fin2:
                out.write(f"{v2}\n"); ant2 = v2; v2 = leer_int(f2)
                if v2 is None or v2 < ant2: fin2 = True
        while v1 is not None: out.write(f"{v1}\n"); v1 = leer_int(f1)
        while v2 is not None: out.write(f"{v2}\n"); v2 = leer_int(f2)

def mezcla_natural(archivo):
    while True:
        tramos = particionar_natural(archivo, "f1.txt", "f2.txt")
        if tramos <= 1:
            break  # Un solo tramo significa archivo 100% ordenado
        fusionar_natural("f1.txt", "f2.txt", archivo)