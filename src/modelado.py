"""Modelado — tesis diabetes reportada ENDES 2021-2025.
Etapas: A ajuste de hiperparámetros (CV 5), B estrategias de desbalance (CV 5x2),
C comparación entre modelos (t corregida de Nadeau-Bengio), D evaluación en prueba,
E SHAP, F modelo base vs ampliado."""
import json, time, warnings, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, RepeatedStratifiedKFold, ParameterGrid
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, roc_auc_score, brier_score_loss, precision_recall_fscore_support, confusion_matrix, accuracy_score
from sklearn.base import clone
from imblearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTENC
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier
from scipy import stats
warnings.filterwarnings('ignore')
OUT = 'resultados'; os.makedirs(OUT, exist_ok=True)
SEED = 42
t0 = time.time()
def log(*a):
    print(f'[{time.time()-t0:7.0f}s]', *a, flush=True)

df = pd.read_csv('datos/procesados/datos_procesados.csv', na_values='NA')
y = df['diabetes'].values
NUM_B = ['edad', 'imc']; CAT_B = ['hipertension', 'tabaco', 'alcohol', 'educacion', 'riqueza']
NUM_G = ['altitud']; CAT_G = ['area', 'region_natural']
SETS = {'base': (NUM_B, CAT_B), 'ampliado': (NUM_B + NUM_G, CAT_B + CAT_G)}

X = df[NUM_B + NUM_G + CAT_B + CAT_G]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.20, stratify=y, random_state=SEED)
log('train', Xtr.shape, ytr.mean().round(4), 'test', Xte.shape, yte.mean().round(4))
pos_w = (ytr == 0).sum() / (ytr == 1).sum()

from comun import make_pipe as _make_pipe
def make_pipe(model, params, strategy, varset):
    return _make_pipe(model, params, strategy, varset, pos_w)

GRIDS = {
    'LR':   {'C': [0.01, 0.1, 1, 10]},
    'RF':   {'max_depth': [8, 12, None], 'min_samples_leaf': [20, 50]},
    'XGB':  {'n_estimators': [300, 600], 'max_depth': [3, 5], 'learning_rate': [0.03]},
    'LGBM': {'n_estimators': [300, 600], 'num_leaves': [15, 31], 'learning_rate': [0.03], 'min_child_samples': [50]},
    'CAT':  {'depth': [4, 6], 'learning_rate': [0.03, 0.1]},
}
NOMBRE = {'LR': 'Regresión Logística', 'RF': 'Random Forest', 'XGB': 'XGBoost', 'LGBM': 'LightGBM', 'CAT': 'CatBoost'}

def cv_eval(pipe, Xd, yd, cv):
    rows, oof = [], np.zeros(len(yd)); cnt = np.zeros(len(yd))
    for k, (a, b) in enumerate(cv.split(Xd, yd)):
        m = clone(pipe).fit(Xd.iloc[a], yd[a])
        p = m.predict_proba(Xd.iloc[b])[:, 1]
        oof[b] += p; cnt[b] += 1
        rows.append({'fold': k, 'pr_auc': average_precision_score(yd[b], p), 'roc_auc': roc_auc_score(yd[b], p), 'brier': brier_score_loss(yd[b], p)})
    return pd.DataFrame(rows), oof / np.maximum(cnt, 1)

# ---------------- A. Ajuste de hiperparámetros (CV estratificada 5, sin remuestreo, conjunto ampliado)
cv5 = StratifiedKFold(5, shuffle=True, random_state=SEED)
best_params, tuning = {}, []
for m, g in GRIDS.items():
    best = (-1, None)
    for prm in ParameterGrid(g):
        r, _ = cv_eval(make_pipe(m, prm, 'ninguna', 'ampliado'), Xtr, ytr, cv5)
        s = r['pr_auc'].mean(); tuning.append({'modelo': m, 'params': prm, 'pr_auc': s, 'sd': r['pr_auc'].std()})
        if s > best[0]: best = (s, prm)
    best_params[m] = best[1]; log('A', m, best[1], round(best[0], 4))
json.dump({'best_params': best_params, 'tuning': tuning}, open(f'{OUT}/A_tuning.json', 'w'), indent=1, default=str)

# ---------------- B. Estrategias de desbalance (CV estratificada 5x2)
cv52 = RepeatedStratifiedKFold(n_splits=5, n_repeats=2, random_state=SEED)
B = {}
for m in GRIDS:
    for st in ['ninguna', 'ponderacion', 'smotenc']:
        r, oof = cv_eval(make_pipe(m, best_params[m], st, 'ampliado'), Xtr, ytr, cv52)
        B[(m, st)] = (r, oof); log('B', m, st, r[['pr_auc', 'roc_auc', 'brier']].mean().round(4).to_dict())
