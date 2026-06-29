# archivo: cliente.py
class Cliente:
    def __init__(self, nombre: str, edad: int, telefono: str, cliente_frecuente: bool):
        # Atributos básicos del cliente
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.cliente_frecuente = cliente_frecuente

    def __str__(self) -> str:
        # Representación en texto del objeto
        frecuente = "Sí" if self.cliente_frecuente else "No"
        return (
            f"Cliente: {self.nombre} | "
            f"Edad: {self.edad} | "
            f"Teléfono: {self.telefono} | "
            f"Cliente frecuente: {frecuente}"
        )