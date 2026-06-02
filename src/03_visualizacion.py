"""
Módulo 03: Visualización de Datos y Dashboards - MoviCiudad SpA
Este script responde a la Pregunta 4 de la evaluación.
Genera visualizaciones estáticas (Seaborn) e interactivas (Plotly)
aplicando principios de claridad visual. Finalmente, exporta un 
dataset agregado para el área de operaciones.
"""

import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

def main():
    print("Iniciando generación de Dashboards...\n")

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    PROCESSED_DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'moviciudad_limpio.xlsx')
    OUTPUT_DIR = os.path.join(BASE_DIR, 'outputs', 'figures')
    EXPORT_DIR = os.path.join(BASE_DIR, 'data', 'processed')

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if not os.path.exists(PROCESSED_DATA_PATH):
        print(f" Error: No se encontró el archivo {PROCESSED_DATA_PATH}")
        return

    df = pd.read_excel(PROCESSED_DATA_PATH)
    
    print("Generando Dashboard Estático (Seaborn)...")
    sns.set_theme(style="whitegrid")
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    fig.suptitle('Dashboard Operacional - MoviCiudad SpA', fontsize=16, fontweight='bold')

    sns.scatterplot(data=df, x='tiempo_viaje_min', y='retraso_min', hue='turno', 
                    alpha=0.7, palette='viridis', ax=axes[0])
    axes[0].set_title('Tiempo de Viaje vs Retraso por Turno')
    axes[0].set_xlabel('Tiempo de Viaje (Minutos)')
    axes[0].set_ylabel('Retraso (Minutos)')

    pasajeros_ruta = df.groupby('ruta')['pasajeros_reportados'].mean().sort_values(ascending=False).reset_index()
    sns.barplot(data=pasajeros_ruta, x='ruta', y='pasajeros_reportados', palette='magma', ax=axes[1])
    axes[1].set_title('Promedio de Pasajeros por Ruta')
    axes[1].set_xlabel('Rutas')
    axes[1].set_ylabel('Promedio de Pasajeros')
    
    plt.tight_layout()
    
    dashboard_static_path = os.path.join(OUTPUT_DIR, '02_dashboard_estatico.png')
    plt.savefig(dashboard_static_path, dpi=300)
    print(f"✓ Dashboard estático guardado en: {dashboard_static_path}")

    print("Generando Dashboard Interactivo (Plotly)...")
    
    fig_plotly = px.scatter(df, x='tiempo_viaje_min', y='retraso_min', color='ruta',
                            hover_data=['turno', 'pasajeros_reportados', 'tipo_dia'],
                            title='Análisis Interactivo: Tiempos vs Retrasos en Rutas de MoviCiudad',
                            labels={'tiempo_viaje_min': 'Tiempo de Viaje (min)', 
                                    'retraso_min': 'Retraso (min)', 
                                    'ruta': 'Ruta Asignada'})
    
    dashboard_interactive_path = os.path.join(OUTPUT_DIR, '03_dashboard_interactivo.html')
    fig_plotly.write_html(dashboard_interactive_path)
    print(f"✓ Dashboard interactivo guardado en: {dashboard_interactive_path}")

    print("\nGenerando dataset agregado para el área de operaciones...")
    df_resumen = df.groupby(['ruta', 'turno']).agg({
        'tiempo_viaje_min': 'mean',
        'retraso_min': 'mean',
        'pasajeros_reportados': 'sum',
        'id_formulario': 'count' 
    }).rename(columns={'id_formulario': 'cantidad_viajes'}).reset_index()

    df_resumen = df_resumen.round(2)

    resumen_path = os.path.join(EXPORT_DIR, 'moviciudad_resumen_operacional.xlsx')
    df_resumen.to_excel(resumen_path, index=False)
    print(f"✅ Resumen exportado con éxito a: {resumen_path}")

if __name__ == "__main__":
    main()