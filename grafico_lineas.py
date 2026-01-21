import pandas as pd
import matplotlib.pyplot as plt

# Cargar el archivo CSV
df = pd.read_csv('Alimentacion.csv', sep=';', decimal=',')

# Agrupar por supermercado y sumar unidades vendidas
unidades_por_supermercado = df.groupby('SUPERMERCADO')['VECESCOMPRA'].sum().sort_values(ascending=False)

# Crear gráfico de líneas
plt.figure(figsize=(10, 6))
plt.plot(unidades_por_supermercado.index, unidades_por_supermercado.values, marker='o', linestyle='-', linewidth=2, markersize=8, color='#4CAF50')

plt.title('Evolución de unidades vendidas por supermercado', fontsize=14, fontweight='bold')
plt.xlabel('Supermercado', fontsize=12)
plt.ylabel('Unidades Vendidas', fontsize=12)
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()

# Guardar la figura
ruta_grafico = 'grafico_lineas_unidades.png'
plt.savefig(ruta_grafico, dpi=300)
print(f'✓ Gráfico guardado en {ruta_grafico}')
plt.close()
