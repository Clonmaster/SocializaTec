import json
import os
from typing import Optional, Tuple

class Nodo:
    def __init__(self, titulo: str, contenido: str, estado: str, autor: str):
        self.titulo = titulo
        self.contenido = contenido
        self.estado = estado
        self.autor = autor
        self.siguiente: Optional["Nodo"] = None

class Pila:
    def __init__(self, archivo: str = "publicaciones.json"):
        self.cima: Optional[Nodo] = None
        self.archivo = archivo
        self.cargar_desde_archivo()

    def is_empty(self) -> bool:
        return self.cima is None

    def push(self, titulo: str, contenido: str, estado: str, autor: str, guardar: bool = True) -> None:
        nuevo_nodo = Nodo(titulo, contenido, estado, autor)
        nuevo_nodo.siguiente = self.cima
        self.cima = nuevo_nodo
        if guardar:
            self.guardar_en_archivo()

    def pop(self) -> Optional[Tuple[str, str, str, str]]:
        if self.is_empty():
            print("\t - - - NO HAY PUBLICACIONES :C - - -")
            return None

        nodo_eliminado = self.cima
        self.cima = self.cima.siguiente
        self.guardar_en_archivo()

        return (
            nodo_eliminado.titulo,
            nodo_eliminado.contenido,
            nodo_eliminado.estado,
            nodo_eliminado.autor,
        )

    def pop_por_autor(self, autor_buscado: str) -> Optional[str]:
        if self.is_empty():
            return None

        pila_auxiliar = []
        publicacion_eliminada = None

        while not self.is_empty():
            if self.cima.autor == autor_buscado:
                publicacion_eliminada = self.cima.titulo
                self.cima = self.cima.siguiente
                break
            else:
                nodo_temp = self.cima
                self.cima = self.cima.siguiente
                nodo_temp.siguiente = None
                pila_auxiliar.append(nodo_temp)

        while pila_auxiliar:
            nodo_regreso = pila_auxiliar.pop()
            nodo_regreso.siguiente = self.cima
            self.cima = nodo_regreso

        if publicacion_eliminada is not None:
            self.guardar_en_archivo()

        return publicacion_eliminada

    def peek(self) -> Optional[Tuple[str, str]]:
        if self.is_empty():
            return None
        return self.cima.titulo, self.cima.autor

    def peek_autor(self, autor_buscado: str) -> Optional[str]:
        nodo_actual = self.cima
        while nodo_actual is not None:
            if nodo_actual.autor == autor_buscado:
                return nodo_actual.titulo
            nodo_actual = nodo_actual.siguiente
        return None

    def show(self) -> None:
        if self.is_empty():
            print("\n                        NO HAY PUBLICACIONES\n")
            print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\n\n")
            return

        nodo_actual = self.cima
        while nodo_actual is not None:
            print(f"\n\t Publicación de {nodo_actual.autor}\n")
            print(f"\n\t - - {nodo_actual.titulo} - -\n")
            print(f"\t{nodo_actual.contenido}")
            print(f"\n\t\tEstado: {nodo_actual.estado}\n")
            nodo_actual = nodo_actual.siguiente
            print(" ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░\n\n")

    def guardar_en_archivo(self) -> None:
        datos = []
        nodo_actual = self.cima
        while nodo_actual is not None:
            datos.append({
                "titulo": nodo_actual.titulo,
                "contenido": nodo_actual.contenido,
                "estado": nodo_actual.estado,
                "autor": nodo_actual.autor,
            })
            nodo_actual = nodo_actual.siguiente

        try:
            with open(self.archivo, "w", encoding="utf-8") as f:
                json.dump(datos, f, indent=4, ensure_ascii=False)
        except (IOError, OSError) as e:
            print(f"\n\t[Error] No se puede guardar '{self.archivo}': {e}")

    def cargar_desde_archivo(self) -> None:
        if not os.path.exists(self.archivo):
            return

        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            print(f"\n\t[Error] No se puede cargar '{self.archivo}': {e}")
            return

        for pub in reversed(datos):
            if all(k in pub for k in ("titulo", "contenido", "estado", "autor")):
                self.push(
                    pub["titulo"],
                    pub["contenido"],
                    pub["estado"],
                    pub["autor"],
                    guardar=False,
                )
