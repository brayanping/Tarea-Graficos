import pandas as pd
import webbrowser
import os

# Cargar el archivo CSV con pandas
# El parámetro sep=';' indica que los datos están separados por punto y coma
# El parámetro decimal=',' indica que los números usan coma como separador decimal
df = pd.read_csv('Alimentacion.csv', sep=';', decimal=',')
# Calcular valores agregados
total_unidades_vendidas = df['VECESCOMPRA'].sum()
total_importe = df['IMPORTE'].sum()
media_unidades_por_venta = df['VECESCOMPRA'].mean()

# Encontrar el comercial con mayor importe total
comercial_importe_total = df.groupby('SUPERMERCADO')['IMPORTE'].sum().sort_values(ascending=False).head(1)
# Crear tabla de valores agregados
tabla_agregados = pd.DataFrame({
    'Métrica': ['Total de unidades vendidas', 'Total de importe', 'Media de unidades por venta', 'Comercial con mayor importe'],
    'Valor': [total_unidades_vendidas, f'{total_importe:.2f}', f'{media_unidades_por_venta:.2f}', f'{comercial_importe_total.index[0]} - {comercial_importe_total.values[0]:.2f}']
})

# Generar un reporte HTML con los datos
html_content = f"""
<html>
<head>
    <title>Reporte de Compras - Alimentación</title>
    <style>
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid black; padding: 8px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
    </style>
</head>
<body>
    <h1>Reporte de Compras </h1>
    {df.to_html(index=False)}

    <h2>Cálculo de valores agregados</h2>
    {tabla_agregados.to_html(index=False)}

    


    
</body>
</html>
"""

# Guardar el archivo HTML
with open('reporte.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✓ Reporte generado en 'reporte.html'")

# Abrir el navegador con el reporte
webbrowser.open('file://' + os.path.realpath('reporte.html'))