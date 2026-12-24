# B8. Declaración de uso de herramientas de inteligencia artificial (Anexo 01)

**Herramienta usada:** Claude (Anthropic), asistente de IA generativa, en la aplicación web claude.ai.
**Periodo de uso:** octubre a diciembre de 2026, incluido el día del examen (22/12/2026).

## Para qué se usó

| Tarea | Qué hizo la IA | Qué hizo la estudiante |
|---|---|---|
| Definición del proyecto | Nada | Eligió el tema, la pregunta, las variables, las hipótesis y los criterios de aceptación (proyecto de tesis aprobado) |
| Búsqueda y verificación de literatura | Buscó artículos, comprobó que los DOI existen y respaldan las cifras, y propuso la matriz de antecedentes | Revisó las fuentes, eligió las que usa y verificó tres en vivo en el navegador (B1_verificacion.png) |
| Datos | Escribió el código de los notebooks, de `src/A_integrar_crudos.py` y de `src/B5_preparar_analizar.py`; comparó el tamaño de los zips con los publicados por el INEI | Descargó los 15 zips del INEI (17/10/2026 y 22/12/2026), ejecutó los notebooks en Google Colab y revisó las salidas |
| Modelado y análisis | Escribió el código de modelado, de las pruebas estadísticas y del análisis de sensibilidad | Revisó los resultados y su interpretación |
| Figuras | Escribió los scripts de las figuras | Revisó que cada figura corresponda a los datos |
| Ejecución limpia | Hizo una primera ejecución en un entorno Linux en la nube y corrigió las leyendas de las figuras | Repitió la ejecución completa en su laptop con Windows (22/12/2026, 16:15-16:34): obtuvo los mismos datos y los mismos resultados, salvo XGBoost, que varía en la tercera cifra decimal (ver B4_ejecucion_limpia.md) |
| Redacción | Propuso borradores del estado del arte, la discusión, las conclusiones, el resumen, los métodos y las fichas B1 a B9 | Revisó, corrigió y aprobó los textos; verificó la URL de la revista objetivo |
| Repositorio | Preparó la estructura, el README y los commits iniciales | Lo subió a GitHub y completó los datos pendientes |

## Lo que la IA no hizo

- No inventó datos: todas las cifras salen de `resultados/`, generados por el código del repositorio desde los zips del INEI.
- No creó referencias: cada una tiene DOI o URL oficial y fue verificada.
- No decidió los objetivos, las hipótesis ni los umbrales de aceptación: vienen del proyecto de tesis.

## Responsabilidad

La estudiante es responsable del contenido final, revisó el código y los textos generados con ayuda de la IA y puede
explicarlos. Las cifras se regeneran con `bash run_all.sh` desde los zips del INEI en `datos/crudos/`.