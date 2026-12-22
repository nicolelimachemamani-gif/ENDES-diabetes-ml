#!/usr/bin/env bash
# Regenera todo desde los zips originales del INEI en datos/crudos/<año>/:
#   A) base integrada, B5) datos procesados y análisis, modelado completo y B6) figuras.
# Uso: bash run_all.sh      (desde la raíz del repositorio, con el entorno de requirements.txt activado)
set -euo pipefail
python src/A_integrar_crudos.py
python src/B5_preparar_analizar.py
python src/modelado.py
python src/B6_generar_figuras.py
echo "Listo: datos/intermedios/, datos/procesados/, resultados/ y figuras/ regenerados."
