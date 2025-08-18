from utils import cargar_compras, estadisticas

# Test para cargar_compras
print('--- Test cargar_compras ---')

def test_cargar_compras():
    # Crear archivo de prueba
    ruta = 'compras_test.csv'
    archivo = open(ruta, 'w', encoding='utf-8')
    archivo.write('cliente,fecha,producto,cantidad,precio_unitario\n')
    archivo.write('A,2025-07-01,laptop,1,3500000\n')
    archivo.write('B,2025-07-02,mouse,3,45000\n')
    archivo.write('C,2025-07-03,monitor,-2,780000\n') # cantidad inválida
    archivo.write('D,2025-07-04,teclado,1,0\n')      # precio inválido
    archivo.write('E,2025-07-05,teclado,abc,120000\n') # cantidad no numérica
    archivo.write('F,2025-07-06,teclado,1,120000\n')
    archivo.write('G,2025-07-07,teclado,1,120000\n')
    archivo.write('H,2025-07-08,teclado,1,120000\n')
    archivo.write('I,2025-07-32,teclado,1,120000\n') # fecha inválida
    archivo.close()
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
