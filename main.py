from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

restaurante = Restaurante("Restaurante Sabor Manabita")

producto1 = Producto("Encebollado", "Plato típico", 3.50)
producto2 = Producto("Jugo natural", "Bebida", 1.25)
producto3 = Producto("Seco de pollo", "Almuerzo", 4.00)

cliente1 = Cliente("Diego Sánchez", "1300000000", "0999999999")
cliente2 = Cliente("María Zambrano", "1311111111", "0988888888")

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

restaurante.mostrar_informacion()