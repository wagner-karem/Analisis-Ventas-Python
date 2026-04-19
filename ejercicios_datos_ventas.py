# Tarea: Ejercicios Listas, Tuplas y diccionarios (Core)
# Estudiante: Karem

# 1. Carga de Datos
ventas = [
    {"fecha": "2024-01-01", "producto": "Anillo de Oro", "cantidad": 2, "precio": 150.0},
    {"fecha": "2024-01-01", "producto": "Collar de Plata", "cantidad": 5, "precio": 80.0},
    {"fecha": "2024-01-02", "producto": "Anillo de Oro", "cantidad": 1, "precio": 160.0},
    {"fecha": "2024-01-02", "producto": "Pulsera de Cuarzo", "cantidad": 3, "precio": 45.0},
    {"fecha": "2024-01-03", "producto": "Collar de Plata", "cantidad": 2, "precio": 85.0}
]

# 2. Cálculo de Ingresos Totales
ingresos_totales_globales = 0
for venta in ventas:
    ingresos_totales_globales += venta["cantidad"] * venta["precio"]

# 3. Análisis del Producto Más Vendido
ventas_por_producto = {}
for venta in ventas:
    prod = venta["producto"]
    cant = venta["cantidad"]
    if prod not in ventas_por_producto:
        ventas_por_producto[prod] = 0
    ventas_por_producto[prod] += cant

# Identificar el más vendido
producto_mas_vendido = ""
max_cantidad = 0
for prod, cant in ventas_por_producto.items():
    if cant > max_cantidad:
        max_cantidad = cant
        producto_mas_vendido = prod

# 4. Promedio de Precio por Producto (Usando Tuplas)
precios_por_producto = {}
for venta in ventas:
    prod = venta["producto"]
    ingreso_venta = venta["cantidad"] * venta["precio"]
    cant = venta["cantidad"]
    
    if prod not in precios_por_producto:
        precios_por_producto[prod] = (0, 0) # (suma_precios, cantidad_total)
    
    suma_actual, cant_actual = precios_por_producto[prod]
    precios_por_producto[prod] = (suma_actual + ingreso_venta, cant_actual + cant)

# 5. Ventas por Día
ingresos_por_dia = {}
for venta in ventas:
    fecha = venta["fecha"]
    ingreso_venta = venta["cantidad"] * venta["precio"]
    if fecha not in ingresos_por_dia:
        ingresos_por_dia[fecha] = 0
    ingresos_por_dia[fecha] += ingreso_venta

# 6. Representación de Datos (Diccionario Anidado)
resumen_ventas = {}
for prod, datos in precios_por_producto.items():
    suma_ingresos, total_cant = datos
    resumen_ventas[prod] = {
        "cantidad_total": total_cant,
        "ingresos_totales": suma_ingresos,
        "precio_promedio": suma_ingresos / total_cant
    }

# --- IMPRESIÓN DE RESULTADOS PARA LA ENTREGA ---
print("--- RESULTADOS DEL ANÁLISIS ---")
print(f"1. Ingresos Totales Generados: ${ingresos_totales_globales}")
print(f"2. Producto más vendido: {producto_mas_vendido} ({max_cantidad} unidades)")

print("\n3. Precio promedio por producto:")
for prod, datos in resumen_ventas.items():
    print(f"   - {prod}: ${datos['precio_promedio']:.2f}")

print("\n4. Ingresos totales por día:")
for fecha, monto in ingresos_por_dia.items():
    print(f"   - {fecha}: ${monto}")

print("\n5. Resumen de ventas (Diccionario Anidado):")
import pprint # Para que el diccionario se vea ordenado
pprint.pprint(resumen_ventas)