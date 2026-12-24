# B4. Registro de ejecución en entorno limpio

## Qué se hizo

1. En una carpeta nueva (`limpio3/`) se clonó el repositorio en el commit
   `55f46faba6573362b213ad589f5c0b3c1cf30fbd` ("Crudos del INEI: ficha de recolección, README, FAIR y bitácora completa
   desde los zips"). El clon trae solo lo que está en git: código y los 15 zips originales del INEI en `datos/crudos/`.
   No trae ninguna base intermedia, dato procesado, resultado ni figura.
2. Se creó un entorno virtual vacío con Python 3.13.18 (`python3 -m venv .venv`) y se instaló `requirements.txt`
   (versiones fijadas: numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, scikit-learn 1.10.0, imbalanced-learn 0.14.2,
   xgboost 3.5.0, lightgbm 4.7.0, catboost 1.2.10, shap 0.54.1, statsmodels 0.15.0, matplotlib 3.11.2).
3. Se ejecutó un solo comando: `bash run_all.sh > ejecucion.log 2>&1`. La semilla es 42 en todos los scripts
   (`src/comun.py`, `SEED = 42`).

| Dato | Valor |
|---|---|
| Equipo | Linux de 2 núcleos, sin GPU |
| Inicio | 22/12/2026 15:36:56 (UTC-5) |
| Fin | 22/12/2026 15:51:07 (UTC-5), unos 14 min 11 s |
| Código de salida | 0 (sin errores ni advertencias en el registro) |
| Datos crudos | Los SHA-256 de los 15 zips coinciden con `B3_hashes_crudos.txt` antes y después de la corrida (no se modificaron) |

## Qué corrió

| Paso | Script | Salida | Tiempo aprox. |
|---|---|---|---|
| 1 | `src/A_integrar_crudos.py` | `datos/intermedios/base_2021_2025.csv` (86 409 × 17), bitácora y anomalías de la integración | 20 s |
| 2 | `src/B5_preparar_analizar.py` | `datos/procesados/` (datos tidy y bitácora completa), `resultados/B5_resultados.csv`, `resultados/B5_sensibilidad.csv` | 1 min |
| 3 | `src/modelado.py` | `resultados/A_` a `G_` (hiperparámetros, desbalance, comparación, prueba, SHAP, base vs ampliado, umbrales) | 13 min |
| 4 | `src/B6_generar_figuras.py` | `figuras/B6_fig1.png`, `figuras/B6_fig2.png` | 5 s |

Todas las cifras de B4 a B9 salen de esta ejecución (`B4_resultados_brutos.csv`).

## Comprobación contra la base usada antes en la tesis

La base integrada que genera el paso 1 desde los zips del INEI se comparó con la base que se usó en la tesis
(`base_2021_2025.csv`, SHA-256 `f566d843…a93a076`):

- Mismas 86 409 mujeres, en el mismo orden, con el mismo hogar y año.
- 0 diferencias en las 15 variables (diabetes, edad, IMC, hipertensión, tabaco, alcohol, educación, riqueza, área,
  región natural, departamento, altitud, factor, conglomerado y estrato).
- El IMC difiere como máximo en 4 × 10⁻¹⁵ porque la versión actual de pandas escribe un decimal más. Por eso, al
  redondear el IMC a 2 decimales, 2 mujeres de 86 409 que caían justo en la mitad (…,375) quedan con 0,01 menos.

Efecto en los resultados frente a la corrida anterior hecha con esa base: el PR-AUC, sus intervalos y las pruebas
cambian en la quinta cifra decimal o después (máximo 0,00006); el estadístico t de CatBoost pasa de 5,95 a 5,98. Lo único que se mueve de forma visible es el umbral
de decisión elegido para CatBoost en el conjunto de prueba (0,790 → 0,765), que no se usa en ninguna conclusión. La
conclusión principal no cambia: XGBoost − RL = 0,0235 (IC 95 %: 0,0117 a 0,0354; p = 0,0015).

## Qué falló y cómo se resolvió

| Problema | Cuándo | Solución |
|---|---|---|
| El script de modelado usaba las rutas de Google Drive del cuaderno de Colab | Al pasar el código al repositorio | Rutas relativas a la raíz del repositorio |
| A `modelado.py` le faltaba la etapa G (umbrales para una sensibilidad fijada) que estaba en el cuaderno 2 | Al revisar el script contra el cuaderno | Se copió la etapa G al script |
| Las leyendas de las figuras tapaban datos y el texto de la fuente | En la primera ejecución limpia (mañana del 22/12) | Se movieron debajo de los ejes (solo cambia `src/B6_generar_figuras.py`) |
| `datos/crudos/` tenía la base ya integrada y no los archivos del INEI | Al revisar el bloque 3 | Se pusieron los zips originales y se pasó la integración del cuaderno 1 al script `src/A_integrar_crudos.py` |
| Faltaba el módulo 1630 de 2021 (`760-Modulo1630.zip`) en la carpeta de la estudiante | Al ejecutar la integración | Se volvió a descargar del INEI el 22/12/2026 |

## Repetición en el equipo de la estudiante

La ejecución de referencia de arriba la hizo el asistente de IA en un entorno Linux en la nube (ver
`B8_declaracion_IA.md`). La estudiante la repitió en su laptop con Windows, en Git Bash, con los mismos pasos: entorno
virtual nuevo, `pip install -r requirements.txt` y `bash run_all.sh`. Los archivos que generó están en las carpetas
`datos/intermedios/`, `datos/procesados/`, `resultados/` y `figuras/` del repositorio (commit `712c98c`).

| Dato | Valor |
|---|---|
| Equipo | Laptop personal, Windows, Python 3.13, Git Bash |
| Inicio | 22/12/2026 16:15:08 |
| Fin | 22/12/2026 16:34:31 (unos 19 min 23 s) |
| Base integrada y datos procesados | Idénticos byte por byte a los de la ejecución de referencia |
| Regresión logística, Random Forest, LightGBM y CatBoost | Mismos resultados (PR-AUC en validación cruzada 0,1596; 0,1827; 0,1812; 0,1858) |
| XGBoost | Cambia en la tercera cifra decimal: PR-AUC 0,1841 en Windows frente a 0,1831 en Linux |
| Diferencia principal XGBoost − RL | 0,0245 (IC 95 %: 0,0125 a 0,0365; p = 0,0013) en Windows frente a 0,0235 (IC 95 %: 0,0117 a 0,0354; p = 0,0015) en Linux |
| Escenario S2 (sin atípicos de IMC) | 0,0195 en Windows frente a 0,0194 en Linux: en los dos queda por debajo de la meta de 0,02 |

Lectura: los datos se reproducen exactamente; solo XGBoost da un número algo distinto en otro sistema operativo, aun con
la misma semilla y las mismas versiones de librerías. La diferencia (0,001) es mucho menor que el intervalo de confianza
y no cambia ninguna conclusión: H2 se acepta en validación cruzada en los dos equipos y el escenario S2 sigue debajo de
0,02. Las cifras de B4 a B9 usan la ejecución de referencia (`B4_resultados_brutos.csv`).