resB = pd.DataFrame([{'modelo': m, 'estrategia': st, **{f'{k}_media': v[0][k].mean() for k in ['pr_auc', 'roc_auc', 'brier']},
                      **{f'{k}_de': v[0][k].std() for k in ['pr_auc', 'roc_auc', 'brier']}} for (m, st), v in B.items()])
resB.to_csv(f'{OUT}/B_estrategias.csv', index=False)
best_st = {m: resB[resB.modelo == m].sort_values(['pr_auc_media', 'brier_media'], ascending=[False, True]).iloc[0]['estrategia'] for m in GRIDS}
log('mejor estrategia', best_st)

# ---------------- C. Comparación con la t corregida de Nadeau y Bengio (2003)
n_tr = len(ytr) * 4 / 5; n_te = len(ytr) / 5
def t_corr(d):
    d = np.asarray(d); J = len(d); m = d.mean(); v = d.var(ddof=1)
    t = m / np.sqrt((1 / J + n_te / n_tr) * v); p = 2 * stats.t.sf(abs(t), J - 1)
    return m, t, p
C = []
lr_folds = B[('LR', best_st['LR'])][0]['pr_auc'].values
for m in GRIDS:
    f = B[(m, best_st[m])][0]
    row = {'modelo': m, 'estrategia': best_st[m], 'pr_auc': f.pr_auc.mean(), 'pr_auc_de': f.pr_auc.std(), 'roc_auc': f.roc_auc.mean(),
           'roc_auc_de': f.roc_auc.std(), 'brier': f.brier.mean(), 'brier_de': f.brier.std()}
    if m != 'LR':
        d, t, p = t_corr(f.pr_auc.values - lr_folds); row.update({'dif_vs_LR': d, 't': t, 'p': p})
    C.append(row)
resC = pd.DataFrame(C); resC.to_csv(f'{OUT}/C_comparacion_cv.csv', index=False); log('C\n', resC.round(4).to_string())
mejor = resC.sort_values(['pr_auc', 'brier'], ascending=[False, True]).iloc[0]['modelo']; log('mejor modelo', mejor)

# ---------------- D. Evaluación en el conjunto de prueba
D, probs, finales = [], {}, {}
rng = np.random.default_rng(SEED)
for m in GRIDS:
    pipe = make_pipe(m, best_params[m], best_st[m], 'ampliado').fit(Xtr, ytr); finales[m] = pipe
    p = pipe.predict_proba(Xte)[:, 1]; probs[m] = p
    oof = B[(m, best_st[m])][1]
    # umbral que maximiza F1 en las predicciones fuera de pliegue del entrenamiento
    ths = np.linspace(0.01, 0.99, 197)
    f1s = [precision_recall_fscore_support(ytr, (oof >= t).astype(int), average='binary', zero_division=0)[2] for t in ths]
    th = ths[int(np.argmax(f1s))]
    pred = (p >= th).astype(int)
    pr, rc, f1, _ = precision_recall_fscore_support(yte, pred, average='binary', zero_division=0)
    tn, fp, fn, tp = confusion_matrix(yte, pred).ravel()
    D.append({'modelo': m, 'pr_auc': average_precision_score(yte, p), 'roc_auc': roc_auc_score(yte, p), 'brier': brier_score_loss(yte, p),
              'umbral': th, 'exactitud': accuracy_score(yte, pred), 'precision': pr, 'sensibilidad': rc, 'especificidad': tn / (tn + fp),
              'f1': f1, 'tp': tp, 'fp': fp, 'fn': fn, 'tn': tn})
resD = pd.DataFrame(D)
# IC bootstrap del PR-AUC en prueba y de la diferencia mejor - LR
B_N = 1000; boots = {m: [] for m in GRIDS}; dif = []
for _ in range(B_N):
    i = rng.integers(0, len(yte), len(yte))
    if yte[i].sum() == 0: continue
    for m in GRIDS: boots[m].append(average_precision_score(yte[i], probs[m][i]))
    dif.append(boots[mejor][-1] - boots['LR'][-1])
resD['pr_auc_ic_inf'] = [np.percentile(boots[m], 2.5) for m in resD.modelo]
resD['pr_auc_ic_sup'] = [np.percentile(boots[m], 97.5) for m in resD.modelo]
resD.to_csv(f'{OUT}/D_prueba.csv', index=False); log('D\n', resD.round(4).to_string())
json.dump({'mejor': mejor, 'dif_mejor_LR_prueba': float(np.mean(dif)), 'dif_ic': [float(np.percentile(dif, 2.5)), float(np.percentile(dif, 97.5))],
           'best_st': best_st, 'prev_train': float(ytr.mean()), 'prev_test': float(yte.mean()), 'n_train': int(len(ytr)), 'n_test': int(len(yte))},
          open(f'{OUT}/D_resumen.json', 'w'), indent=1)
