import csv
import random
from datetime import date, timedelta
import matplotlib.pyplot as plt

# Productos ficticios con rango de precios (nombre, precio_min, precio_max)
PRODUCTOS = [
    ("Laptop",      800.0, 1500.0),
    ("Monitor",     150.0,  400.0),
    ("Teclado",      20.0,   80.0),
    ("Mouse",        10.0,   50.0),
    ("Auriculares",  30.0,  150.0),
    ("Webcam",       40.0,  120.0),
    ("USB Hub",      15.0,   60.0),
    ("SSD 1TB",      60.0,  130.0),
]

ARCHIVO_CSV = "ventas.csv"


# ──────────────────────────────────────────────
# PARTE 1: Generar el CSV con datos ficticios
# ──────────────────────────────────────────────

def generar_csv(num_filas=50):
    """Crea el archivo ventas.csv con datos de ventas aleatorios."""

    fecha_inicio = date(2024, 1, 1)
    fecha_fin    = date(2024, 12, 31)

    with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        # Escribir encabezados
        escritor.writerow(["fecha", "producto", "cantidad", "precio_unitario"])

        for _ in range(num_filas):
            # Elegir un producto al azar
            nombre, precio_min, precio_max = random.choice(PRODUCTOS)

            # Generar fecha aleatoria dentro del año 2024
            dias_totales = (fecha_fin - fecha_inicio).days
            fecha = fecha_inicio + timedelta(days=random.randint(0, dias_totales))

            cantidad = random.randint(1, 10)
            precio   = round(random.uniform(precio_min, precio_max), 2)

            escritor.writerow([fecha, nombre, cantidad, precio])

    print(f"Archivo '{ARCHIVO_CSV}' generado con {num_filas} filas.\n")


# ──────────────────────────────────────────────
# PARTE 2: Leer el CSV y mostrar estadísticas
# ──────────────────────────────────────────────

def mostrar_estadisticas():
    """Lee ventas.csv y calcula estadísticas básicas."""

    total_ventas        = 0.0
    suma_precios        = 0.0
    num_filas           = 0
    unidades_por_producto = {}  # { nombre_producto: total_unidades }
    ventas_por_producto   = {}  # { nombre_producto: total_en_dinero }

    with open(ARCHIVO_CSV, newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)  # Lee cada fila como un diccionario

        for fila in lector:
            cantidad = int(fila["cantidad"])
            precio   = float(fila["precio_unitario"])
            producto = fila["producto"]

            subtotal = cantidad * precio

            # Acumular ventas totales (cantidad × precio)
            total_ventas += subtotal

            # Acumular precios para calcular promedio
            suma_precios += precio
            num_filas    += 1

            # Contar unidades y dinero vendido por producto
            if producto not in unidades_por_producto:
                unidades_por_producto[producto] = 0
                ventas_por_producto[producto]   = 0.0
            unidades_por_producto[producto] += cantidad
            ventas_por_producto[producto]   += subtotal

    # Calcular promedio de precio
    promedio_precio = suma_precios / num_filas

    # Encontrar el producto más vendido (el de mayor cantidad total)
    producto_top = max(unidades_por_producto, key=lambda p: unidades_por_producto[p])

    # Mostrar resultados
    print("=== Estadísticas de ventas ===")
    print(f"Total de ventas:        ${total_ventas:,.2f}")
    print(f"Promedio de precio:     ${promedio_precio:.2f}")
    print(f"Producto más vendido:   {producto_top} ({unidades_por_producto[producto_top]} unidades)")
    print()
    print("Unidades vendidas por producto:")
    for nombre, unidades in sorted(unidades_por_producto.items(), key=lambda x: x[1], reverse=True):
        print(f"  {nombre:<15} {unidades} unidades")

    # Generar la gráfica de barras
    graficar_ventas(ventas_por_producto)


# ──────────────────────────────────────────────
# PARTE 3: Gráfica de barras con matplotlib
# ──────────────────────────────────────────────

def graficar_ventas(ventas_por_producto):
    """Muestra una gráfica de barras con las ventas totales por producto."""

    # Ordenar de mayor a menor para que la gráfica sea más legible
    productos_ordenados = sorted(ventas_por_producto.items(), key=lambda x: x[1], reverse=True)
    nombres  = [p[0] for p in productos_ordenados]  # Eje X: nombres de productos
    ingresos = [p[1] for p in productos_ordenados]  # Eje Y: total en dinero

    fig, ax = plt.subplots(figsize=(10, 6))

    barras = ax.bar(nombres, ingresos, color="steelblue", edgecolor="white")

    # Mostrar el valor encima de cada barra
    for barra in barras:
        altura = barra.get_height()
        ax.text(
            barra.get_x() + barra.get_width() / 2,  # posición X (centro de la barra)
            altura + 50,                              # posición Y (un poco arriba de la barra)
            f"${altura:,.0f}",                        # texto formateado como dinero
            ha="center", va="bottom", fontsize=9
        )

    ax.set_title("Ventas totales por producto (2024)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Producto")
    ax.set_ylabel("Ventas totales ($)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.xticks(rotation=15)
    plt.tight_layout()

    archivo_grafica = "ventas_por_producto.png"
    plt.savefig(archivo_grafica, dpi=150)
    print(f"\nGráfica guardada como '{archivo_grafica}'.")
    plt.show()


# ──────────────────────────────────────────────
# Punto de entrada del programa
# ──────────────────────────────────────────────

if __name__ == "__main__":
    generar_csv()
    mostrar_estadisticas()
    # La gráfica se genera automáticamente al final de mostrar_estadisticas()
