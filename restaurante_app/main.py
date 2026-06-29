from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear restaurante
mi_restaurante = Restaurante()

# Crear productos

producto1 = Producto(
    "Hamburguesa",
    6.50,
    "Comida",
    True
)

producto2 = Producto(
    "Jugo Natural",
    2.75,
    "Bebida",
    True
)

# Crear clientes

cliente1 = Cliente(
    "Luis Castillo",
    21,
    "0999999999",
    True
)

cliente2 = Cliente(
    "María Pérez",
    30,
    "0988888888",
    False
)

# Agregar productos

mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)

# Agregar clientes

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostrar información

mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()