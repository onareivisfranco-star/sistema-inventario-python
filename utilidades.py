def calcular_precio_final(precio_base: float, *descuentos: float, impuesto: float = 0.18, moneda: str = "DOP") -> tuple:
    nuevo_precio = precio_base 
    for descuento in descuentos:
        nuevo_precio = nuevo_precio * (1 - descuento)
    nuevo_precio = nuevo_precio * (1 + impuesto)    
    return nuevo_precio, moneda

def generar_reporte(**filtros: dict) -> None:
        for clave , valor in filtros.items():
            print(f"{clave}: {valor}")
generar_reporte(categoria="Electrónica", precio_max=5000)

productos = [
    {"nombre": "Laptop", "precio": 1500},
    {"nombre": "Teclado", "precio": 300},
    {"nombre": "Monitor", "precio": 1200},
    {"nombre": "Mouse", "precio": 150},
    {"nombre": "Impresora", "precio": 800},
    {"nombre": "Auriculares", "precio": 250},
    {"nombre": "Disco Duro", "precio": 650},
    {"nombre": "Memoria USB", "precio": 120},
    {"nombre": "Cámara Web", "precio": 450},
    {"nombre": "Parlantes", "precio": 500},
]
productos_descuento = list(map(lambda p: {"nombre": p["nombre"], "precio": p["precio"] * 0.90}, productos))

productos_caros = list(filter(
    lambda p: p["precio"] > 1000,
    productos
))
productos_ordenados = sorted(
    productos,
    key=lambda p: p["precio"]
)
# ==========================
# PRUEBAS PARTE A
# ==========================

# Prueba 1: calcular_precio_final()
print("===== PRUEBA 1: calcular_precio_final() =====")
precio, moneda = calcular_precio_final(100, 0.10, 0.05)
print(f"Precio final: {precio:.2f} {moneda}")
# Prueba 2: generar_reporte()
print("\n===== PRUEBA 2: generar_reporte() =====")
generar_reporte(categoria="Electrónica", precio_max=5000)
# Prueba 3: filter()
print("\n===== PRUEBA 3: Productos con precio mayor a RD$1000 =====")
for producto in productos_caros:
    print(f"- {producto['nombre']}: RD${producto['precio']:.2f}")
# Prueba 4: sorted()
print("\n===== PRUEBA 4: Productos ordenados por precio =====")
for producto in productos_ordenados:
    print(f"- {producto['nombre']}: RD${producto['precio']:.2f}")
# Prueba 5: map()
print("\n===== PRUEBA 5: Productos con 10% de descuento =====")
for producto in productos_descuento:
    print(f"- {producto['nombre']}: RD${producto['precio']:.2f}")

class Producto:
    total_productos = 0
     
    def __init__(self, nombre, precio, categoria, stock):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.__stock = stock
        Producto.total_productos += 1
    def agregar_stock(self, cantidad):
        self.__stock += cantidad

    def obtener_stock(self):
        return self.__stock

    def reducir_stock(self,cantidad):
        if cantidad <= self.__stock:
            self.__stock -= cantidad

        else:
            print('no hay suficiente en stock')
    def __str__(self) -> str:
        return f"Producto: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio} | Stock: {self.__stock}"

producto1= Producto("Laptop",1500,"Electrónica",9)
producto2= Producto("teclado",300,"Electronica",4)
producto3= Producto("impresora",800,"Electronica",4)

class ProductoDigital(Producto):
    def __init__(self, nombre, precio, categoria, stock, url_descarga):
            super().__init__(nombre, precio, categoria, stock)
            self.url_descarga = url_descarga
    def __str__(self) -> str:
        return f"{super().__str__()} | URL: {self.url_descarga}"        
    def reducir_stock(self, cantidad):
        print("El stock de los productos digitales es ilimitado.")  
class Inventario:
    def __init__(self):
        self.__productos = []
    def agregar_producto(self, producto):
        self.__productos.append(producto)
    def buscar_por_nombre(self, nombre):
        for producto in self.__productos:
            if producto.nombre == nombre:
                return producto
        return None
    def listar_todos(self):
        return self.__productos
    def reporte_stock_bajo(self, minimo: int = 5):
        for producto in self.__productos:
            if producto.obtener_stock() < minimo:
                 print(producto)
print("===== B1: PRODUCTO =====")

producto1 = Producto("Laptop", 1500, "Electrónica", 9)
producto2 = Producto("Teclado", 300, "Electrónica", 4)

print("Total productos creados:", Producto.total_productos)

print(producto1)
print("Stock inicial producto1:", producto1.obtener_stock())

producto1.agregar_stock(5)
print("Stock después de agregar:", producto1.obtener_stock())

producto1.reducir_stock(3)
print("Stock después de reducir:", producto1.obtener_stock())
print("\n===== B2: PRODUCTO DIGITAL =====")

juego = ProductoDigital(
    "video juego",
    200,
    "divercion",
    100,
    "https://video-juego.com"
)

print(juego)

juego.reducir_stock(10)  
print("Stock digital:", juego.obtener_stock())
print("\n===== B3: INVENTARIO =====")

inventario = Inventario()

p1 = Producto("Laptop", 1500, "Electrónica", 9)
p2 = Producto("Mouse", 150, "Electrónica", 3)
p3 = ProductoDigital("Juego", 500, "Digital", 100, "https://game.com")

inventario.agregar_producto(p1)
inventario.agregar_producto(p2)
inventario.agregar_producto(p3)
print("\n--- Buscar producto existente ---")
print(inventario.buscar_por_nombre("Laptop"))

print("\n--- Buscar producto inexistente ---")
print(inventario.buscar_por_nombre("Tablet"))
print("\n--- Listar todos los productos ---")
inventario.listar_todos()
print("\n--- Productos con stock bajo (menor a 5) ---")
inventario.reporte_stock_bajo(5)