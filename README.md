# Modelos de Machine Learning para la predicción de diabetes reportada en mujeres adultas del Perú

Trabajo de investigación (SIS233, Ingeniería de Sistemas, Universidad Nacional del Altiplano, Puno).
Autora: Garen Nicole Limache Mamani.

## Objetivo

Determinar el modelo de aprendizaje automático con mejor capacidad predictiva para la diabetes reportada en
mujeres adultas del Perú, usando la Encuesta Demográfica y de Salud Familiar (ENDES) 2021-2025.

- **OE1.** Preprocesar e integrar los datos de salud, antropométricos, sociodemográficos y geográficos.
- **OE2.** Entrenar y evaluar regresión logística, Random Forest, XGBoost, LightGBM y CatBoost.
- **OE3.** Analizar la contribución de los predictores con SHAP y el aporte de las variables geográficas.

## Estructura

```
datos/crudos/        base integrada de la ENDES (SOLO LECTURA; ver datos/crudos/LEEME.md)
datos/procesados/    se genera: datos_procesados.csv y bitacora.csv
src/comun.py         partición 80/20 (semilla 42), conjuntos de variables y pipelines sin fuga de información
src/B5_preparar_analizar.py  preparación tidy + análisis principal con IC y tamaño del efecto + sensibilidad
src/modelado.py      modelado completo: hiperparámetros, desbalance, comparación, prueba, SHAP, base vs ampliado, umbrales
src/B6_generar_figuras.py    figuras de resultados
notebooks/           los tres cuadernos de Google Colab (procesamiento, modelado, gráficos)
evidencias/          archivos de evidencia del examen final (B1 a B9)
resultados/, figuras/  se generan
```

## Cómo ejecutar en un entorno limpio

```bash
git clone <URL-del-repositorio> ENDES-diabetes-ml
cd ENDES-diabetes-ml
python3 -m venv .venv && source .venv/bin/activate      # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
bash run_all.sh                                          # o los tres comandos de run_all.sh, en orden
```

`run_all.sh` regenera `datos/procesados/`, `resultados/` y `figuras/` desde `datos/crudos/`. Tarda unos 20 a 25
minutos en una computadora de 2 núcleos (la mayor parte es `src/modelado.py`). La semilla aleatoria es 42 en todo
el proyecto, así que los resultados se repiten.

## Licencia

Código: MIT (ver `LICENSE`). Datos procesados: CC BY 4.0. Microdatos originales: INEI, de acceso público.
