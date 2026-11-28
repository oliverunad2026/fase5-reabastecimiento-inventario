
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final
# Problema 3: Reabastecimiento de inventario
# Estudiante: [Nombre del estudiante]
# Grupo: [Número del grupo]
# Código fuente: autoría propia

# Matriz con los datos de los artículos
inventario = [
    [101, "Teclado", 8, 15],
    [102, "Mouse", 20, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 5, 5],
    [105, "Memoria USB", 4, 12]
]

# Funcion para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Mostrar el informe de reabastecimiento
print("===== INFORME DE REABASTECIMIENTO =====")
print("---------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(stock_actual, stock_minimo)

    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad)
    print("---------------------------------------")