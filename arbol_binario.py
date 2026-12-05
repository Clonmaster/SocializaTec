# Fase 1: El nodo del árbol

class NodoArbol:
    def __init__(self, folio):
        self.folio = folio
        self.izquierdo = None
        self.derecho = None
        
#Fase 2: El gestor del árbol

class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None
        
    def insertar(self,folio):
        #Si el árbol está vacío, el nuevo nodo se convierte en la raíz
        if self.raiz is None:
            self.raiz = NodoArbol(folio)
            print(f"Raíz plantada: {folio}")
        else:
            #Si ya hay una raíz, delegamos a un método recursivo
            self._insertar_recursivo (self.raiz, folio)
            
    def _insertar_recursivo(self, nodo_actual, folio):
        #REGLA DEL BST: Menores a la izquierda
        if folio < nodo_actual.folio:
            if nodo_actual.izquierdo is None:
                nodo_actual.izquierdo = NodoArbol(folio)
                print(f"Insertado {folio} a la izquierda de {nodo_actual.folio}")
            else:
                self._insertar_recursivo(nodo_actual.izquierdo, folio)
        #REGLA DEL BST: Mayores a la derecha
        elif folio > nodo_actual.folio:
            if nodo_actual.derecho is None:
                nodo_actual.derecho = NodoArbol(folio)
                print(f"Insertado {folio} a la derecha de {nodo_actual.folio}")
            else:
                self._insertar_recursivo(nodo_actual.derecho, folio)
        else:
            print(f"El folio: {folio} ya existe dentro del árbol. No se permiten duplicados")
            
    def buscar(self,folio):
        if self.raiz is None:
            print(f"El folio: {folio} no existe en el árbol")
        else:
            self._buscar_recursivo(self.raiz, folio)
            
        
    def _buscar_recursivo(self,nodo_actual, folio):
        if folio == nodo_actual.folio or folio == nodo_actual.izquierdo or folio == nodo_actual.derecho:
            print(f"El folio: {folio} existe dentro del árbol")
        elif nodo_actual.izquierdo is None or nodo_actual.derecho is None:
            print(f"El folio: {folio} no existe dentro del árbol")  
        elif folio<nodo_actual.folio:          
            self._buscar_recursivo(nodo_actual.izquierdo, folio)
        elif folio>nodo_actual.folio:
            self._buscar_recursivo(nodo_actual.derecho,folio)
            
            
            
            
#PRUEBA
sistema_tickets = ArbolBinarioBusqueda()
sistema_tickets.insertar(5000) #Raíz
sistema_tickets.insertar(2000) #Izquierda
sistema_tickets.insertar(7000) #Derecha
sistema_tickets.insertar(8500) #Derecha de 7000

sistema_tickets.buscar(8500)
sistema_tickets.buscar(850)


