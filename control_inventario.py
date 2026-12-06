# Programa para controlar el inventario

# Datos de los articulos
inventario = [
    [101, "Arroz", 10, 30],
    [102, "Aceite", 25, 20],
    [103, "Azucar", 8, 25],
    [104, "Leche", 15, 15],
    [105, "Cafe", 5, 20]
]

# Funcion para calcular cuanto hace falta
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Mostrar la informacion de los articulos
print("CONTROL DE INVENTARIO")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(
        stock_actual, stock_minimo
    )

    print("--------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad que se debe pedir:", cantidad_pedir)

print("--------------------------")
print("Proceso terminado.")