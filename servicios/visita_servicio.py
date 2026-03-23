from modelos.visitante import Visitante

class VisitaServicio:
def **init**(self):
self._visitantes = []

```
def registrar(self, cedula, nombre, motivo):
    for v in self._visitantes:
        if v.cedula == cedula:
            raise ValueError("La cédula ya está registrada")

    visitante = Visitante(cedula, nombre, motivo)
    self._visitantes.append(visitante)

def obtener_todos(self):
    return self._visitantes

def eliminar(self, cedula):
    self._visitantes = [v for v in self._visitantes if v.cedula != cedula]
```
