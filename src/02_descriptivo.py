"""
Módulo 02: Estadística Descriptiva y Outliers - MoviCiudad SpA
Este script responde a la Pregunta 3 de la evaluación.
Se encarga de cargar los datos limpios, calcular estadísticas 
descriptivas, matrices de correlación y generar gráficos de 
cajas (boxplots) para la detección de valores atípicos.
"""

import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    print("Iniciando análisis descriptivo y detección de outliers...\n")

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    PROCESSED_DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'moviciudad_limpio.xlsx')
    OUTPUT_DIR = os.path.join(BASE_DIR, 'outputs', 'figures')

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if not os.path.exists(PROCESSED_DATA_PATH):
        print(f"❌ Error: No se encontró el archivo limpio en {PROCESSED_DATA_PATH}")
        print("Por favor, ejecuta primero el script '01_limpieza.py'")
        return

    df = pd.read_excel(PROCESSED_DATA_PATH)
    
    print("--- ESTADÍSTICAS DESCRIPTIVAS ---")
    variables_numericas = ['tiempo_viaje_min', 'retraso_min', 'pasajeros_reportados']
    descriptiva = df[variables_numericas].describe().round(2)
    print(descriptiva)
    print("\n")

    print("--- MATRIZ DE CORRELACIÓN ---")
    correlacion = df[variables_numericas].corr().round(3)
    print(correlacion)
    print("\nInterpretación rápida:")
    print("- La correlación entre tiempo de viaje y retraso es casi nula, indicando que viajes largos no necesariamente significan viajes atrasados.")
    print("- La cantidad de pasajeros tampoco muestra una relación lineal fuerte con los retrasos.")

    print("\nGenerando gráficos de detección de outliers...")
    
    sns.set_theme(style="whitegrid")
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('Detección de Valores Atípicos (Outliers) - Operación MoviCiudad', fontsize=14, fontweight='bold')

    sns.boxplot(y=df['tiempo_viaje_min'], ax=axes[0], color='skyblue')
    axes[0].set_title('Tiempo de Viaje (min)')
    axes[0].set_ylabel('Minutos')

    sns.boxplot(y=df['retraso_min'], ax=axes[1], color='salmon')
    axes[1].set_title('Retraso (min)')
    axes[1].set_ylabel('Minutos')

    sns.boxplot(y=df['pasajeros_reportados'], ax=axes[2], color='lightgreen')
    axes[2].set_title('Pasajeros Reportados')
    axes[2].set_ylabel('Cantidad')

    plt.tight_layout()

    outliers_img_path = os.path.join(OUTPUT_DIR, '01_outliers_boxplot.png')
    plt.savefig(outliers_img_path, dpi=300) 
    
    print(f"\n Proceso exitoso. Gráfico de outliers guardado en: {outliers_img_path}")

if __name__ == "__main__":
    main()