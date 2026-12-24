# B3. Plan de gestión y protección de datos

## 1. ¿Hay datos personales o sensibles?

- **Datos personales directos:** no. El dataset no tiene nombres, DNI, direcciones, teléfonos ni coordenadas.
- **Datos sensibles:** sí, de salud (diagnóstico reportado de diabetes e hipertensión, peso, talla, consumo de tabaco
  y alcohol). Son sensibles aunque no identifiquen a nadie de forma directa.
- **Riesgo de reidentificación:** bajo. Los identificadores de hogar (HHID) y de conglomerado son códigos que el INEI
  ya publica anonimizados. El único riesgo teórico es combinar el conglomerado, la altitud y la edad en zonas con pocos
  hogares.

## 2. Anonimización

- El INEI anonimiza los microdatos antes de publicarlos (no incluye nombres ni ubicación exacta).
- En este proyecto no se agregó ninguna información que permita identificar personas.
- Los resultados se publican solo de forma agregada (tablas, métricas, gráficos). Los perfiles de mujeres que aparecen
  en la tesis son hipotéticos, no personas reales.
- Si el dataset procesado se publica, se recomienda quitar `hhid` y `conglomerado` de la versión pública y dejar solo
  `id_registro`. Se decidirá antes de depositarlo en Zenodo (pendiente declarado).

## 3. Consentimiento

- El consentimiento informado lo obtuvo el INEI en campo, antes de cada entrevista y medición, según sus protocolos.
- El estudio es un análisis secundario de datos públicos y anonimizados; no hubo contacto con participantes ni nueva
  recolección, por lo que no requirió un consentimiento adicional.
- Pendiente declarado: confirmar con la asesora si la facultad exige una constancia del comité de ética para datos
  secundarios; no se ha consultado todavía.

## 4. Almacenamiento y respaldo

| Copia | Dónde | Contenido | Acceso |
|---|---|---|---|
| Principal | Google Drive de la estudiante, carpeta `Tesis_diabetes_ENDES/` | Zips originales del INEI, base integrada, notebooks | Solo la estudiante (y la asesora si se comparte) |
| Repositorio | GitHub (repositorio del proyecto) | Código, zips originales del INEI (`datos/crudos/`), evidencias | Según la configuración del repositorio. https://github.com/nicolelimachemamani-gif/ENDES-diabetes-ml |
| Respaldo | Copia local en la laptop de la estudiante | Todo el proyecto | Solo la estudiante |

- Los datos crudos no se editan nunca; su integridad se comprueba con el SHA-256 de `B3_hashes_crudos.txt`.
- Los datos se conservan mientras dure la tesis y cinco años después, como respaldo de los resultados publicados.
