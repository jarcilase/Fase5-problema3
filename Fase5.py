# Nombre del Estudiante: Jonathan Arcila Serna
# Grupo: 213022_124
# Programa: Ingenieria de Sistemas
# Materia: Fundamentos de Programacion
# Codigo Fuente: Autoria Propia
# Descripcion: Fase5 Herramienta de inventarios

# Matriz de articulos: [Código, Nombre, Stock Actual, Stock Minimo Requerido]
inventario = [
    ["A001", "Teclado Mecanico", 8, 10],
    ["A002", "Mouse Optico", 15, 12],
    ["A003", "Monitor 24 pulgadas", 3, 5],
    ["A004", "Disco SSD 512GB", 0, 6],
    ["A005", "Router WiFi", 7, 7]
    ]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Programa principal
i = 0
while i < len(inventario):
    codigo = inventario[i][0]
    nombre = inventario[i][1]
    stock_actual = inventario[i][2]
    stock_minimo = inventario[i][3]

    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("stock actual:", stock_actual)
    print("Stock minimo requerido:", stock_minimo)
    print("cantidad a pedir:", cantidad_pedir)
    print("-------------------------------")

    i += 1

    
