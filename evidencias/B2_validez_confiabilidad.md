# B2. Validez y confiabilidad del instrumento

El estudio no aplicó un instrumento propio: usa datos secundarios de la Encuesta Demográfica y de Salud Familiar
(ENDES) del INEI, ediciones 2021 a 2025. Por eso esta ficha documenta qué mide la ENDES, qué evidencia de validez y
confiabilidad tiene y qué comprobé yo con los datos.

## 1. Qué mide el instrumento

| Constructo del estudio | Cómo lo mide la ENDES | Tipo de medición |
|---|---|---|
| Diabetes (variable objetivo) | Pregunta QS109: si un médico le dijo alguna vez que tiene diabetes o azúcar alta en la sangre | Autorreporte de diagnóstico |
| Hipertensión | Pregunta QS102: diagnóstico médico de presión alta | Autorreporte de diagnóstico |
| IMC | Peso (QS900) y talla (QS901) medidos por personal capacitado con balanza y tallímetro | Medición antropométrica |
| Tabaco y alcohol | Preguntas QS200 y QS206 sobre consumo en los últimos 12 meses | Autorreporte de conducta |
| Nivel socioeconómico, educación, área, región y altitud | Cuestionario del hogar y datos del marco muestral (HV106, HV270, HV025, SHREGION, HV040) | Registro del hogar y del conglomerado |

## 2. Evidencia de validez

- **Validez de contenido:** la ENDES sigue el programa internacional de encuestas demográficas y de salud (DHS), con
  cuestionarios estandarizados, probados en campo y usados en decenas de países (Corsi et al., 2012).
- **Validez de criterio de la variable objetivo:** la diabetes reportada no es un diagnóstico de laboratorio. La
  prevalencia ponderada que obtuve (6,04 %) es menor que la medida con glucosa en adultos urbanos del Perú (7,0 %;
  Seclen et al., 2015), lo que es coherente con que la medida no incluye la diabetes no diagnosticada.
- **Validez convergente comprobada con los datos:** la diabetes reportada se asocia como se espera con factores de
  riesgo conocidos. En la regresión logística, el OR por cada 10 años de edad es 1,54 (IC 95 %: 1,50-1,58), el de la
  hipertensión es 3,12 (2,85-3,42) y el de 5 kg/m² de IMC es 1,20 (1,15-1,24) (archivo `B5_resultados.csv`).

## 3. Evidencia de confiabilidad

- **Estabilidad entre ediciones:** la prevalencia muestral se mantuvo entre 3,64 % y 4,42 % de 2021 a 2025 y el tamaño
  de muestra entre 16 990 y 17 459 mujeres por año; no hay saltos que indiquen cambios en la medición.
- **Medición estandarizada:** el peso y la talla los mide personal capacitado con equipos calibrados, según los
  manuales de la ENDES.
- **Calidad del registro:** después de la limpieza, el máximo de faltantes por predictor fue 1,22 % (IMC), no hubo
  duplicados y todas las uniones entre módulos emparejaron el 100 % de los registros.

## 4. Qué falta (pendientes declarados)

- No hay un estudio de validación de la pregunta QS109 contra glucosa en la misma población de la ENDES; no lo pude
  hacer porque la ENDES no mide glucosa.
- No hay medida de confiabilidad test-retest de las preguntas de autorreporte (la ENDES entrevista una sola vez).
- La diabetes reportada depende del acceso al diagnóstico: puede subestimar la enfermedad en zonas rurales y
  altoandinas. Se declara como limitación en B7.

## Referencias

Corsi, D. J., Neuman, M., Finlay, J. E., y Subramanian, S. V. (2012). Demographic and health surveys: A profile.
*International Journal of Epidemiology, 41*(6), 1602-1613. https://doi.org/10.1093/ije/dys184

Seclen, S. N., Rosas, M. E., Arias, A. J., Huayta, E., y Medina, C. A. (2015). Prevalence of diabetes and impaired
fasting glucose in Peru: Report from PERUDIAB, a national urban population-based longitudinal study. *BMJ Open
Diabetes Research & Care, 3*(1), e000110. https://doi.org/10.1136/bmjdrc-2015-000110
