"""Bloque 6 — Figuras de resultados generadas por script.
Figura 1: comparación principal con su incertidumbre (PR-AUC de los 5 modelos en el conjunto de prueba, IC 95 % bootstrap).
Figura 2: distribución de los datos (edad e IMC según diabetes reportada).
Uso (desde la raíz del repositorio, después de src/modelado.py):  python src/B6_generar_figuras.py
"""
import os
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

os.makedirs('figuras', exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False,
                     'savefig.dpi': 300, 'savefig.bbox': 'tight'})
COMA = FuncFormatter(lambda v, pos: f'{v:g}'.replace('.', ','))
c = lambda v, d=3: f'{v:.{d}f}'.replace('.', ',')
AZ, NA_, GR = '#0072B2', '#E69F00', '#9E9E9E'
NOM = {'LR': 'Regresión logística', 'RF': 'Random Forest', 'XGB': 'XGBoost', 'LGBM': 'LightGBM', 'CAT': 'CatBoost'}

# ---------------- Figura 1
D = pd.read_csv('resultados/D_prueba.csv').set_index('modelo')
y = np.load('resultados/y_test.npy'); prev = y.mean()
orden = D.loc[['LR', 'RF', 'XGB', 'LGBM', 'CAT']].sort_values('pr_auc').index
fig, ax = plt.subplots(figsize=(6.6, 3.4))
for i, m in enumerate(orden):
    col = GR if m == 'LR' else AZ
    ax.plot([D.loc[m, 'pr_auc_ic_inf'], D.loc[m, 'pr_auc_ic_sup']], [i, i], color=col, lw=2.2, label='IC 95 % (bootstrap, 1 000 remuestreos)' if i == 0 else None)
    ax.plot(D.loc[m, 'pr_auc'], i, 'o', color=col, ms=7, label='PR-AUC observado' if i == 0 else None)
    ax.text(D.loc[m, 'pr_auc_ic_sup'] + 0.003, i, f"{c(D.loc[m, 'pr_auc'])} ({c(D.loc[m, 'pr_auc_ic_inf'])}–{c(D.loc[m, 'pr_auc_ic_sup'])})", va='center', fontsize=7.5)
ax.axvline(prev, color=NA_, ls='--', lw=1.2, label=f'Modelo sin capacidad predictiva (prevalencia = {c(prev)})')
ax.set_yticks(range(len(orden))); ax.set_yticklabels([NOM[m] for m in orden])
ax.set_xlim(0, 0.26); ax.xaxis.set_major_formatter(COMA)
ax.set_xlabel('PR-AUC en el conjunto de prueba (adimensional, 0 a 1)')
ax.set_title('Los cinco modelos tienen un PR-AUC parecido y unas 4 veces la prevalencia;\nsus intervalos de confianza se superponen', loc='left', fontsize=9.5)
ax.legend(fontsize=7, frameon=False, loc='upper center', bbox_to_anchor=(0.45, -0.17), ncol=3)
fig.text(0, -0.15, 'Fuente: resultados/D_prueba.csv y resultados/y_test.npy (src/modelado.py, etapa D) · Script: src/B6_generar_figuras.py · '
         'Datos: ENDES 2021-2025 (INEI), n = 17 282 mujeres de prueba, 708 casos', fontsize=6.5, color='0.35')
plt.savefig('figuras/B6_fig1.png'); plt.close()

# ---------------- Figura 2
df = pd.read_csv('datos/procesados/datos_procesados.csv', na_values='NA')
fig, ax = plt.subplots(1, 2, figsize=(7.6, 3.2))
for a, var, unidad, bins in [(ax[0], 'edad', 'Edad (años)', np.arange(18, 99, 3)), (ax[1], 'imc', 'Índice de masa corporal (kg/m²)', np.arange(12, 61, 1.5))]:
    for k, col, et in [(0, GR, 'No reporta diabetes'), (1, AZ, 'Reporta diabetes')]:
        x = df.loc[df.diabetes == k, var].dropna()
        a.hist(x, bins=bins, density=True, alpha=0.55, color=col, label=f'{et} (n = {len(x):,}; mediana {c(x.median(), 1)})'.replace(',', ' ', 1))
        a.axvline(x.median(), color=col, lw=1.2, ls='--')
    a.set_xlabel(unidad); a.set_ylabel('Densidad (proporción por unidad)'); a.xaxis.set_major_formatter(COMA); a.yaxis.set_major_formatter(COMA)
    a.legend(fontsize=6.8, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.24))
ax[0].set_title('a) Edad', loc='left', fontsize=9); ax[1].set_title('b) IMC', loc='left', fontsize=9)
fig.suptitle('Las mujeres que reportan diabetes son mayores y tienen algo más de IMC, pero las distribuciones se superponen',
             x=0.01, ha='left', fontsize=9.5)
fig.text(0, 0.0, 'Fuente: datos/procesados/datos_procesados.csv (src/B5_preparar_analizar.py ← src/A_integrar_crudos.py ← zips ENDES del INEI en datos/crudos/) · '
         'Script: src/B6_generar_figuras.py · Líneas discontinuas: medianas', fontsize=6.5, color='0.35')
plt.tight_layout(); plt.savefig('figuras/B6_fig2.png'); plt.close()
print('Figuras guardadas en figuras/B6_fig1.png y figuras/B6_fig2.png')
