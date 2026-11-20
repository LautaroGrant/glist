from typing import Any

class _Nodo:
    def __init__(self, dato:Any=None, prox = None):
        self.prox = prox
        self.dato = dato

    def __str__(self):
        return str(self.dato)

class ListaEnlazada:
    def __init__(self):
        self.prim = None
        self.len = 0

    def append(self, data:any, index=None) -> None:
        nodo = _Nodo(data)
        
        if index == None:
            index = self.len
        
        if index > self.len:
            raise ValueError("Error: El index es mayor a la capacidad total de la lista")
        
        if index == 0:
            prox_temp = self.prim
            self.prim = nodo
            nodo.prox = prox_temp

        if index > 0:
            elemento_iterado = self.prim
            proximo_iterado = self.prim.prox
            for i in range(index - 1):
                elemento_iterado = proximo_iterado
                proximo_iterado = proximo_iterado.prox
            nodo.prox = proximo_iterado
            elemento_iterado.prox = nodo
            
        self.len += 1

    def pop(self, index:int=None) -> _Nodo:
        if index == None:
            index = self.len

        if index == 0:
            primer_elemento = self.prim
            self.prim = self.prim.prox
            self.len -= 1
            return primer_elemento

        if index > 0:
            elemento_iterado = self.prim
            proximo_iterado = self.prim.prox
            for i in range(index - 1):
                elemento_iterado = proximo_iterado
                proximo_iterado = proximo_iterado.prox
            elemento_a_retornar = proximo_iterado
            elemento_iterado.prox = proximo_iterado.prox
            self.len -= 1
            return elemento_a_retornar
    
    def trail(self) -> list:
        lista_a_devolver = []
        nodo_iterable = self.prim
        for i in range(self.len):
            lista_a_devolver.append(nodo_iterable.dato)
            nodo_iterable = nodo_iterable.prox
        return lista_a_devolver
        
        
    def __str__(self):
        return str(self.len)
    
lista1 = ListaEnlazada()
lista1.append("hola")
lista1.append("lol")
print(lista1.prim, lista1.prim.prox)
a = lista1.pop(0)
print(a)
print(lista1.trail())
