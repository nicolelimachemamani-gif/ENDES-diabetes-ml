"""Bloque 5 — Preparación y análisis.
Lee la base integrada que genera src/A_integrar_crudos.py a partir de los zips del INEI en datos/crudos/
(datos/intermedios/base_2021_2025.csv; no la modifica), ordena el dataset en formato tidy, marca las anomalías con
columnas f_* (sin borrar filas), escribe en datos/procesados/ con su bitácora y luego:
  1) Análisis principal (OE2/H2): diferencia de PR-AUC entre XGBoost y regresión logística
     (validación cruzada 5x2 con prueba t corregida de Nadeau y Bengio + conjunto de prueba con bootstrap).
  2) Análisis complementario (OE3): razones de probabilidades (OR) de la regresión logística con IC 95 %.
  3) Sensibilidad: el análisis principal repetido con tres decisiones de depuración alternativas.
Uso (desde la raíz del repositorio):  python src/B5_preparar_analizar.py
"""
import os, sys, re, time, hashlib, warnings
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import SEED, SETS, VARS, MEJORES, make_pipe, particion
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.metrics import average_precision_score
from sklearn.base import clone
warnings.filterwarnings('ignore')

CRUDO = 'datos/intermedios/base_2021_2025.csv'   # generado por src/A_integrar_crudos.py
PROC = 'datos/procesados'; RES = 'resultados'
os.makedirs(PROC, exist_ok=True); os.makedirs(RES, exist_ok=True)
t0 = time.time()
BIT = []
def registrar(paso, desc, antes=None, despues=None, detalle=''):
    BIT.append({'n': len(BIT) + 1, 'paso': paso, 'descripcion': desc, 'filas_antes': antes, 'filas_despues': despues,
                'detalle': detalle, 'segundos': round(time.time() - t0, 1)})
    print(f'[{len(BIT):02d}] {paso}: {desc}' + (f' ({antes} -> {despues})' if antes is not None else '') + (f' | {detalle}' if detalle else ''), flush=True)

# ============================================================ 1. PREPARACIÓN
# Decisiones de depuración declaradas ANTES de ver los resultados (vienen del proyecto de tesis):
#  - "no sabe" (código 8) en hipertensión, tabaco y alcohol -> NA (se imputa dentro de la validación cruzada)
#  - IMC fuera de 12-60 kg/m² y peso/talla 999,9 -> NA (aplicado en la integración, src/A_integrar_crudos.py)
#  - Atípicos (MAD, umbral 2,5) en edad, IMC y altitud -> se MARCAN, no se borran
#  - No se excluye ninguna mujer en esta etapa: las exclusiones del proyecto (hombres, menores de 18,
#    "no sabe" en diabetes) se hicieron en la integración y están en datos/intermedios/bitacora_integracion.csv.
sha = hashlib.sha256(open(CRUDO, 'rb').read()).hexdigest()
crudo = pd.read_csv(CRUDO, dtype={'HHID': str})
registrar('P0 Lectura', f'Lectura de {CRUDO} (base integrada por src/A_integrar_crudos.py)', None, len(crudo), f'SHA-256 {sha[:16]}…')
df = crudo.copy(); n = len(df)

for v in ['HIPERTENSION', 'TABACO', 'ALCOHOL']:
    df[f'f_{v.lower()}_nosabe'] = (df[v] == 8).astype(int)
    df.loc[df[v] == 8, v] = np.nan
    df[v] = df[v].map({1: 1, 2: 0})
registrar('P1 Códigos 8', 'Código 8 ("no sabe") -> NA y marca f_*_nosabe; binarias 1/2 -> 1/0', n, len(df),
          ', '.join(f"{v}: {int(df[f'f_{v.lower()}_nosabe'].sum())}" for v in ['HIPERTENSION', 'TABACO', 'ALCOHOL']))

df['FACTOR'] = df['FACTOR'] / 1_000_000
df['f_factor_faltante'] = df['FACTOR'].isna().astype(int)
df['f_imc_faltante'] = df['IMC'].isna().astype(int)
registrar('P2 Factor e IMC', 'Factor de ponderación / 1 000 000; marca de IMC faltante', n, len(df),
          f"factor NA: {int(df['f_factor_faltante'].sum())}; IMC NA: {int(df['f_imc_faltante'].sum())}")

def mad_flag(x, k=2.5):
    med = x.median(); mad = 1.4826 * (x - med).abs().median()
    return ((x - med).abs() / mad > k).fillna(False).astype(int)
