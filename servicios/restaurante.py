class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\nPRODUCTOS REGISTRADOS:")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print("\nCLIENTES REGISTRADOS:")
        for cliente in self.clientes:
            print(cliente)

    def mostrar_informacion(self):
        print(f"\nRestaurante: {self.nombre}")
        self.mostrar_productos()
        self.mostrar_clientes()