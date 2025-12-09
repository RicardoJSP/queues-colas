# LOGISTICA "EXPRESS"

# Importamos la clase "deque" desde collections para manejar la cola de encomiendas:
from collections import deque

# Creamos la clase o el "molde" de nuestro algoritmo con el que vamos a trabajar:


class SistemaEncomiendas:
    # Iniciamos el sistema y creamos la cola vacía: (SELF: CADA OBJETO TIENE SU PROPIA LISTA, INDEPENDIENTE)
    def __init__(self):
        self.encomiendas_express = deque()

    # Creamos la función para agregar encomiendas a la cola:
    def agregar_encomienda(self, destinatario, direccion, telefono, peso, ID_ENCOMIENDA):
        encomienda = {
            "destinatario": destinatario,
            "direccion": direccion,
            "telefono": telefono,
            "peso": peso,
            "ID_ENCOMIENDA": ID_ENCOMIENDA
        }
        # Agregamos encomiendas al final de la cola utilizando "append()":
        self.encomiendas_express.append(encomienda)
        print(
            f"Encomienda {ID_ENCOMIENDA} recibida en bodega para {destinatario}")

# Creamos la función para despachar encomiendas en el orden que fueron recibidas:
    def despachar_encomienda(self):
        if len(self.encomiendas_express) == 0:
            print("No hay encomiendas para despachar")
        else:
            encomienda_despachada = self.encomiendas_express.popleft()
            print(
                f"Encomienda {encomienda_despachada['ID_ENCOMIENDA']} despachada con éxito")

# Creamos una función para ver cuántas encomiendas quedan pendientes por despachar:
    def encomiendas_pendientes(self):
        total_pendientes = len(self.encomiendas_express)
        if total_pendientes > 0:
            print(
                f"Total de encomiendas pendientes por despachar: {total_pendientes}")
        else:
            print("No hay encomiendas pendientes por despachar")


# Creamos un objeto de la clase para probar el sistema que hemos creado,
# agregando y despachando encomiendas:
bodega_concepcion = SistemaEncomiendas()

# Agregamos encomiendas al sistema:
bodega_concepcion.agregar_encomienda(
    destinatario="Constanza",
    direccion="21 de Mayo",
    telefono="973282330",
    peso=2.5,
    ID_ENCOMIENDA="ID_13232141"
)

bodega_concepcion.agregar_encomienda(
    destinatario="Ricardo S.",
    direccion="21 de Mayo",
    telefono="973282330",
    peso=30.5,
    ID_ENCOMIENDA="ID_13232142"
)

bodega_concepcion.agregar_encomienda(
    destinatario="Snow",
    direccion="21 de Mayo",
    telefono="973282330",
    peso=1.5,
    ID_ENCOMIENDA="ID_13232143"
)

# Despachamos encomiendas del sistema:
bodega_concepcion.despachar_encomienda()
bodega_concepcion.encomiendas_pendientes()
print()
bodega_concepcion.despachar_encomienda()
bodega_concepcion.despachar_encomienda()
bodega_concepcion.despachar_encomienda()