for v in ['EDAD', 'IMC', 'ALTITUD']:
    df[f'f_atipico_{v.lower()}'] = mad_flag(df[v])
registrar('P3 Atípicos', 'Atípicos por MAD (umbral 2,5) marcados en f_atipico_*; ninguna fila borrada', n, len(df),
          ', '.join(f"{v}: {int(df[f'f_atipico_{v.lower()}'].sum())}" for v in ['EDAD', 'IMC', 'ALTITUD']))

dup = int(df.duplicated(['HHID', 'AÑO']).sum()); assert dup == 0
df.insert(0, 'id_registro', df['AÑO'].astype(str) + '_' + df['HHID'].astype(str))
tidy = df.rename(columns={'HHID': 'hhid', 'AÑO': 'anio', 'DIABETES': 'diabetes', 'EDAD': 'edad', 'IMC': 'imc',
                          'HIPERTENSION': 'hipertension', 'TABACO': 'tabaco', 'ALCOHOL': 'alcohol', 'EDUCACION': 'educacion',
                          'RIQUEZA': 'riqueza', 'AREA': 'area', 'REGION_NATURAL': 'region_natural', 'DEPARTAMENTO': 'departamento',
                          'ALTITUD': 'altitud', 'FACTOR': 'factor_ponderacion', 'CONGLOMERADO': 'conglomerado', 'ESTRATO': 'estrato'})
tidy['imc'] = tidy['imc'].round(2); tidy['factor_ponderacion'] = tidy['factor_ponderacion'].round(6)
for c in ['hipertension', 'tabaco', 'alcohol']: tidy[c] = tidy[c].astype('Int64')
assert tidy['id_registro'].is_unique and all(re.fullmatch(r'[a-z_]+', c) for c in tidy.columns)
tidy.to_csv(f'{PROC}/datos_procesados.csv', index=False, na_rep='NA')
registrar('P4 Tidy', 'Una fila por mujer, una columna por variable; escrito en datos/procesados/datos_procesados.csv', n, len(tidy),
          f'{tidy.shape[1]} columnas; duplicados: {dup}; diabetes: {int(tidy.diabetes.sum())} ({tidy.diabetes.mean():.2%})')

# ============================================================ 2. ANÁLISIS PRINCIPAL
def pr_cv_diff(data, etiqueta):
    """Diferencia de PR-AUC XGBoost - RL en VC 5x2 sobre el entrenamiento + diferencia en la prueba (bootstrap)."""
    Xtr, Xte, ytr, yte = particion(data)
    cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=2, random_state=SEED)
    pipes = {m: make_pipe(m, MEJORES[m], 'ninguna', 'ampliado') for m in ['LR', 'XGB']}
    pr = {m: [] for m in pipes}
    for a, b in cv.split(Xtr, ytr):
        for m, p in pipes.items():
            f = clone(p).fit(Xtr.iloc[a], ytr[a])
            pr[m].append(average_precision_score(ytr[b], f.predict_proba(Xtr.iloc[b])[:, 1]))
    d = np.array(pr['XGB']) - np.array(pr['LR']); J = len(d); r = 1 / 4          # n_validación / n_entrenamiento en cada pliegue
    sd = d.std(ddof=1); se = np.sqrt((1 / J + r) * sd ** 2)
    t = d.mean() / se; p = 2 * stats.t.sf(abs(t), J - 1); q = stats.t.ppf(0.975, J - 1)
    sw = stats.shapiro(d)
    # prueba
    pt = {m: clone(pp).fit(Xtr, ytr).predict_proba(Xte)[:, 1] for m, pp in pipes.items()}
    rng = np.random.default_rng(SEED); bd = []
    for _ in range(1000):
        i = rng.integers(0, len(yte), len(yte))
        if yte[i].sum() == 0: continue
        bd.append(average_precision_score(yte[i], pt['XGB'][i]) - average_precision_score(yte[i], pt['LR'][i]))
    dt = average_precision_score(yte, pt['XGB']) - average_precision_score(yte, pt['LR'])
    return {'escenario': etiqueta, 'n_mujeres': len(data), 'n_casos': int(data.diabetes.sum()),
            'pr_auc_LR_vc': np.mean(pr['LR']), 'pr_auc_XGB_vc': np.mean(pr['XGB']),
            'dif_vc': d.mean(), 'dif_vc_ic_inf': d.mean() - q * se, 'dif_vc_ic_sup': d.mean() + q * se, 't_corregida': t, 'p': p,
            'd_cohen_pareado': d.mean() / sd, 'dif_relativa_pct': 100 * d.mean() / np.mean(pr['LR']),
            'shapiro_W': sw.statistic, 'shapiro_p': sw.pvalue,
            'dif_prueba': dt, 'dif_prueba_ic_inf': np.percentile(bd, 2.5), 'dif_prueba_ic_sup': np.percentile(bd, 97.5),
            'supera_meta_0_02_vc': bool(d.mean() >= 0.02)}

