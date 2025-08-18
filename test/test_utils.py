import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils import cargar_compras, estadisticas

# Test para cargar_compras
print('--- Test cargar_compras ---')

def test_cargar_compras():
    # Usar archivo existente en data/
    ruta = 'data/compras_test.csv'
    compras = cargar_compras(ruta)
    print('Registros válidos:', len(compras))
    for compra in compras:
        print(compra)

test_cargar_compras()

# Test para estadisticas
print('\n--- Test estadisticas ---')

def test_estadisticas():
    data = [
        {'fecha': '2025-07-01', 'cliente': 'A', 'producto': 'laptop', 'cantidad': 1, 'precio_unitario': 3500000},
        {'fecha': '2025-07-02', 'cliente': 'B', 'producto': 'mouse', 'cantidad': 3, 'precio_unitario': 45000},
        {'fecha': '2025-07-06', 'cliente': 'F', 'producto': 'teclado', 'cantidad': 1, 'precio_unitario': 120000},
        {'fecha': '2025-07-07', 'cliente': 'G', 'producto': 'teclado', 'cantidad': 1, 'precio_unitario': 120000},
        {'fecha': '2025-07-08', 'cliente': 'H', 'producto': 'teclado', 'cantidad': 1, 'precio_unitario': 120000}
    ]
    resumen = estadisticas(data)
    print('Total ingresos:', resumen['total_ingresos'])
    print('Top producto:', resumen['top_producto_por_ingresos'])
    print('Compras por cliente:', resumen['compras_por_cliente'])
    print('Bono:', resumen['bono'])

test_estadisticas()
