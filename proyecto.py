# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Control y reabastecimiento de inventario


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta de unidades a solicitar según el stock actual
    y el stock mínimo requerido.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def generar_reporte_inventario(matriz_inventario):
    """
    Recorre la matriz de inventario, invoca el cálculo de reabastecimiento
    y muestra el listado con los resultados.
    """
    print("=" * 55)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_solicitar = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"Artículo: {nombre} ({codigo}) -> Cantidad a pedir: {cantidad_solicitar} unidades")

    print("=" * 55)


def main():
    # Matriz con formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado Mecánico", 4, 15],
        ["ART-02", "Mouse Inalámbrico", 20, 10],
        ["ART-03", "Monitor 24 Pulgadas", 8, 8],
        ["ART-04", "Cable HDMI 2m", 5, 25],
        ["ART-05", "Memoria USB 64GB", 30, 12],
        ["ART-06", "Diadema con Micrófono", 2, 10]
    ]

    generar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()