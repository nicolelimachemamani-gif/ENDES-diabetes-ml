# B4. Diseño experimental (benchmarking de modelos)

## Hipótesis que pone a prueba

- **H2 (OE2):** al menos un modelo basado en árboles supera a la regresión logística en 0,02 o más de PR-AUC medio en
  validación cruzada.
- **Hipótesis general:** se cumple H2 y el mejor modelo de árboles no tiene peor puntaje de Brier que la regresión logística.
- **H3 (OE3):** la edad y el IMC están entre los principales predictores (SHAP) y las variables geográficas mejoran el
  PR-AUC en 0,02 o más.

Los umbrales de 0,02 se fijaron en el proyecto de tesis, antes de ver los resultados.

## Variables

| Tipo | Variable | Niveles o medida |
|---|---|---|
| Independiente (factor 1) | Algoritmo | Regresión logística (referencia), Random Forest, XGBoost, LightGBM, CatBoost |
| Independiente (factor 2) | Estrategia frente al desbalance | Ninguna, ponderación de clases, SMOTENC |
| Independiente (factor 3) | Conjunto de predictores | Base (7 variables) y ampliado (base + área, región natural y altitud) |
| Dependiente principal | PR-AUC (área bajo la curva precisión-sensibilidad) | 0 a 1; referencia del azar = prevalencia (0,041) |
| Dependientes secundarias | ROC-AUC, puntaje de Brier, sensibilidad, especificidad, precisión, F1 | 0 a 1 |
| Controladas | Partición 80/20 estratificada, semilla 42, mismo pipeline de preprocesamiento, misma grilla de búsqueda para cada modelo | Fijas |

## Condiciones comparadas y repeticiones

| Etapa | Qué se compara | Esquema | N.º de evaluaciones | Por qué |
|---|---|---|---|---|
| A. Hiperparámetros | 2 a 6 configuraciones por modelo | VC estratificada de 5 pliegues en el entrenamiento | 5 por configuración | Suficiente para ordenar configuraciones; costo manejable en 2 núcleos |
| B. Desbalance | 5 modelos × 3 estrategias | VC estratificada 5 × 2 | 10 por condición | La prueba t corregida de Nadeau y Bengio (2003) necesita varias repeticiones; 5 × 2 equilibra potencia y tiempo |
| C. Comparación con la RL | 4 modelos de árboles vs RL | Las mismas 10 particiones (diferencias pareadas) | 10 diferencias | Pareado: cada pliegue compara los modelos sobre los mismos datos |
| D. Prueba final | 5 modelos con su mejor estrategia | Conjunto de prueba independiente (20 %, 17 282 mujeres) | 1 evaluación + 1 000 remuestreos bootstrap | Una sola vez para no ajustar nada a la prueba; el bootstrap da el IC |
| F. Base vs ampliado | Mejor modelo y RL, con y sin geografía | VC 5 × 2 y prueba | 10 + 1 000 bootstrap | Aísla el aporte de las 3 variables geográficas |

## Amenazas a la validez y cómo se controlaron

| Tipo | Amenaza | Control o declaración |
|---|---|---|
| Interna | Fuga de información: que la imputación, la codificación o SMOTENC aprendan del conjunto de evaluación | Todo el preprocesamiento va dentro de pipelines que se ajustan solo con los datos de entrenamiento de cada pliegue (Kapoor y Narayanan, 2023) |
| Interna | Elegir hiperparámetros, estrategia o umbral mirando la prueba | Todo se elige en el entrenamiento (VC o predicciones fuera de pliegue); la prueba se usa una sola vez |
| Interna | Resultados que dependen del azar de la partición | Semilla fija (42), VC repetida 5 × 2 e intervalos bootstrap |
| Externa | Generalizar fuera de la población estudiada | Solo mujeres de 18 años a más del Perú; no se generaliza a hombres ni a otros países |
| Externa | Validez temporal: la prueba es de los mismos años que el entrenamiento | Declarada como limitación; se validará con la ENDES 2026 cuando el INEI la publique (pendiente declarado) |
| De constructo | La diabetes reportada no es la diabetes real (falta la no diagnosticada) | Declarada; los resultados se interpretan como riesgo de diabetes reportada |
| De constructo | La exactitud engaña con 4,1 % de casos | Se usa PR-AUC como métrica principal, más ROC-AUC y Brier |
| De conclusión | Pliegues de VC no independientes (inflan los falsos positivos de la prueba t) | Prueba t corregida de Nadeau y Bengio (2003) |
| De conclusión | Comparaciones múltiples (4 modelos frente a la RL) | Con corrección de Bonferroni (α = 0,05/4 = 0,0125) las cuatro diferencias siguen siendo significativas (p entre 0,0002 y 0,0034; ver B4_resultados_brutos.csv) |
| De conclusión | Poca potencia en la prueba (708 casos) para diferencias pequeñas | Se informan los IC; la diferencia en prueba no es significativa y así se reporta |

Referencias: Kapoor, S., y Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based
science. *Patterns, 4*(9), 100804. https://doi.org/10.1016/j.patter.2023.100804 · Nadeau, C., y Bengio, Y. (2003).
Inference for the generalization error. *Machine Learning, 52*, 239-281. https://doi.org/10.1023/A:1024068626366
