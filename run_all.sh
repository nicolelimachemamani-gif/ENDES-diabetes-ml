#!/usr/bin/env bash
# Regenera todo desde datos/crudos/: datos procesados, análisis (B5), modelado completo y figuras (B6).
# Uso: bash run_all.sh      (desde la raíz del repositorio, con el entorno de requirements.txt activado)
set -euo pipefail
python src/B5_preparar_analizar.py
python src/modelado.py
python src/B6_generar_figuras.py
echo "Listo: datos/procesados/, resultados/ y figuras/ regenerados."
