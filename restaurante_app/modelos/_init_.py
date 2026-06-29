# archivo: cliente.py
class Cliente:
    def __init__(self, nombre: str, edad: int, telefono: str, cliente_frecuente: bool):
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.cliente_frecuente = cliente_frecuente

    # Representación en texto del objeto
    def __str__(self) -> str:
        estado = "Frecuente" if self.cliente_frecuente else "Nuevo"
        return f"Cliente: {self.nombre}, Edad: {self.edad}, Teléfono: {self.telefono}, Estado: {estado}"