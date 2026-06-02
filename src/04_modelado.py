"""
Módulo 04: Modelado Predictivo - MoviCiudad SpA
Este script responde a la Pregunta 5 de la evaluación.
Aplica algoritmos de Machine Learning (Random Forest) para:
1. Regresión: Estimar el tiempo de viaje (min).
2. Clasificación: Predecir si habrá congestión alta (retraso > 10 min).
Calcula métricas clave como MAE, MSE y Accuracy.
"""

import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_absolute_error, mean_squared_error, accuracy_score, confusion_matrix

def main():
    print("Iniciando entrenamiento de modelos predictivos...\n")

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    PROCESSED_DATA_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'moviciudad_limpio.xlsx')
    OUTPUT_DIR = os.path.join(BASE_DIR, 'outputs', 'figures')

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if not os.path.exists(PROCESSED_DATA_PATH):
        print(f" Error: No se encontró el dataset limpio en {PROCESSED_DATA_PATH}")
        return

    df = pd.read_excel(PROCESSED_DATA_PATH)
    print(f"Dataset cargado correctamente. Dimensiones: {df.shape}")

    variables_predictoras = ['pasajeros_reportados', 'ruta', 'turno', 'tipo_dia']
    X = df[variables_predictoras]

    X_encoded = pd.get_dummies(X, drop_first=True)
    print(f"✓ Variables codificadas (One-Hot Encoding). Columnas resultantes: {X_encoded.shape[1]}")

    print("\n--- MODELO 1: REGRESIÓN (Predicción de Tiempo de Viaje) ---")
    y_reg = df['tiempo_viaje_min']

    X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(X_encoded, y_reg, test_size=0.3, random_state=42)

    rf_reg = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_reg.fit(X_train_r, y_train_r)

    y_pred_r = rf_reg.predict(X_test_r)
    
    mae = mean_absolute_error(y_test_r, y_pred_r)
    mse = mean_squared_error(y_test_r, y_pred_r)
    
    print(f"MAE (Error Absoluto Medio): {mae:.2f} minutos")
    print(f"MSE (Error Cuadrático Medio): {mse:.2f}")
    print(f"Interpretación: En promedio, nuestras estimaciones de tiempo de viaje fallan por +/- {mae:.2f} minutos.")

    print("\n--- MODELO 2: CLASIFICACIÓN (Predicción de Congestión Alta) ---")

    df['congestion_alta'] = (df['retraso_min'] > 10).astype(int)
    y_clf = df['congestion_alta']

    X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X_encoded, y_clf, test_size=0.3, random_state=42)

    rf_clf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_clf.fit(X_train_c, y_train_c)

    y_pred_c = rf_clf.predict(X_test_c)
    
    acc = accuracy_score(y_test_c, y_pred_c)
    print(f"Accuracy (Exactitud): {acc:.2f} ({acc*100:.0f}%)")
    print(f"Interpretación: El modelo predice correctamente el nivel de congestión el {acc*100:.0f}% de las veces.")

    cm = confusion_matrix(y_test_c, y_pred_c)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False, 
                xticklabels=['Normal', 'Alta Congestión'], 
                yticklabels=['Normal', 'Alta Congestión'])
    plt.title('Matriz de Confusión - Predicción de Congestión')
    plt.xlabel('Predicción del Modelo')
    plt.ylabel('Realidad Operacional')
    
    cm_path = os.path.join(OUTPUT_DIR, '04_matriz_confusion.png')
    plt.savefig(cm_path, dpi=300, bbox_inches='tight')
    print(f"\n✓ Matriz de confusión guardada en: {cm_path}")

    print("\n Proceso de modelado finalizado con éxito.")

if __name__ == "__main__":
    main()