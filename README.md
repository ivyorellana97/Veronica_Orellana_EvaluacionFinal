# MoviCiudad SpA - Análisis Operacional y Predictivo

## Descripción del Proyecto
Este repositorio contiene el análisis de datos operacionales de la empresa de transporte público MoviCiudad SpA. El objetivo es transformar registros en bruto provenientes de un sistema legado en información estructurada, visualizaciones accionables y modelos predictivos para estimar tiempos de viaje y congestión.

## Estructura del Repositorio
- `data/raw/`: Contiene los datos originales extraídos del sistema legado.
- `data/processed/`: Contiene los datasets limpios y estructurados.
- `src/`: Scripts de Python modulares para cada etapa del ciclo de vida de los datos (Limpieza, Análisis, Visualización, Modelado).
- `notebooks/`: Entorno colaborativo y reproducible (Google Colab / Jupyter) que consolida el informe final.

## Tecnologías Utilizadas
- **Manipulación de datos:** Pandas, NumPy
- **Visualización:** Matplotlib, Seaborn, Plotly
- **Machine Learning:** Scikit-Learn (Random Forest)

## Instrucciones de Reproducción
1. Clonar el repositorio.
2. Instalar las dependencias usando: `pip install -r requirements.txt`
3. Ejecutar los scripts en la carpeta `src/` en orden numérico, o bien, abrir el archivo en `notebooks/` para visualizar el análisis completo paso a paso.

## Consideraciones Éticas
El tratamiento de estos datos asume la responsabilidad de documentar transparentemente la imputación de valores faltantes y el tratamiento de valores atípicos (outliers) generados por el sistema legado, para evitar sesgos en las decisiones operacionales.