princ = pr_cv_diff(tidy, 'S0 principal: imputación mediana/moda dentro del pipeline; atípicos conservados')
registrar('A1 Principal', 'XGBoost vs RL: VC 5x2 con t corregida y prueba con bootstrap', detalle=
          f"dif VC {princ['dif_vc']:.4f} [{princ['dif_vc_ic_inf']:.4f}; {princ['dif_vc_ic_sup']:.4f}], p={princ['p']:.4f}")

# ============================================================ 3. ANÁLISIS COMPLEMENTARIO: OR de la regresión logística
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
Xtr, Xte, ytr, yte = particion(tidy)
Z = Xtr.copy()
for c in ['edad', 'imc', 'altitud']: Z[c] = Z[c].fillna(Xtr[c].median())
for c in ['hipertension', 'tabaco', 'alcohol', 'educacion', 'riqueza', 'area', 'region_natural']: Z[c] = Z[c].fillna(Xtr[c].mode()[0])
D = pd.DataFrame({'edad_10a': Z['edad'] / 10, 'imc_5': Z['imc'] / 5, 'altitud_1000m': Z['altitud'] / 1000,
                  'hipertension': Z['hipertension'], 'tabaco': Z['tabaco'], 'alcohol': Z['alcohol'],
                  'educacion': Z['educacion'], 'riqueza': Z['riqueza'], 'rural': (Z['area'] == 2).astype(int)})
for k, nom in [(2, 'resto_costa'), (3, 'sierra'), (4, 'selva')]: D[f'region_{nom}'] = (Z['region_natural'] == k).astype(int)
D = D.astype(float)
mod = sm.Logit(ytr, sm.add_constant(D)).fit(disp=0)
ci = mod.conf_int()
OR = pd.DataFrame({'variable': D.columns, 'OR': np.exp(mod.params[D.columns]).values,
                   'OR_ic_inf': np.exp(ci.loc[D.columns, 0]).values, 'OR_ic_sup': np.exp(ci.loc[D.columns, 1]).values,
                   'p': mod.pvalues[D.columns].values})
vif = [variance_inflation_factor(sm.add_constant(D).values, i + 1) for i in range(D.shape[1])]
OR['VIF'] = vif
# Box-Tidwell: linealidad del logit en edad e IMC (término x*ln x)
bt = D.copy(); bt['edad_ln'] = Z['edad'] * np.log(Z['edad']); bt['imc_ln'] = Z['imc'] * np.log(Z['imc'])
mbt = sm.Logit(ytr, sm.add_constant(bt)).fit(disp=0)
epv = int(ytr.sum()) / D.shape[1]
sup = {'eventos_por_variable': epv, 'VIF_max': max(vif), 'box_tidwell_p_edad': mbt.pvalues['edad_ln'], 'box_tidwell_p_imc': mbt.pvalues['imc_ln']}
registrar('A2 OR', 'Regresión logística (statsmodels) con OR e IC 95 % por variable; supuestos: EPV, VIF y Box-Tidwell', detalle=
          f"EPV={epv:.0f}; VIF máx={max(vif):.2f}; Box-Tidwell p edad={sup['box_tidwell_p_edad']:.3g}, IMC={sup['box_tidwell_p_imc']:.3g}")

