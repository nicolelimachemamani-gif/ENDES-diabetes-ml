# B6. Interpretación de las figuras

## Figura 1 (`B6_fig1.png`): PR-AUC de los cinco modelos en el conjunto de prueba, con IC 95 %

- **Observado:** los cinco modelos tienen un PR-AUC entre 0,167 (regresión logística) y 0,179 (LightGBM), unas cuatro
  veces la prevalencia de 0,041, que es lo que lograría un modelo al azar.
- **Observado:** los intervalos de confianza bootstrap se superponen casi por completo (por ejemplo, RL 0,146–0,192 y
  LightGBM 0,157–0,205).
- **Inferido:** todos los modelos aprenden algo útil, pero con esta muestra de prueba no se puede decir que uno sea mejor
  que otro. La ventaja de los árboles que aparece en la validación cruzada (0,024 para XGBoost) se achica en la prueba
  (0,006, IC −0,009 a 0,022) y no es concluyente.

## Figura 2 (`B6_fig2.png`): distribución de la edad y del IMC según diabetes reportada

- **Observado:** la mediana de edad es 56 años en las mujeres que reportan diabetes y 35 en las que no; en IMC la
  diferencia es menor (29,1 frente a 27,5 kg/m²) y los histogramas se superponen mucho.
- **Observado:** el grupo con diabetes es pequeño (3 542 de 86 409 mujeres, 4,1 %).
- **Inferido:** la edad separa mejor a los dos grupos que el IMC, lo que explica que sea la variable más importante en
  SHAP. Como las distribuciones se superponen, ninguna variable sola basta para predecir, y eso ayuda a entender por qué
  el PR-AUC de la figura 1 es bajo. Es una asociación transversal, no una relación causal.
