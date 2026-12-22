"""Funciones comunes: lectura de datos, conjuntos de variables y pipelines sin fuga de información."""
import warnings
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from imblearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTENC
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier
warnings.filterwarnings('ignore')

SEED = 42
PROCESADOS = 'datos/procesados/datos_procesados.csv'
NUM_B = ['edad', 'imc']; CAT_B = ['hipertension', 'tabaco', 'alcohol', 'educacion', 'riqueza']
NUM_G = ['altitud']; CAT_G = ['area', 'region_natural']
SETS = {'base': (NUM_B, CAT_B), 'ampliado': (NUM_B + NUM_G, CAT_B + CAT_G)}
VARS = NUM_B + NUM_G + CAT_B + CAT_G
# Hiperparámetros elegidos en la etapa A de src/modelado.py (validación cruzada de 5 pliegues)
MEJORES = {'LR': {'C': 10}, 'XGB': {'n_estimators': 300, 'max_depth': 3, 'learning_rate': 0.03}}

def particion(df):
    """Partición estratificada 80/20 con semilla fija (la misma en todo el proyecto)."""
    y = df['diabetes'].values
    return train_test_split(df[VARS], y, test_size=0.20, stratify=y, random_state=SEED)

def make_pipe(model, params, strategy, varset, pos_w=1.0):
    num, cat = SETS[varset]
    imp = ColumnTransformer([('n', SimpleImputer(strategy='median'), num), ('c', SimpleImputer(strategy='most_frequent'), cat)])
    n_num = len(num); idx_region = None
    cols = num + cat
    enc = [('reg', OneHotEncoder(handle_unknown='ignore', sparse_output=False), [cols.index('region_natural')])] if 'region_natural' in cat else []
    rest = [i for i, c in enumerate(cols) if c != 'region_natural']
    if model == 'LR':
        nums = list(range(n_num))
        others = [i for i in rest if i >= n_num]
        enc2 = ColumnTransformer(enc + [('sc', StandardScaler(), nums), ('ot', 'passthrough', others)])
    else:
        enc2 = ColumnTransformer(enc + [('ot', 'passthrough', rest)])
    w = strategy == 'ponderacion'
    p = dict(params)
    if model == 'LR':
        clf = LogisticRegression(max_iter=2000, class_weight='balanced' if w else None, **p)
    elif model == 'RF':
        clf = RandomForestClassifier(n_estimators=300, n_jobs=2, random_state=SEED, class_weight='balanced' if w else None, **p)
    elif model == 'XGB':
        clf = XGBClassifier(subsample=0.8, colsample_bytree=0.8, tree_method='hist', n_jobs=2, random_state=SEED,
                            eval_metric='logloss', scale_pos_weight=pos_w if w else 1.0, **p)
    elif model == 'LGBM':
        clf = LGBMClassifier(subsample=0.8, subsample_freq=1, colsample_bytree=0.8, n_jobs=2, random_state=SEED, verbose=-1,
                             class_weight='balanced' if w else None, **p)
    elif model == 'CAT':
        clf = CatBoostClassifier(iterations=500, random_seed=SEED, verbose=0, thread_count=2,
                                 auto_class_weights='Balanced' if w else None, **p)
    steps = [('imp', imp)]
    if strategy == 'smotenc':
        steps.append(('sm', SMOTENC(categorical_features=list(range(n_num, n_num + len(cat))), random_state=SEED, k_neighbors=5)))
    steps += [('enc', enc2), ('clf', clf)]
    return Pipeline(steps)

