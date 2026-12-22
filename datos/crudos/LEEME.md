# datos/crudos — SOLO LECTURA

`base_2021_2025.csv` es la base integrada de las ediciones 2021 a 2025 de la ENDES (INEI): las mujeres de 18 años
a más del cuestionario de salud (CSALUD01) unidas con el hogar (RECH0, RECH1) y la vivienda (RECH23).
Se obtuvo con la Parte A de `notebooks/1_Procesamiento_ENDES_2021_2025.ipynb` a partir de los zips originales
del portal de microdatos del INEI (módulos 1629, 1630 y 1640 de cada año).

Los zips originales del INEI no se incluyen en el repositorio por su tamaño; se descargan de
https://proyectos.inei.gob.pe/microdatos/ y, si se colocan en `datos_crudos/<año>/`, el notebook 1 regenera este archivo.

Este archivo no se edita. Su SHA-256 está en `evidencias/B3_hashes_crudos.txt`.
