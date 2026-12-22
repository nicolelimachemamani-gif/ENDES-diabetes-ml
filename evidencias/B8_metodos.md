# B8. Métodos (versión de manuscrito)

**Diseño y datos.** Estudio cuantitativo, transversal y de análisis secundario de la Encuesta Demográfica y de Salud
Familiar (ENDES) 2021-2025 del INEI. Se unió, por año, el cuestionario de salud con los módulos del hogar y la vivienda, y se
incluyeron mujeres de 18 años a más con respuesta válida a la pregunta de diagnóstico médico de diabetes (QS109), que
fue la variable objetivo (n = 86 409; 3 542 casos).

**Variables y depuración.** Los predictores fueron edad, índice de masa corporal (IMC), hipertensión, tabaco, alcohol,
educación y quintil de riqueza (modelo base), más área, región natural y altitud (modelo ampliado). Los códigos de "no
sabe", las mediciones no realizadas y el IMC fuera de 12-60 kg/m² se trataron como faltantes; los
atípicos (desviación absoluta mediana, umbral 2,5) se marcaron sin eliminarse.

**Modelado.** Con una partición estratificada 80/20 (semilla 42) se entrenaron regresión logística, Random Forest,
XGBoost, LightGBM y CatBoost. La imputación (mediana o moda), la codificación y el sobremuestreo se ajustaron dentro de
pipelines, solo con los datos de entrenamiento de cada pliegue. Los hiperparámetros se eligieron por búsqueda en malla
con validación cruzada de 5 pliegues y se compararon tres estrategias frente al desbalance (ninguna, ponderación,
SMOTENC) con validación cruzada 5 × 2.

**Evaluación.** La métrica principal fue el área bajo la curva precisión-sensibilidad (PR-AUC), junto con el ROC-AUC y el
puntaje de Brier. Las diferencias frente a la regresión logística se probaron con la prueba t corregida de Nadeau y
Bengio. En el conjunto de prueba se estimaron intervalos de confianza del 95 % con 1 000 remuestreos bootstrap, y los
umbrales de decisión se fijaron con predicciones fuera de pliegue. La contribución de los predictores se analizó con
valores SHAP. Se usó Python 3; el código y los datos procesados están en el repositorio del proyecto.

*(Extensión: 300 palabras.)*
