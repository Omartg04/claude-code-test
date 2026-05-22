# Análisis de Ventas con Python

Script de Python que genera datos ficticios de ventas, calcula estadísticas básicas y produce una gráfica de barras por producto.

## ¿Qué hace?

1. **Genera** un archivo `ventas.csv` con 50 filas de ventas aleatorias (fecha, producto, cantidad, precio)
2. **Calcula** estadísticas: total de ventas, promedio de precio y producto más vendido
3. **Grafica** las ventas totales por producto y guarda la imagen como `ventas_por_producto.png`

## Requisitos

- Python 3.8+
- matplotlib

```bash
pip install matplotlib
```

## Uso

```bash
python ventas.py
```

## Ejemplo de salida

```
Archivo 'ventas.csv' generado con 50 filas.

=== Estadísticas de ventas ===
Total de ventas:        $50,296.99
Promedio de precio:     $204.21
Producto más vendido:   SSD 1TB (66 unidades)

Unidades vendidas por producto:
  SSD 1TB         66 unidades
  Teclado         56 unidades
  ...

Gráfica guardada como 'ventas_por_producto.png'.
```

## Estructura del proyecto

```
claude-code-test/
├── ventas.py      # Script principal
├── README.md      # Este archivo
└── .gitignore
```
