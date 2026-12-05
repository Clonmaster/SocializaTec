class Nodo:
    
    def __init__(self,dato):
        self.dato = dato    # La información útil (ej. un número, texto, etc.)
        self.siguiente = None   # El puntero hacia el nodo que esta "debajo" en la pila
        
                
class PilaDinamica:
    
    def __init__(self):
        # Al inicio la pila esta vacía, no hay nada en la cima
        self.cima = None
        
    def is_empty(self):
        # Si la cima no apunta nada (None) , la pila esta vacía
        return self.cima is None
    
    def push(self,dato):
        # REGLA 1 : Crear nuevo nodo
        nuevo_nodo = Nodo(dato)
        
        # REGLA 2: Conectar el "cable" del nuevo nodo al que esta actualmente en la cima
        nuevo_nodo.siguiente = self.cima
        
        # REGLA 3: Actualizar la etiqueta "cima" para que apunte hacia nuestro nuevo nodo
        self.cima = nuevo_nodo        
        
                
    def pop(self):
        # La pila esta vacía ?
        if self.is_empty():
            return "Error: Underflow (La pila ya está vacia)"
        
        # 1. Rescatar el dato que van a devolver
        else:
            dato_salida = self.cima.dato
            
        # 2. Movemos la etiqueta "cima" al nodo de abajo
            self.cima = self.cima.siguiente
            
        # El recolector de basura de python eliminara el nodo desconectado
            return dato_salida
        
    def peek(self):
        # Solo se observa el dato de la cima sin desconectar nada
        if self.is_empty():
            return None
        else:
            return self.cima.dato
        
historial_urls = PilaDinamica()

#Insertar datos
historial_urls.push("google.com")
historial_urls.push("wikipedia.com")
historial_urls.push("youtube.com")

print (f"\nViendo actualmente: {historial_urls.peek()}")

print(f"\nCerrando pestaña: {historial_urls.pop()}")
print (f"\nViendo actualmente: {historial_urls.peek()}")