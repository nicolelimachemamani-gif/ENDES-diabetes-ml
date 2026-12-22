# B9. Esquema de la sustentación (5 minutos)

| Tiempo | Parte | Qué digo | Qué muestro |
|---|---|---|---|
| 0:00-0:50 | Problema | La diabetes se confirma con un análisis de glucosa que no llega a todas. La ENDES pregunta cada año por la salud de miles de mujeres. Quiero saber qué modelo de aprendizaje automático predice mejor la diabetes reportada con esos datos. | README (objetivo y OE) |
| 0:50-2:00 | Método | Partí de los 15 zips originales del INEI y uní la ENDES 2021-2025 con un script: 86 409 mujeres, 3 542 con diabetes (4,1 %). Preparé los datos con un script que no borra nada, solo marca. Comparé 5 modelos con validación cruzada 5 × 2, todo dentro de pipelines para que no haya fuga de información, y dejé un 20 % aparte para la prueba final. Métrica principal: PR-AUC, porque los casos son pocos. | B5_bitacora.csv, B4_diseno_experimental.md |
| 2:00-3:20 | Resultado principal con incertidumbre | En validación cruzada XGBoost supera a la regresión logística en 0,024 de PR-AUC (IC 95 %: 0,012 a 0,035; p = 0,0015). En la prueba la diferencia baja a 0,006 y su IC incluye el cero: los cinco modelos quedan muy parecidos. Los predictores principales son edad, hipertensión e IMC; la geografía casi no suma (0,006). | B6_fig1.png, B6_fig2.png, B5_resultados.csv |
| 3:20-4:10 | Limitación principal | La diabetes es autorreportada: las mujeres sin diagnóstico cuentan como sanas. Además, si quito los atípicos de IMC la ventaja en validación cruzada baja a 0,019, por debajo de mi meta de 0,02. | B5_sensibilidad.csv |
| 4:10-5:00 | Siguiente paso | Validar con la ENDES 2026 y calibrar con los pesos muestrales. Todo se regenera con `bash run_all.sh` desde los datos crudos. | B4_ejecucion_limpia.md, B9_autoevaluacion_CTA.csv |

## Preguntas difíciles y mis respuestas

**1. "Si en la prueba la diferencia no es significativa, ¿entonces su hipótesis se cae?"**
En parte. H2 la planteé sobre la validación cruzada y ahí se cumple: los cuatro modelos de árboles superan a la
regresión en 0,02 o más, y siguen siendo significativos con corrección de Bonferroni. La prueba tiene un solo corte de
17 282 mujeres con 708 casos, por eso su intervalo es ancho. Lo honesto es decir que la ventaja existe pero es pequeña,
y que en datos nuevos no se puede asegurar. Por eso no digo que un modelo sea "el mejor" de forma tajante.

**2. "Un PR-AUC de 0,17 parece muy bajo. ¿Sirve de algo el modelo?"**
Hay que compararlo con la prevalencia, 0,041, que es lo que daría un modelo al azar: el modelo es unas cuatro veces
mejor. Además, con un umbral de 0,051, XGBoost detecta el 66 % de los casos revisando al 22 % de las mujeres
(G_umbrales.csv). No sirve para diagnosticar, pero sí para decidir a quién ofrecerle primero una prueba de glucosa.

**3. "¿Por qué no usó SMOTE si los datos están desbalanceados?"**
Sí lo probé (SMOTENC) junto con la ponderación de clases, con la misma validación cruzada. SMOTENC bajó el PR-AUC en
los cinco modelos (por ejemplo, XGBoost de 0,183 a 0,162) y la ponderación casi no cambió nada, pero empeoró la
calibración (Brier de 0,036 a 0,167 en XGBoost). El desbalance lo manejé con una métrica adecuada (PR-AUC) y moviendo
el umbral de decisión, sin inventar datos sintéticos.
