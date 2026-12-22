# B3. Ficha de recolección

**Cómo se recolectó (tres líneas):**
1. Los datos los recogió el INEI en campo con la ENDES 2021 a 2025, mediante entrevistas en los hogares y medición de peso y talla por personal capacitado.
2. La estudiante descargó del portal de microdatos del INEI (https://proyectos.inei.gob.pe/microdatos/) los módulos 1629, 1630 y 1640 de cada año en formato CSV el 17 de octubre de 2026; el módulo 1630 de 2021, que faltaba en su carpeta, lo volvió a descargar el 22 de diciembre de 2026.
3. Versión: los zips tal como los publica el INEI para cada edición (códigos de encuesta 760, 786, 910, 968 y 1038); están sin modificar en `datos/crudos/<año>/` y su SHA-256 está en `B3_hashes_crudos.txt`.

| Campo | Valor |
|---|---|
| Fuente | Instituto Nacional de Estadística e Informática (INEI), Encuesta Demográfica y de Salud Familiar (ENDES) |
| Ediciones y código INEI | 2021 (760), 2022 (786), 2023 (910), 2024 (968) y 2025 (1038) |
| Módulos | 1629 (RECH0, RECH1: hogar y miembros), 1630 (RECH23: vivienda), 1640 (CSALUD01: cuestionario de salud) |
| Archivos crudos | 15 zips, 74 905 788 bytes en total, en `datos/crudos/2021/` a `datos/crudos/2025/` |
| Quién descargó | La estudiante (autora del proyecto) |
| Fecha de descarga | 17/10/2026 (14 zips, fecha que guardan los archivos) y 22/12/2026 (`2021/760-Modulo1630.zip`) |
| Comprobación de versión | El 22/12/2026 se comparó el tamaño en bytes de cada zip con el que publica el portal del INEI: los 15 coinciden |
| Criterios de inclusión (en `src/A_integrar_crudos.py`) | Mujeres (QSSEXO = 2) de 18 años a más, con respuesta sí o no a QS109 y emparejadas con hogar y vivienda |
| Resultado de la integración | `datos/intermedios/base_2021_2025.csv`: 86 409 mujeres, 17 columnas, 3 542 con diabetes reportada |

Nota sobre los nombres: algunos zips se guardaron con el año en lugar del código del INEI (por ejemplo,
`2021-Modulo1629.zip` en vez de `760-Modulo1629.zip`). Solo cambia el nombre; el contenido y el tamaño son los del INEI.

Comprobación de reproducibilidad: la base integrada que genera hoy el script desde estos zips es idéntica, fila por fila
y variable por variable, a la base que se usó en la tesis (86 409 filas; 0 diferencias en las 15 variables; el IMC
solo difiere en la decimocuarta cifra decimal por el formato de escritura, menos de 4 × 10⁻¹⁵).
