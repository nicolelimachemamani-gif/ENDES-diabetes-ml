# B2. Ficha FAIR del dataset

Principios FAIR: datos localizables, accesibles, interoperables y reutilizables (Wilkinson et al., 2016).

| Elemento | Valor |
|---|---|
| Nombre | ENDES_Diabetes_Mujeres_2021_2025 — Diabetes reportada en mujeres adultas del Perú, base procesada para aprendizaje automático |
| Identificador | Local: `endes-diabetes-mujeres-2021-2025`, versión 1.0.0 (en `datapackage.json`, en la raíz del repositorio). Aún no tiene DOI persistente: se asignará al depositarlo en Zenodo (pendiente declarado) |
| Versión | 1.0.0 (22 de noviembre de 2026). Las nuevas ediciones de la ENDES se añadirán como 1.1, 1.2, … |
| Licencia | Base procesada: CC BY 4.0. Código: MIT. Microdatos originales: acceso público del INEI |
| Formato abierto | CSV en UTF-8, separador coma, punto decimal, faltantes = `NA`; metadatos en JSON (estándar Frictionless Data Package) |
| Procedencia | Microdatos de la ENDES 2021-2025 del INEI (módulos 1629, 1630 y 1640), portal https://proyectos.inei.gob.pe/microdatos/ . Los zips originales están en `datos/crudos/`. Procesamiento: `src/A_integrar_crudos.py` (integración) y `src/B5_preparar_analizar.py` (depuración tidy) |
| Contenido | 86 409 mujeres de 18 años a más × 26 columnas (18 variables + 8 marcas de anomalía); 3 542 casos (4,10 %) |
| Metadatos | Diccionario de datos (`B2_diccionario_datos.csv`), bitácora de procesamiento (`B5_bitacora.csv`), descripción de los crudos (`datos/crudos/LEEME.md`) y `datapackage.json` |
| Integridad | SHA-256 de los datos crudos en `B3_hashes_crudos.txt`; MD5 del dataset procesado en `datapackage.json` |
| Accesibilidad | Repositorio público del proyecto: https://github.com/nicolelimachemamani-gif/ENDES-diabetes-ml. Falta un depósito permanente con DOI en Zenodo (pendiente declarado) |
| Interoperabilidad | Nombres de variables en minúsculas sin tildes; códigos originales de la ENDES documentados en el diccionario |
| Reutilización | La partición entrenamiento/prueba se reproduce exactamente con `src/comun.py` (función `particion`: 80/20 estratificada, semilla 42), para comparar resultados con los de la tesis |
| Cómo citar | Limache Mamani, G. N. (2026). *Diabetes reportada en mujeres adultas del Perú, ENDES 2021-2025* (Versión 1.0) [Conjunto de datos]. Universidad Nacional del Altiplano |

Referencia: Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). The FAIR Guiding Principles for
scientific data management and stewardship. *Scientific Data, 3*, 160018. https://doi.org/10.1038/sdata.2016.18
