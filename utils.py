import csv, json
from datetime import datetime

def cargar_compras(ruta):
    compras_validas = []
    try:
        archivo = open(ruta, 'r', encoding='utf-8')
        lector = csv.DictReader(archivo)
        for fila in lector:
            fecha = fila['fecha']
            try:
                datetime.strptime(fecha, '%Y-%m-%d')
            except:
                print(f"Fecha inválida: {fecha}. Fila ignorada.")
                continue
            try:
                cantidad = float(fila['cantidad'])
                if cantidad <= 0:
                    print(f"Cantidad inválida: {cantidad}. Fila ignorada.")
                    continue
            except:
                print(f"Cantidad no es número: {fila['cantidad']}. Fila ignorada.")
                continue
            try:
                precio_unitario = float(fila['precio_unitario'])
                if precio_unitario <= 0:
                    print(f"Precio inválido: {precio_unitario}. Fila ignorada.")
                    continue
            except:
                print(f"Precio no es número: {fila['precio_unitario']}. Fila ignorada.")
                continue
            compra = {
                'fecha': fecha,
                'cliente': fila['cliente'],
                'producto': fila['producto'],
                'cantidad': cantidad,
                'precio_unitario': precio_unitario
            }
            compras_validas.append(compra)
        archivo.close()
    except:
        print(f"Error al leer el archivo {ruta}")
        return []
    print(f"Se cargaron {len(compras_validas)} registros válidos.")
    return compras_validas

def estadisticas(data):
    total_ingresos = 0
    ingresos_por_producto = {}
    compras_por_cliente = {}
    for compra in data:
        ingreso = compra['cantidad'] * compra['precio_unitario']
        total_ingresos = total_ingresos + ingreso
        producto = compra['producto']
        if producto in ingresos_por_producto:
            ingresos_por_producto[producto] = ingresos_por_producto[producto] + ingreso
        else:
            ingresos_por_producto[producto] = ingreso
        cliente = compra['cliente']
        if cliente in compras_por_cliente:
            compras_por_cliente[cliente] = compras_por_cliente[cliente] + compra['cantidad']
        else:
            compras_por_cliente[cliente] = compra['cantidad']
    top_producto = ""
    mayor_ingreso = 0
    for producto in ingresos_por_producto:
        if ingresos_por_producto[producto] > mayor_ingreso:
            mayor_ingreso = ingresos_por_producto[producto]
            top_producto = producto
    if total_ingresos > 6000000:
        bono = True
    else:
        bono = False
    resultado = {
        'total_ingresos': total_ingresos,
        'top_producto_por_ingresos': top_producto,
        'compras_por_cliente': compras_por_cliente,
        'bono': bono
    }
    return resultado

def generar_reporte(resumen, ruta_salida):
    """
    Genera un reporte en formato JSON con los resultados.
    Si bono == True, añade mensaje de descuento corporativo.
    """
    reporte = {
        'fecha_reporte': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'total_ingresos': resumen['total_ingresos'],
        'top_producto_por_ingresos': resumen['top_producto_por_ingresos'],
        'compras_por_cliente': resumen['compras_por_cliente'],
        'bono_aplicable': resumen['bono']
    }
    if resumen['bono'] == True:
        reporte['mensaje_bono'] = "Umbral superado, aplicar descuento corporativo 5% en próxima compra"
    try:
        archivo = open(ruta_salida, 'w', encoding='utf-8')
        json.dump(reporte, archivo, indent=2, ensure_ascii=False)
        archivo.close()
        print(f"Reporte guardado en: {ruta_salida}")
    except:
        print("Error al guardar el reporte")

def main():
    """
    Función principal que ejecuta todo el proceso.
    """
    print("INICIANDO ANÁLISIS DE COMPRAS")
    print("=" * 40)
    
    # 1. Cargar datos
    print("Cargando datos...")
    compras = cargar_compras('data/compras.csv')
    
    if len(compras) == 0:
        print("No se pudieron cargar datos válidos.")
        return
    
    # 2. Calcular estadísticas
    print("Calculando estadísticas...")
    resumen = estadisticas(compras)
    
    # 3. Generar reporte JSON
    print("Generando reporte...")
    generar_reporte(resumen, 'reporte.json')
    
    # 4. Mostrar resumen en consola
    print("\n" + "=" * 40)
    print("RESUMEN DE ESTADÍSTICAS")
    print("=" * 40)
    
    print(f"Total de ingresos: ${resumen['total_ingresos']:,.0f}")
    print(f"Producto top: {resumen['top_producto_por_ingresos']}")
    
    print("\nCompras por cliente:")
    for cliente in resumen['compras_por_cliente']:
        cantidad = resumen['compras_por_cliente'][cliente]
        print(f"  {cliente}: {cantidad} items")

    if resumen['bono'] == True:
        print("\nBONO: SÍ - Umbral superado")
    else:
        print("\nBONO: NO - Umbral no alcanzado")
    
    print("\nProceso completado!")

if __name__ == "__main__":
    main()