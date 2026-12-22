# datos/crudos — SOLO LECTURA

Aquí están los archivos tal como se descargaron del portal de microdatos del INEI
(https://proyectos.inei.gob.pe/microdatos/ → ENDES → año → periodo "Unico" → formato CSV), sin abrir ni modificar.
Se usan tres módulos por año:

| Módulo | Contenido | Tablas que se usan |
|---|---|---|
| 1629 | Características del hogar | RECH0 (departamento, área, altitud, conglomerado, estrato), RECH1 (educación) |
| 1630 | Características de la vivienda | RECH23 (región natural, quintil de riqueza) |
| 1640 | Encuesta de salud | CSALUD01 (sexo, edad, diabetes, hipertensión, tabaco, alcohol, peso, talla, factor) |

| Carpeta | Código de la encuesta en el INEI |
|---|---|
| 2021/ | 760 |
| 2022/ | 786 |
| 2023/ | 910 |
| 2024/ | 968 |
| 2025/ | 1038 |

Algunos zips se guardaron con el año en el nombre (por ejemplo `2021-Modulo1629.zip` en lugar de `760-Modulo1629.zip`).
Solo cambia el nombre: el tamaño en bytes es idéntico al del archivo publicado por el INEI.

Nada de esta carpeta se edita. `src/A_integrar_crudos.py` copia los zips a `datos/intermedios/_trabajo/` y trabaja sobre
la copia. El SHA-256 de cada zip está en `evidencias/B3_hashes_crudos.txt`.
