"""
Módulo 01: Extracción y Limpieza de Datos - MoviCiudad SpA
Este script responde a la Pregunta 2 de la evaluación.
Se encarga de cargar el CSV legado, depurar inconsistencias, 
imputar valores nulos y exportar una versión estructurada y limpia.
"""

import pandas as pd
import os

def main():
    print("Iniciando proceso de limpieza de datos...")

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    RAW_DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'moviciudad_operaciones_bruto_SET_A.csv')
    PROCESSED_DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'moviciudad_limpio.xlsx')

    if not os.path.exists(RAW_DATA_PATH):
        RAW_DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'moviciudad_operaciones_bruto_SET_A (1).csv')
        if not os.path.exists(RAW_DATA_PATH):
            print(f"Error: No se encontró el archivo CSV en {RAW_DATA_PATH}")
            print("Por favor, asegúrate de colocar el CSV en la carpeta data/raw/")
            return

    df = pd.read_csv(RAW_DATA_PATH)
    print(f" Datos cargados: {df.shape[0]} filas y {df.shape[1]} columnas.")

    duplicados_previos = df.duplicated().sum()
    df_clean = df.drop_duplicates().copy()
    print(f" Se eliminaron {duplicados_previos} registros duplicados.")

    df_clean['fecha_registro'] = pd.to_datetime(df_clean['fecha_registro'], errors='coerce')
    df_clean['tiempo_viaje_min'] = pd.to_numeric(df_clean['tiempo_viaje_min'], errors='coerce')
    df_clean['retraso_min'] = pd.to_numeric(df_clean['retraso_min'], errors='coerce')

    mediana_tiempo = df_clean['tiempo_viaje_min'].median()
    mediana_retraso = df_clean['retraso_min'].median()
    mediana_pasajeros = df_clean['pasajeros_reportados'].median()

    df_clean['tiempo_viaje_min'] = df_clean['tiempo_viaje_min'].fillna(mediana_tiempo)
    df_clean['retraso_min'] = df_clean['retraso_min'].fillna(mediana_retraso)
    df_clean['pasajeros_reportados'] = df_clean['pasajeros_reportados'].fillna(mediana_pasajeros)

    moda_turno = df_clean['turno'].mode()[0]
    df_clean['turno'] = df_clean['turno'].fillna(moda_turno)

    nulos_fecha = df_clean['fecha_registro'].isnull().sum()
    df_clean.dropna(subset=['fecha_registro'], inplace=True)
    print(f"✓ Se eliminaron {nulos_fecha} registros sin fecha válida.")

    df_clean.to_excel(PROCESSED_DATA_PATH, index=False)
    print(f"\n✅ Proceso exitoso. Dataset limpio exportado a: {PROCESSED_DATA_PATH}")
    print(f"Dimensión final del dataset: {df_clean.shape[0]} filas.")

if __name__ == "__main__":
    main()