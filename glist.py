from typing import Any, Self

class _Nodo:
    def __init__(self, dato:Any=None, prox = None):
        self.prox = prox
        self.dato = dato

    def __str__(self):
        return str(self.dato)

class glist:
    def __init__(self):
        self.prim = None
        self.len = 0

    def append(self, data:Any, index=None) -> Self:
        nodo = _Nodo(data)
        
        if index == None:
            index = self.len
        
        if index > self.len:
            raise IndexError("Error: Index specified is greater than the length of the linked-list")

        if index < 0:
            raise IndexError("Error: Index specified cannot be negative.")
        
        if index == 0:
            prox_temp = self.prim
            self.prim = nodo
            nodo.prox = prox_temp

        if index > 0:
            elemento_iterado = self.prim
            proximo_iterado = self.prim.prox
            for _ in range(index - 1):
                elemento_iterado = proximo_iterado
                proximo_iterado = proximo_iterado.prox
            nodo.prox = proximo_iterado
            elemento_iterado.prox = nodo
            
        self.len += 1
        return self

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
            for _ in range(index - 1):
                elemento_iterado = proximo_iterado
                proximo_iterado = proximo_iterado.prox
            elemento_a_retornar = proximo_iterado
            elemento_iterado.prox = proximo_iterado.prox
            self.len -= 1
            return elemento_a_retornar

    def remove(self, value:Any, err_handling=False) -> bool:

        if self.len == 0:
            if err_handling:
                raise ValueError(f"There is not '{value}' element in linked-list to remove.")
            else:
                return False

        elemento_iterable = self.prim
        elemento_siguiente = self.prim.prox

        if elemento_iterable != None:
            if value == elemento_iterable.dato:
                self.prim = self.prim.prox
                self.len -= 1
                return True

        for _ in range(self.len - 1):
            if elemento_siguiente.dato == value:
                elemento_iterable.prox = elemento_siguiente.prox
                self.len -= 1
                return True
    
    def trail(self) -> list:
        lista_a_devolver = []
        nodo_iterable = self.prim
        for _ in range(self.len):
            lista_a_devolver.append(nodo_iterable.dato)
            nodo_iterable = nodo_iterable.prox
        return lista_a_devolver

    def __eq__(self, other):
        if isinstance(other, glist) == False:
            return False

        if self.len != other.len:
            return False

        elemento_uno = self.prim
        elemento_otro = other.prim
        for _ in range(self.len):
            if elemento_uno.dato == elemento_otro.dato:
                elemento_uno = elemento_uno.prox
                elemento_otro = elemento_otro.prox
            else:
                return False
            
        return True
        
    def __str__(self):
        return str(self.len)