#Samuel Andres Mendoza Arias
#525
#Fundamentos de programacion 213022_525
#Codigo fuente: autoria propia

#Inicializar la matriz: Codigo, nombre, stock actual (inicializado en 0), stock minimo
inventario = [
    [1001 , "teclado" , 0 , 4],
    [1011 , "mouse" , 0 , 5],
    [2011 , "monitor" , 0 , 3],
    [4322 , "audifonos" , 0 , 6], 
    [1201 , "camara" , 0 , 20]
]

#creamos la funcion que determina la cantidad de articulos que deben solicitarse, en este caso se comparan dos variables cuales quiera, es como un precalculo para cuando se tengan los datos
def calcular_reabastecimiento (stock_actual , stock_minimo):
    #si el estock actual es menor al minimo, necesitamos saber exactamente cuantos nos hacen falta para tener el minimo
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    #de lo contrario no hace falta pedir
    else:
        return 0

#se ingresan las existencias
for articulo in inventario:
    articulo[2] = int(input(f"Ingrese las existencias {articulo[1]} "))

#se calcula e imprimen las cantidades faltantes
for articulo in inventario:
    #se calculan las cantidades con la funcion que habiamos definido, para ello ingresamos con que valores o pociciones debe trabajar
    cantidad_pedir = calcular_reabastecimiento (articulo[2] , articulo[3])

    #se imprimen las cantidades, donde cantidad pedir solo devuelve el resultado de la funcion
    print(f"Se necesitan pedir {cantidad_pedir} cantidades de {articulo[1]}, perteneciente al codigo {articulo[0]}")