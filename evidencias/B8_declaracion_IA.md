# B8. Declaración de uso de herramientas de inteligencia artificial (Anexo 01)

**Herramienta usada:** Claude (Anthropic), asistente de IA generativa, en la aplicación web claude.ai.
**Periodo de uso:** octubre a diciembre de 2026, incluido el día del examen.

## Para qué se usó

| Tarea | Qué hizo la IA | Qué hizo la estudiante |
|---|---|---|
| Búsqueda y verificación de literatura | Buscó artículos, comprobó en la web que los DOI existen y que respaldan las cifras citadas, y propuso la matriz de antecedentes | Revisó las fuentes, eligió las que usa y verificó tres en vivo en el navegador (captura B1_verificacion.png) |
| Integración y limpieza de datos | Escribió el código de los notebooks, de `src/A_integrar_crudos.py` y de `src/B5_preparar_analizar.py`; comprobó que los zips coinciden en tamaño con los publicados por el INEI | Descargó los zips del INEI, ejecutó los notebooks en Google Colab y revisó las salidas |
| Modelado y análisis | Escribió el código de modelado, de las pruebas estadísticas y del análisis de sensibilidad | Definió las preguntas, las hipótesis y los criterios de aceptación (proyecto de tesis aprobado) y revisó los resultados |
| Figuras | Escribió los scripts de las figuras | Revisó que cada figura corresponda a los datos |
| Ejecución limpia y archivos de evidencia | Clonó el repositorio en un entorno nuevo, ejecutó `run_all.sh`, corrigió las leyendas de las figuras y armó los archivos B1 a B9 | Debe repetir la ejecución en su computadora y revisar cada archivo antes de entregarlo |
| Redacción | Propuso borradores del estado del arte, la discusión, las conclusiones, el resumen, los métodos y estas fichas | Revisó, corrigió y aprobó los textos |

## Lo que la IA no hizo

- No inventó datos: todas las cifras salen de los archivos de `resultados/` generados por el código del repositorio.
- No creó referencias: cada referencia tiene DOI o URL oficial y fue verificada.
- No decidió los objetivos, las hipótesis ni los umbrales de aceptación: vienen del proyecto de tesis.

## Responsabilidad

La estudiante es responsable del contenido final, de haber revisado el código y los textos generados con ayuda de la
IA y de poder explicarlos. Las cifras se pueden regenerar con `bash run_all.sh` desde los zips del INEI en `datos/crudos/`.

PENDIENTE: la estudiante debe revisar esta declaración y ajustarla para que describa exactamente cómo usó la IA.
