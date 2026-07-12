"""
Nombre del estudiante: Eddie Rene Reyes Arias
Grupo: 213022_99
Programa: Ingeniería de Sistemas
Código fuente: autoría propia
Problema: 3 - Auditoría de inventario
"""

# Matriz con datos de artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    [101, "Arroz", 50, 80],
    [102, "Frijoles", 30, 40],
    [103, "Aceite", 15, 20],
    [104, "Azúcar", 5, 25],
    [105, "Café", 60, 50],
    [106, "Leche", 10, 15]
]

def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad a pedir para un artículo.
    Si el stock actual es menor al mínimo, pide la diferencia.
    Si es suficiente, pide cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("=" * 50)
print("  AUDITORÍA DE INVENTARIO")
print("  Lista de pedidos sugeridos")
print("=" * 50)

hay_pedidos = False

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    if cantidad_pedir > 0:
        print(f"-> {nombre} (Código: {codigo}): Pedir {cantidad_pedir} unidades")
        hay_pedidos = True
    else:
        print(f"   {nombre}: Stock suficiente (no requiere pedido)")

if not hay_pedidos:
    print("\nTodos los artículos tienen stock suficiente.")

print("=" * 50)