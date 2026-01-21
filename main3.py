import os
import shutil
import webbrowser
import pandas as pd
from pathlib import Path

# Crear la carpeta salida si no existe
salida_dir = 'salida'
if not os.path.exists(salida_dir):
    os.makedirs(salida_dir)

# Cargar datos y calcular valores agregados
df = pd.read_csv('Alimentacion.csv', sep=';', decimal=',')
total_unidades_vendidas = df['VECESCOMPRA'].sum()
total_importe = df['IMPORTE'].sum()
media_unidades_por_venta = df['VECESCOMPRA'].mean()
comercial_importe_total = df.groupby('SUPERMERCADO')['IMPORTE'].sum().sort_values(ascending=False).head(1)

# Crear tabla de valores agregados
tabla_agregados = pd.DataFrame({
    'Métrica': ['Total de unidades vendidas', 'Total de importe', 'Media de unidades por venta', 'Comercial con mayor importe'],
    'Valor': [total_unidades_vendidas, f'{total_importe:.2f}', f'{media_unidades_por_venta:.2f}', f'{comercial_importe_total.index[0]} - {comercial_importe_total.values[0]:.2f}']
})

tabla_html = tabla_agregados.to_html(index=False, classes='tabla-agregados')

# Crear el contenido HTML del informe final
html_content = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Informe Final - Análisis de Ventas</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Arial', sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f4f4f4;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: white;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        
        header {
            background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
            color: white;
            padding: 40px 20px;
            text-align: center;
            border-radius: 8px 8px 0 0;
            margin-bottom: 30px;
        }
        
        header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .intro {
            background-color: #f9f9f9;
            padding: 20px;
            border-left: 4px solid #4CAF50;
            margin-bottom: 30px;
            border-radius: 4px;
        }
        
        .intro h2 {
            color: #4CAF50;
            margin-bottom: 10px;
        }
        
        .intro p {
            line-height: 1.8;
            font-size: 1.05em;
        }
        
        .graficos-section {
            margin-bottom: 40px;
        }
        
        .grafico-container {
            background-color: #f9f9f9;
            padding: 20px;
            margin-bottom: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        }
        
        .grafico-container h3 {
            color: #4CAF50;
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        
        .grafico-container img {
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 4px;
        }
        
        .grafico-container p {
            margin-top: 15px;
            color: #666;
            font-size: 0.95em;
        }
        
        .tabla-agregados {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        
        .tabla-agregados th, .tabla-agregados td {
            border: 1px solid #4CAF50;
            padding: 12px;
            text-align: left;
        }
        
        .tabla-agregados th {
            background-color: #4CAF50;
            color: white;
            font-weight: bold;
        }
        
        .tabla-agregados tr:nth-child(even) {
            background-color: #f0f0f0;
        }
        
        .tabla-agregados tr:hover {
            background-color: #e8f5e9;
        }
        
        .valores-section {
            background-color: #f9f9f9;
            padding: 20px;
            margin-bottom: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.05);
        }
        
        .valores-section h2 {
            color: #4CAF50;
            margin-bottom: 20px;
            font-size: 1.5em;
        }
        
        footer {
            background-color: #f4f4f4;
            padding: 20px;
            text-align: center;
            color: #666;
            border-top: 1px solid #ddd;
            margin-top: 40px;
            border-radius: 0 0 8px 8px;
        }
        
        @media (max-width: 768px) {
            header h1 {
                font-size: 1.8em;
            }
            
            .container {
                padding: 10px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>📊 Informe Final de Análisis de Ventas</h1>
            <p>Análisis detallado de datos de compras en supermercados</p>
        </header>
        
        <div class="intro">
            <h2>Introducción</h2>
            <p>
                Este informe presenta un análisis exhaustivo de los datos de ventas y compras en diferentes supermercados. 
                Se incluyen cálculos de valores agregados, gráficos de evolución de unidades vendidas, comparativa de importes por supermercado,
                y distribución de unidades vendidas por comercial. Los datos han sido procesados utilizando Python con la librería Pandas 
                para garantizar precisión y consistencia en los análisis.
            </p>
        </div>
        
        <div class="valores-section">
            <h2>Cálculo de Valores Agregados</h2>
            """ + tabla_html + """
        </div>
        
        <div class="graficos-section">
            <div class="grafico-container">
                <h3>Gráfico 1: Evolución de Unidades Vendidas por Supermercado</h3>
                <img src="../grafico_lineas_unidades.png" alt="Gráfico de Líneas - Unidades Vendidas">
                <p>
                    Este gráfico muestra la evolución de las unidades vendidas en cada supermercado. 
                    La línea conecta los diferentes comercios permitiendo visualizar rápidamente cuál de ellos 
                    tiene mayor volumen de ventas en términos de unidades.
                </p>
            </div>
            
            <div class="grafico-container">
                <h3>Gráfico 2: Comparativa de Importe Total por Supermercado</h3>
                <img src="../grafico_barras_importe.png" alt="Gráfico de Barras - Importe">
                <p>
                    Este gráfico de barras compara el importe total de ventas en cada supermercado. 
                    Permite identificar fácilmente cuáles son los comercios con mayor volumen de ventas en términos monetarios.
                </p>
            </div>
            
            <div class="grafico-container">
                <h3>Gráfico 3: Distribución de Unidades Vendidas por Supermercado</h3>
                <img src="../grafico_sector_unidades.png" alt="Gráfico de Sectores - Unidades">
                <p>
                    Este gráfico de sectores muestra la distribución proporcional de unidades vendidas entre los diferentes supermercados. 
                    Es útil para entender qué porcentaje del total de unidades corresponde a cada comercio.
                </p>
            </div>
        </div>
        
        <footer>
            <p>&copy; 2026 Informe de Análisis de Ventas | Generado automáticamente con Python y Pandas</p>
        </footer>
    </div>
</body>
</html>
"""

# Guardar el archivo HTML en la carpeta salida
output_file = os.path.join(salida_dir, 'informe_final.html')
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

# Copiar los gráficos a la carpeta salida
graficos = [
    'grafico_lineas_unidades.png',
    'grafico_barras_importe.png',
    'grafico_sector_unidades.png'
]

for grafico in graficos:
    if os.path.exists(grafico):
        shutil.copy(grafico, os.path.join(salida_dir, grafico))
        print(f"✓ Copiado: {grafico}")

print(f"\n✓ Informe final generado en: {output_file}")

# Abrir el navegador con el informe
webbrowser.open('file://' + os.path.realpath(output_file))

