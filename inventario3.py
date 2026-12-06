#Curso: Fundamento de programación
#Problema 3: Control y reabastecimiento de inventario

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0
"""
    Recorre la matriz de inventario, invoca el cálculo de reabastecimiento
    y muestra el listado con los resultados.
    """

def generar_reporte_inventario(matriz_inventario):
    print("=" * 55)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)

    for articulo in matriz_inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_solicitar = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        # Matriz con formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
        # # Incluye 6 artículos (superando el mínimo de 5 exigido)

        print(
            f"Articulo: {nombre} ({codigo}) - "
            f"Cantidad a pedir: {cantidad_solicitar} unidades"
        )

    print("=" * 55)


def main():
    inventario = [
        ["ART-01", "Teclado Mecanico", 4, 15],
        ["ART-02", "Mouse Inalambrico", 20, 10],
        ["ART-03", "Monitor LED 24 Pulgadas", 8, 5],
        ["ART-04", "Cable HDMI 2 Metros", 5, 25],
        ["ART-05", "Memoria USB 64GB", 30, 12],
        ["ART-06", "Diadema con Microfono", 2, 10],
    ]

    generar_reporte_inventario(inventario)


if __name__ == "__main__":
    main()
