
# NOMBRE: ANDRES FELIPE PEREZ MONJE
# GRUPO: 213022_683
# PROGRAMA: Ingenieria de sistemas
# CODIGO FUENTE: autoría propia


inventario = [
    [101, "Teclado", 3, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 2, 5],
    [104, "Impresora", 8, 8],
    [105, "Auriculares", 1, 6]
]



def calcular_pedido(stock_actual, stock_minimo):

    # Si el stock es menor al mínimo
    if stock_actual < stock_minimo:

        
        return stock_minimo - stock_actual

    
    else:

        # devolver 0
        return 0



for articulo in inventario:

    
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    
    cantidad = calcular_pedido(stock_actual, stock_minimo)

    
    print(nombre, "-> Pedir:", cantidad)