np.save(f'{OUT}/probs_test.npy', probs); np.save(f'{OUT}/y_test.npy', yte)

# ---------------- F. Modelo base vs ampliado (mejor modelo y LR), CV 5x2 y prueba
F = []
for m in sorted({mejor, 'LR'}):
    rb, _ = cv_eval(make_pipe(m, best_params[m], best_st[m], 'base'), Xtr, ytr, cv52)
    ra = B[(m, best_st[m])][0]
    d, t, p = t_corr(ra.pr_auc.values - rb.pr_auc.values)
    pb = make_pipe(m, best_params[m], best_st[m], 'base').fit(Xtr[NUM_B + CAT_B], ytr).predict_proba(Xte[NUM_B + CAT_B])[:, 1]
    dd = []
    for _ in range(B_N):
        i = rng.integers(0, len(yte), len(yte)); dd.append(average_precision_score(yte[i], probs[m][i]) - average_precision_score(yte[i], pb[i]))
    F.append({'modelo': m, 'pr_auc_base_cv': rb.pr_auc.mean(), 'pr_auc_ampl_cv': ra.pr_auc.mean(), 'roc_base_cv': rb.roc_auc.mean(),
              'roc_ampl_cv': ra.roc_auc.mean(), 'brier_base_cv': rb.brier.mean(), 'brier_ampl_cv': ra.brier.mean(),
              'dif_cv': d, 't': t, 'p': p, 'pr_auc_base_test': average_precision_score(yte, pb), 'pr_auc_ampl_test': average_precision_score(yte, probs[m]),
              'dif_test': float(np.mean(dd)), 'dif_test_ic_inf': np.percentile(dd, 2.5), 'dif_test_ic_sup': np.percentile(dd, 97.5)})
resF = pd.DataFrame(F); resF.to_csv(f'{OUT}/F_base_vs_ampliado.csv', index=False); log('F\n', resF.round(4).to_string())

# ---------------- E. SHAP del mejor modelo
import shap
pipe = finales[mejor]
Xt_te = pipe.named_steps['enc'].transform(pipe.named_steps['imp'].transform(Xte))
num, cat = SETS['ampliado']; cols = num + cat
names = ([f'region_natural_{int(c)}' for c in pipe.named_steps['enc'].named_transformers_['reg'].categories_[0]] +
         [c for c in cols if c != 'region_natural'])
if mejor == 'LR':
    names = names[:4] + [c for c in cols if c != 'region_natural']  # no usado si LR
sub = np.random.default_rng(SEED).choice(len(Xt_te), 5000, replace=False)
clf = pipe.named_steps['clf']
expl = shap.TreeExplainer(clf)
sv = expl.shap_values(Xt_te[sub])
if isinstance(sv, list): sv = sv[1]
if sv.ndim == 3: sv = sv[:, :, 1]
S = pd.DataFrame(sv, columns=names); Xs = pd.DataFrame(Xt_te[sub], columns=names)
S.to_csv(f'{OUT}/E_shap_values.csv', index=False); Xs.to_csv(f'{OUT}/E_shap_X.csv', index=False)
grp = S.abs().mean()
grp_g = grp.groupby(lambda c: 'region_natural' if c.startswith('region_natural') else c).sum().sort_values(ascending=False)
grp_g.to_csv(f'{OUT}/E_shap_importancia.csv'); log('E\n', grp_g.round(4).to_string())
# ---------------- G. Ajuste del umbral según el objetivo (mismo modelo, sin reentrenar)
G = []
for m in ['XGB', mejor]:
    oof = B[(m, best_st[m])][1]; p = probs[m]
    for meta in [0.50, 0.60, 0.70, 0.80]:
        ths = np.sort(np.unique(np.round(oof, 5)))[::-1]
        th = next(t for t in ths if ((oof >= t) & (ytr == 1)).sum() / (ytr == 1).sum() >= meta)   # umbral elegido en el entrenamiento
        pred = (p >= th).astype(int)
        tn, fp, fn, tp = confusion_matrix(yte, pred).ravel()
        G.append({'modelo': m, 'sens_objetivo': meta, 'umbral': th, 'sensibilidad': tp / (tp + fn), 'especificidad': tn / (tn + fp),
                  'precision': tp / (tp + fp), 'marcadas_pct': (tp + fp) / len(yte), 'tp': tp, 'fp': fp, 'fn': fn, 'tn': tn})
resG = pd.DataFrame(G); resG.to_csv(f'{OUT}/G_umbrales.csv', index=False); log('G\n', resG.round(4).to_string())
log('FIN')
