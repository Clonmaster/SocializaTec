import json
import os

class NodoArbol:
    def __init__(self, nombre_completo, correo):
        self.clave = nombre_completo.lower() 
        self.nombre_completo = nombre_completo
        self.correo = correo
        self.izquierdo = None
        self.derecho = None

class ArbolBinarioBusqueda:
    def __init__(self, archivo_usuarios="usuarios.json"):
        self.raiz = None
        self.archivo_usuarios = archivo_usuarios
        self.cargar_desde_usuarios()

    def insertar(self, nombre_completo, correo):  # O(log n) promedio
        if self.raiz is None:
            self.raiz = NodoArbol(nombre_completo, correo)
        else:
            self._insertar_recursivo(self.raiz, nombre_completo, correo)

    def _insertar_recursivo(self, nodo_actual, nombre_completo, correo):
        clave_nueva = nombre_completo.lower()

        if clave_nueva < nodo_actual.clave:
            if nodo_actual.izquierdo is None:
                nodo_actual.izquierdo = NodoArbol(nombre_completo, correo)
            else:
                self._insertar_recursivo(nodo_actual.izquierdo, nombre_completo, correo)
        elif clave_nueva > nodo_actual.clave:
            if nodo_actual.derecho is None:
                nodo_actual.derecho = NodoArbol(nombre_completo, correo)
            else:
                self._insertar_recursivo(nodo_actual.derecho, nombre_completo, correo)

    def buscar(self, nombre_buscado):  # O(log n) promedio
        """Busca un usuario por nombre completo y devuelve sus datos o None."""
        return self._buscar_recursivo(self.raiz, nombre_buscado.strip().lower())

    def _buscar_recursivo(self, nodo_actual, clave_buscada):
        if nodo_actual is None:
            return None
        if clave_buscada == nodo_actual.clave:
            return nodo_actual
        elif clave_buscada < nodo_actual.clave:
            return self._buscar_recursivo(nodo_actual.izquierdo, clave_buscada)
        else:
            return self._buscar_recursivo(nodo_actual.derecho, clave_buscada)

    def mostrar_in_order(self):  # O(n)
        """Recorrido In-Order: imprime todos los usuarios en orden alfabético."""
        if self.raiz is None:
            print("\n\tNo hay usuarios registrados en el directorio.\n")
            return
        self._in_order_recursivo(self.raiz)

    def _in_order_recursivo(self, nodo_actual):
        if nodo_actual is not None:
            self._in_order_recursivo(nodo_actual.izquierdo)
            print(f"\t • {nodo_actual.nombre_completo}  ({nodo_actual.correo})")
            self._in_order_recursivo(nodo_actual.derecho)

    def cargar_desde_usuarios(self):  # O(n log n)
        if not os.path.exists(self.archivo_usuarios):
            return
        with open(self.archivo_usuarios, "r", encoding="utf-8") as f:
            usuarios = json.load(f)

        for correo, datos in usuarios.items():
            nombre_completo = f"{datos['nombre']} {datos['apellido']}"
            self.insertar(nombre_completo, correo)
