# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: Sebastián David Díaz Delgado
# Problema 3: Reabastecimiento de inventario


# Función para calcular la cantidad a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Matriz de inventario
inventario = [
    ["A001", "Teclado", 5, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Audífonos", 10, 10],
    ["A005", "Cámara web", 2, 12]
]


# Encabezado del informe
print("=" * 50)
print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
print("=" * 50)


# Recorrido de la matriz
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamado a la función
    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Mostrar los resultados
    print(f"Artículo: {nombre}")
    print(f"Cantidad a solicitar: {cantidad} unidades")
    print("-" * 50)

print("Fin del informe.")