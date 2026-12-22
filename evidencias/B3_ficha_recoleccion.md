# B3. Ficha de recolección

**Cómo se recolectó (tres líneas):**
1. Los datos los recogió el INEI en campo con la ENDES 2021 a 2025, mediante entrevistas en los hogares y medición de peso y talla por personal capacitado.
2. La estudiante descargó del portal de microdatos del INEI (https://proyectos.inei.gob.pe/microdatos/) los módulos 1629, 1630 y 1640 de cada año, en octubre de 2026, y los integró con el notebook 1 (Parte A) en `base_2021_2025.csv`.
3. Versión: las bases tal como las publica el INEI para cada edición 2021-2025 en esa fecha; el archivo integrado no se ha vuelto a modificar (SHA-256 en `B3_hashes_crudos.txt`).

| Campo | Valor |
|---|---|
| Fuente | Instituto Nacional de Estadística e Informática (INEI), Encuesta Demográfica y de Salud Familiar (ENDES) |
| Ediciones | 2021, 2022, 2023, 2024 y 2025 |
| Módulos | 1629 (RECH0, RECH1: hogar y miembros), 1630 (RECH23: vivienda), 1640 (CSALUD01: cuestionario de salud) |
| Quién descargó e integró | La estudiante (autora del proyecto) |
| Fecha de descarga | Octubre de 2026. PENDIENTE: anotar el día exacto (fecha de los zips en Google Drive) |
| Archivo crudo usado en el repositorio | `datos/crudos/base_2021_2025.csv` (86 409 filas, 17 columnas, 8 138 353 bytes) |
| SHA-256 | f566d843a49cb20a97b429dcaac5e2bfa02acac1a9e0b2feba4c4cf0fc93a076 |
| Criterios aplicados en la integración | Mujeres (QSSEXO = 2) de 18 años a más, con respuesta sí o no a QS109 y emparejadas con hogar y vivienda |

Nota honesta: los zips originales del INEI están en el Google Drive de la estudiante y no en el repositorio por su
tamaño. Su SHA-256 se debe calcular con `python src/hashes_crudos.py` después de copiarlos a `datos/crudos/`.
