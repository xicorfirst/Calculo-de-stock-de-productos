# Matriz de datos

inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 12, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 7, 7],
    ["A005", "Audifonos", 2, 6]
]

# Función para calcular la cantidad a pedir

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido

# Mostrar resultados

print("LISTA DE PEDIDOS")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("---------------------------")