filas = [{'analisis': 'Principal (OE2/H2)', 'estimando': 'Diferencia de PR-AUC XGBoost - RL, validación cruzada 5x2',
          'estimacion': princ['dif_vc'], 'ic95_inf': princ['dif_vc_ic_inf'], 'ic95_sup': princ['dif_vc_ic_sup'],
          'tamano_efecto': f"d de Cohen pareado = {princ['d_cohen_pareado']:.2f}; mejora relativa = {princ['dif_relativa_pct']:.1f} %",
          'estadistico': f"t corregida (Nadeau-Bengio, gl=9) = {princ['t_corregida']:.2f}", 'p': princ['p'],
          'supuestos': f"Normalidad de las 10 diferencias: Shapiro-Wilk W={princ['shapiro_W']:.3f}, p={princ['shapiro_p']:.3f}; dependencia entre pliegues corregida con la varianza de Nadeau-Bengio"},
         {'analisis': 'Principal (OE2/H2)', 'estimando': 'Diferencia de PR-AUC XGBoost - RL, conjunto de prueba (n=17 282)',
          'estimacion': princ['dif_prueba'], 'ic95_inf': princ['dif_prueba_ic_inf'], 'ic95_sup': princ['dif_prueba_ic_sup'],
          'tamano_efecto': f"mejora relativa = {100 * princ['dif_prueba'] / (princ['pr_auc_LR_vc']):.1f} % (referencia: RL)",
          'estadistico': 'Bootstrap pareado, 1 000 remuestreos (percentil)', 'p': np.nan,
          'supuestos': 'Bootstrap no asume normalidad; observaciones independientes (una mujer por hogar y edición)'}]
for _, r in OR.iterrows():
    filas.append({'analisis': 'Complementario (OE3)', 'estimando': f"OR regresión logística: {r['variable']}",
                  'estimacion': r['OR'], 'ic95_inf': r['OR_ic_inf'], 'ic95_sup': r['OR_ic_sup'],
                  'tamano_efecto': f"OR = {r['OR']:.2f} (el OR es el tamaño del efecto)", 'estadistico': 'Wald', 'p': r['p'],
                  'supuestos': f"VIF = {r['VIF']:.2f}; EPV = {epv:.0f}; Box-Tidwell p edad = {sup['box_tidwell_p_edad']:.3g}, p IMC = {sup['box_tidwell_p_imc']:.3g}"})
pd.DataFrame(filas).to_csv(f'{RES}/B5_resultados.csv', index=False)

# ============================================================ 4. SENSIBILIDAD
esc = [princ]
cc = tidy.dropna(subset=VARS)
esc.append(pr_cv_diff(cc, 'S1 casos completos: se excluyen mujeres con algún predictor faltante (en vez de imputar)'))
sin_at = tidy[tidy['f_atipico_imc'] == 0]
esc.append(pr_cv_diff(sin_at, 'S2 sin atípicos de IMC: se excluyen las marcadas por MAD (umbral 2,5)'))
estr = tidy.copy(); estr.loc[(estr['imc'] < 15) | (estr['imc'] > 50), 'imc'] = np.nan
esc.append(pr_cv_diff(estr, 'S3 rango de IMC más estricto: 15-50 kg/m² (fuera -> NA e imputación)'))
sens = pd.DataFrame(esc)
sens['conclusion_cambia'] = sens.apply(lambda r: 'No' if (r['dif_vc'] > 0) == (princ['dif_vc'] > 0) and (r['p'] < 0.05) == (princ['p'] < 0.05)
                                       and r['supera_meta_0_02_vc'] == princ['supera_meta_0_02_vc'] else 'Sí', axis=1)
sens.to_csv(f'{RES}/B5_sensibilidad.csv', index=False)
registrar('A3 Sensibilidad', 'Análisis principal repetido con 3 decisiones de depuración alternativas', detalle=
          '; '.join(f"{r['escenario'][:2]}: dif {r['dif_vc']:.4f}, p={r['p']:.3f}, cambia={r['conclusion_cambia']}" for _, r in sens.iterrows()))
# Bitácora completa del dato crudo al resultado: primero la integración (src/A_integrar_crudos.py), luego esta etapa
bit_int = pd.read_csv('datos/intermedios/bitacora_integracion.csv').assign(script='src/A_integrar_crudos.py')
bit_b5 = pd.DataFrame(BIT).assign(script='src/B5_preparar_analizar.py')
bit = pd.concat([bit_int, bit_b5], ignore_index=True)
bit['n'] = range(1, len(bit) + 1)
bit[['n', 'script', 'paso', 'descripcion', 'filas_antes', 'filas_despues', 'detalle', 'segundos']].to_csv(
    f'{PROC}/bitacora.csv', index=False)
print(pd.DataFrame(filas)[['estimando', 'estimacion', 'ic95_inf', 'ic95_sup', 'p']].round(4).to_string())
print(sens[['escenario', 'n_mujeres', 'dif_vc', 'dif_vc_ic_inf', 'dif_vc_ic_sup', 'p', 'dif_prueba', 'conclusion_cambia']].round(4).to_string())
print(sup)
