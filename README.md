# Glist

Glist is a linked list data structure library for Python.


An empty linked list can be created by assignment to the main class of the library, per example x = ListaEnlazada().

List of methods:

```python
.append(data:Any, index:int=None)

# adds a _Nodo class to the list where mandatory parameter is the data to store.
# Not specifying index results in adding the element in last position of the list.
# (At the moment, append function only supports adding a single element)


.pop(index:int=None) 
# Eliminates and returns the specified _Nodo in the list by index.
# Not specifying index results in popping the last element of the list.

.trail()
# Returns a list of the data contained in all the arranged _Nodo in the linked list, in ascending order.
```

Although fully functional, this was created for use in personal projects and overall recreational programming.
