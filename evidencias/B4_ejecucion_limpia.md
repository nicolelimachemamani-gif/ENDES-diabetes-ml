# B4. Registro de ejecución en entorno limpio

## Qué se hizo

1. En una carpeta nueva (`limpio/`) se clonó el repositorio en el commit
   `70b064e81ce93706f8415bf99f792c356f25e2a4` ("Código reproducible: preparación, análisis, modelado y figuras").
2. Se creó un entorno virtual vacío con Python 3.13.18 (`python3 -m venv .venv`) y se instaló `requirements.txt`.
   Versiones que quedaron instaladas: numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, scikit-learn 1.10.0,
   imbalanced-learn 0.14.2, xgboost 3.5.0, lightgbm 4.7.0, catboost 1.2.10, shap 0.54.1, statsmodels 0.15.0,
   matplotlib 3.11.2. Después se fijaron estas versiones en `requirements.txt`.
3. Se ejecutó un solo comando: `bash run_all.sh > ejecucion.log 2>&1`. La semilla es 42 en todos los scripts
   (`src/comun.py`, `SEED = 42`).

| Dato | Valor |
|---|---|
| Equipo | Linux de 2 núcleos, sin GPU |
| Inicio | 22/12/2026 10:04:11 (UTC-5) |
| Fin | 22/12/2026 10:21:51 (UTC-5), unos 17 min 40 s |
| Código de salida | 0 (sin errores ni advertencias en el registro) |
| Huella de los datos crudos | SHA-256 `f566d843…a93a076`, igual a `B3_hashes_crudos.txt` (los crudos no se modificaron) |

## Qué corrió

| Paso | Script | Salida | Tiempo aprox. |
|---|---|---|---|
| 1 | `src/B5_preparar_analizar.py` | `datos/procesados/` (datos tidy y bitácora), `resultados/B5_resultados.csv`, `resultados/B5_sensibilidad.csv` | 2 min |
| 2 | `src/modelado.py` | `resultados/A_` a `G_` (hiperparámetros, desbalance, comparación, prueba, SHAP, base vs ampliado, umbrales) | 16 min |
| 3 | `src/B6_generar_figuras.py` | `figuras/B6_fig1.png`, `figuras/B6_fig2.png` | 5 s |

Los números de la ejecución limpia son los que se usan en todas las evidencias (B4 a B9).

## Qué falló y cómo se resolvió

| Problema | Cuándo | Solución |
|---|---|---|
| El script `modelado.py` usaba las rutas de Google Drive del cuaderno de Colab | Al pasar el código del cuaderno al repositorio, antes del commit | Rutas relativas a la raíz del repositorio (`datos/procesados/`, `resultados/`) |
| A `modelado.py` le faltaba la etapa G (umbrales para una sensibilidad fijada), que solo estaba en el cuaderno 2 | Al revisar el script contra el cuaderno, antes del commit | Se copió la etapa G del cuaderno al script |
| En la ejecución limpia, las leyendas de las figuras tapaban datos y el texto de la fuente | Al revisar las figuras después de la corrida | Se movieron las leyendas debajo de los ejes (commits `4dac90c`, `504bb2c` y `717aeab`, que solo cambian `src/B6_generar_figuras.py`). Se volvió a correr solo ese script; los resultados numéricos no cambian |

## Declaración

Esta ejecución la hizo el asistente de IA (ver `B8_declaracion_IA.md`) en un entorno Linux en la nube.
PENDIENTE: la estudiante debe repetirla en su computadora durante el examen (los mismos tres pasos), anotar aquí
su hora de inicio y fin, y confirmar que obtiene los mismos valores de `B4_resultados_brutos.csv`.
