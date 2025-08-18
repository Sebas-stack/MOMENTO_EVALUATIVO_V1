import json
from datetime import datetime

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
