# B7. Discusión, conclusiones y trabajo futuro

## Discusión

En validación cruzada, los cuatro modelos de árboles superaron a la regresión logística en algo más de
0,02 de PR-AUC (XGBoost: 0,024; IC 95 %: 0,012 a 0,035). En el conjunto de prueba esa ventaja bajó a 0,006 y su
intervalo incluye el cero. Este resultado coincide con Kopitar et al. (2020), que tampoco hallaron una mejora
clínicamente relevante de XGBoost, LightGBM o Random Forest frente a la regresión. Se aleja, en cambio, de Xie et al.
(2019), donde una red neuronal fue claramente el mejor modelo, aunque su AUC (0,795) es parecido al ROC-AUC que obtuve
(0,80 a 0,81). Ambos trabajos usan solo preguntas de encuesta, sin glucosa.

Mi ROC-AUC es mayor que el 0,69 del FINDRISC en Tumbes (Bernabé-Ortiz et al., 2018), pero la comparación tiene un
límite: ellos midieron diabetes no diagnosticada con una prueba de tolerancia a la glucosa y yo uso diabetes ya
diagnosticada y reportada.

En cuanto a los predictores, la edad y el IMC fueron importantes, como en Majcherek et al. (2025), y la hipertensión
apareció entre los primeros, como en Muhammad et al. (2025). La diferencia está en el nivel económico: ellos hallaron
más diabetes en los grupos de menor ingreso y yo hallé lo contrario (OR 1,09 por quintil de riqueza). Quizá se deba a
que las mujeres con más recursos acceden más al diagnóstico, algo que estos datos no permiten comprobar.

La altitud se asoció con menos diabetes reportada (OR 0,84 por cada 1 000 m), lo que coincide con Woolcott et al.
(2014) y Baquerizo-Sedano et al. (2025), pero no con la cohorte CRONICAS (Bernabé-Ortiz et al., 2016), que encontró
mayor incidencia en una zona altoandina. Aun así, la geografía casi no mejoró la predicción (0,006).

**Limitaciones.**

1. La variable objetivo es autorreportada. Las mujeres con diabetes no diagnosticada cuentan como negativas, lo que
   baja la precisión y puede sesgar la relación con la riqueza y la altitud.
2. La validación es solo interna: la prueba sale de los mismos años (2021-2025) y los modelos no usan los pesos del
   diseño muestral, así que el desempeño no representa a la población ni a años futuros.
3. La ventaja de los árboles depende de decisiones de análisis. Al excluir los atípicos de IMC, la diferencia en
   validación cruzada baja a 0,019, por debajo de la meta de 0,02, y la altitud tiene colinealidad con la región sierra
   (VIF 10,3).

*(Extensión de la discusión: 399 palabras.)*

## Conclusiones

1. **(OE1)** Fue posible integrar cinco años de la ENDES en una base ordenada, completa y trazable, en la que los
   valores dudosos quedaron marcados y ningún registro se eliminó.
2. **(OE2)** Los modelos basados en árboles predicen la diabetes reportada un poco mejor que la regresión logística
   cuando se evalúan con validación cruzada, pero en datos nuevos la diferencia es pequeña e incierta. Todos los modelos
   aprenden algo útil, aunque con una precisión todavía baja.
3. **(OE3)** La edad, la hipertensión y el índice de masa corporal son los factores que más pesan en la predicción.
   Vivir a mayor altitud se asocia con menos diabetes reportada, pero la información geográfica casi no mejora la
   capacidad de predecir.

## Trabajo futuro

1. Validar los modelos con la ENDES 2026 (validación temporal) y calibrarlos con los pesos muestrales, para saber si
   el desempeño se mantiene en otro año y en la población (deriva de la limitación 2).
2. Probar los modelos con datos que incluyan glucosa medida y antecedentes familiares, para estimar cuánta diabetes no
   diagnosticada no detectan y corregir el sesgo de la variable autorreportada (deriva de la limitación 1).
