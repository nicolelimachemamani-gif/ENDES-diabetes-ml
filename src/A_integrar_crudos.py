"""Paso A — Del dato crudo del INEI a la base integrada.
Lee los zips originales de la ENDES en datos/crudos/<año>/ (módulos 1629 hogar, 1630 vivienda y 1640 salud),
SIN modificarlos: los descomprime en una copia de trabajo (datos/intermedios/_trabajo/, se puede borrar).
Une CSALUD01 con RECH0, RECH23 y RECH1, aplica los criterios de inclusión del proyecto y escribe:
  datos/intermedios/base_2021_2025.csv        base integrada (una fila por mujer y edición)
  datos/intermedios/bitacora_integracion.csv  cada paso con filas antes y después
  datos/intermedios/anomalias_integracion.csv cada anomalía con su diagnóstico y la acción tomada
Es el mismo código de la Parte A de notebooks/1_Procesamiento_ENDES_2021_2025.ipynb, pasado a script.
Uso (desde la raíz del repositorio):  python src/A_integrar_crudos.py
"""
import os, re, glob, shutil, zipfile, hashlib, time
import numpy as np, pandas as pd

CRUDOS = 'datos/crudos'
INTER = 'datos/intermedios'
TRABAJO = os.path.join(INTER, '_trabajo')
AÑOS = [2021, 2022, 2023, 2024, 2025]
os.makedirs(INTER, exist_ok=True)
t0 = time.time()
BITACORA, ANOMALIAS = [], []


def registrar(paso, descripcion, antes=None, despues=None, detalle=''):
    BITACORA.append({'n': len(BITACORA) + 1, 'paso': paso, 'descripcion': descripcion,
                     'filas_antes': antes, 'filas_despues': despues, 'detalle': detalle,
                     'segundos': round(time.time() - t0, 1)})
    print(f'[{len(BITACORA):02d}] {paso}: {descripcion}' + (f' ({antes} -> {despues})' if antes is not None else '')
          + (f' | {detalle}' if detalle else ''), flush=True)


def anomalia(variable, tipo, n, diagnostico, accion, justificacion, anio='Todos'):
    ANOMALIAS.append({'anio': anio, 'variable': variable, 'tipo': tipo, 'n_registros': int(n),
                      'diagnostico': diagnostico, 'accion': accion, 'justificacion': justificacion})


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, 'rb') as f:
        for bloque in iter(lambda: f.read(1 << 20), b''):
            h.update(bloque)
    return h.hexdigest()


def descomprimir(origen, destino):
    # Copia los zips a la carpeta de trabajo y abre también los zips anidados. Los originales no se tocan.
    if os.path.isdir(destino):
        shutil.rmtree(destino)
    os.makedirs(destino)
    for z in sorted(glob.glob(os.path.join(origen, '*.zip'))):
        shutil.copy2(z, destino)
    abiertos = set()
    while True:
        pend = [z for z in glob.glob(os.path.join(destino, '**', '*.zip'), recursive=True) if z not in abiertos]
        if not pend:
            break
        for z in pend:
            with zipfile.ZipFile(z) as f:
                f.extractall(os.path.splitext(z)[0])
            abiertos.add(z)


def buscar(carpeta, modulo):
    # Acepta los nombres RECH0.csv y RECH0_2023.csv (el nombre cambia según la edición).
    patron = re.compile(rf'^{modulo}(_\d{{4}})?\.CSV$', re.I)
    arch = sorted(f for f in glob.glob(os.path.join(carpeta, '**', '*'), recursive=True)
                  if patron.match(os.path.basename(f)))
    if not arch:
        raise FileNotFoundError(f'No se encontró {modulo} en {carpeta}')
    return arch[0]


COLUMNAS = {
    'CSALUD01': ['HHID', 'QSNUMERO', 'QSSEXO', 'QS23', 'QS109', 'QS102', 'QS200', 'QS206', 'QS900', 'QS901', 'PESO15_AMAS'],
    'RECH0':    ['HHID', 'HV024', 'HV025', 'HV040', 'HV021', 'HV022'],
    'RECH23':   ['HHID', 'SHREGION', 'HV270'],
    'RECH1':    ['HHID', 'HVIDX', 'HV106'],
}


def leer_modulo(carpeta, modulo, anio):
    ruta = buscar(carpeta, modulo)
    df = pd.read_csv(ruta, encoding='latin1', sep=None, engine='python', dtype=str)
    df.columns = df.columns.str.upper().str.strip()
    faltan = [c for c in COLUMNAS[modulo] if c not in df.columns]
    if faltan:
        raise KeyError(f'{anio} {modulo}: faltan columnas {faltan}. Revisar el diccionario de esa edición.')
    df = df[COLUMNAS[modulo]].copy()
    hhid_crudo = df['HHID'].astype(str)
    df['HHID'] = hhid_crudo.str.replace(' ', '', regex=False).str.lstrip('0')
    coma = 0
    for c in COLUMNAS[modulo]:
        if c == 'HHID':
            continue
        txt = df[c].astype(str).str.strip()
        coma += txt.str.contains(r'^\d+,\d+$', regex=True).sum()
        df[c] = pd.to_numeric(txt.str.replace(',', '.', regex=False), errors='coerce')
    return df, hhid_crudo, coma, os.path.basename(ruta)


def procesar_anio(anio):
    zips = sorted(glob.glob(os.path.join(CRUDOS, str(anio), '*.zip')))
    registrar('A0 Crudos', f'{anio}: {len(zips)} zips del INEI (solo lectura)',
              detalle='; '.join(f'{os.path.basename(z)} {sha256(z)[:12]}' for z in zips))
    carpeta = os.path.join(TRABAJO, str(anio))
    descomprimir(os.path.join(CRUDOS, str(anio)), carpeta)
    d, crudos, comas, nombres = {}, {}, {}, {}
    for m in COLUMNAS:
        d[m], crudos[m], comas[m], nombres[m] = leer_modulo(carpeta, m, anio)
    registrar('A1 Lectura', f'{anio}: lectura de módulos como texto', detalle=', '.join(nombres.values()))
    if any(not re.fullmatch(rf'{m}\.CSV', nombres[m], re.I) for m in nombres):
        anomalia('Nombres de archivo', 'Error de formato', 0, 'El nombre del archivo cambia según la edición (p. ej., RECH0_2023.csv)',
                 'Corrección', 'Búsqueda por patrón que acepta ambos nombres', anio)
    total_coma = sum(comas.values())
    if total_coma:
        anomalia('Peso, talla y factor', 'Error de formato', total_coma, 'Separador decimal con coma en esta edición',
                 'Corrección', 'Se reemplaza la coma por punto antes de convertir a número; sin esto los valores se pierden', anio)
        registrar('A2 Coma decimal', f'{anio}: {total_coma} valores con coma decimal convertidos a punto')

    s = d['CSALUD01']
    # Unión sin normalizar el HHID (diagnóstico del problema de ceros a la izquierda)
    sin_norm = s.assign(H=crudos['CSALUD01'].str.strip()).merge(
        d['RECH0'].assign(H=crudos['RECH0'].str.strip())[['H']], on='H', how='left', indicator=True)
    no_unidos = (sin_norm['_merge'] == 'left_only').sum()
    if no_unidos:
        anomalia('HHID', 'Error de formato', no_unidos, 'Identificador del hogar con ceros a la izquierda en unos módulos y sin ellos en otros',
                 'Corrección', 'Normalización del HHID (sin espacios ni ceros a la izquierda) en todos los módulos', anio)

    n0 = len(s)
    incompletos = s['QSSEXO'].isna().sum()
    anomalia('Cuestionario de salud', 'Faltante', incompletos, 'Entrevista de salud no completada (variables principales vacías)',
             'Exclusión justificada', 'No permite construir la variable objetivo; criterio de exclusión del proyecto', anio)
    m = s[(s['QSSEXO'] == 2) & (s['QS23'] >= 18)].copy()
    registrar('A3 Filtro', f'{anio}: mujeres de 18 años a más (criterio de inclusión)', n0, len(m))
    nosabe = (m['QS109'] == 8).sum()
    anomalia('QS109 diabetes', 'Faltante (no sabe)', nosabe, 'Respuesta "no sabe" (código 8) en la pregunta de diabetes',
             'Exclusión justificada', 'No permite asignar la clase 0 o 1', anio)
    antes = len(m)
    m = m[m['QS109'].isin([1, 2])].copy()
    m['DIABETES'] = (m['QS109'] == 1).astype(int)
    registrar('A4 Objetivo', f'{anio}: respuesta válida de diabetes y creación de DIABETES (1 = sí, 0 = no)', antes, len(m))

    for v, nom in [('QS900', 'peso'), ('QS901', 'talla')]:
        n999 = (m[v] >= 999).sum()
        anomalia(f'{v} {nom}', 'Faltante codificado', n999, 'Código 999,9: medición no realizada', 'Recodificado a NA',
                 'No es un valor real; conservar el registro y tratar como faltante', anio)
        m.loc[m[v] >= 999, v] = np.nan
    m['IMC'] = m['QS900'] / (m['QS901'] / 100) ** 2
    fuera = ((m['IMC'] < 12) | (m['IMC'] > 60)).sum()
    anomalia('IMC', 'Error de medición probable', fuera, 'IMC fuera del rango plausible 12-60 kg/m²', 'Recodificado a NA',
             'Valor biológicamente improbable; se conserva la mujer y se imputa luego', anio)
    m.loc[(m['IMC'] < 12) | (m['IMC'] > 60), 'IMC'] = np.nan
    registrar('A5 IMC', f'{anio}: 999,9 -> NA, cálculo del IMC y rango plausible 12-60',
              detalle=f'IMC faltante: {m["IMC"].isna().sum()}')

    antes = len(m)
    base = (m.merge(d['RECH0'], on='HHID', how='left', validate='m:1')
             .merge(d['RECH23'], on='HHID', how='left', validate='m:1')
             .merge(d['RECH1'], left_on=['HHID', 'QSNUMERO'], right_on=['HHID', 'HVIDX'], how='left', validate='1:1'))
    assert len(base) == antes, 'La unión duplicó registros'
    sin_par = base[['HV024', 'SHREGION', 'HV106']].isna().any(axis=1).sum()
    assert sin_par == 0, f'{anio}: {sin_par} registros sin emparejar tras la unión'
    base['AÑO'] = anio
    registrar('A6 Unión', f'{anio}: unión con RECH0, RECH23 (por HHID) y RECH1 (por HHID + número de persona)',
              antes, len(base), 'sin duplicados ni registros sin emparejar')
    return base


faltan = [a for a in AÑOS if not glob.glob(os.path.join(CRUDOS, str(a), '*.zip'))]
if faltan:
    raise SystemExit(f'Faltan los zips del INEI de {faltan} en {CRUDOS}/<año>/. Ver datos/crudos/LEEME.md')

partes = [procesar_anio(a) for a in AÑOS]
renombrar = {'QS23': 'EDAD', 'QS102': 'HIPERTENSION', 'QS200': 'TABACO', 'QS206': 'ALCOHOL', 'HV106': 'EDUCACION',
             'HV270': 'RIQUEZA', 'HV025': 'AREA', 'SHREGION': 'REGION_NATURAL', 'HV024': 'DEPARTAMENTO',
             'HV040': 'ALTITUD', 'PESO15_AMAS': 'FACTOR', 'HV021': 'CONGLOMERADO', 'HV022': 'ESTRATO'}
cols = ['HHID', 'AÑO', 'DIABETES', 'EDAD', 'IMC', 'HIPERTENSION', 'TABACO', 'ALCOHOL', 'EDUCACION', 'RIQUEZA',
        'AREA', 'REGION_NATURAL', 'DEPARTAMENTO', 'ALTITUD', 'FACTOR', 'CONGLOMERADO', 'ESTRATO']
integrada = pd.concat([p.rename(columns=renombrar)[cols] for p in partes], ignore_index=True)
salida = os.path.join(INTER, 'base_2021_2025.csv')
integrada.to_csv(salida, index=False)
registrar('A7 Integración', 'Unión de las cinco ediciones y selección de 17 columnas', None, len(integrada),
          f'{salida}; SHA-256 {sha256(salida)[:16]}; diabetes: {int(integrada.DIABETES.sum())}')
shutil.rmtree(TRABAJO)
pd.DataFrame(BITACORA).to_csv(os.path.join(INTER, 'bitacora_integracion.csv'), index=False)
pd.DataFrame(ANOMALIAS).to_csv(os.path.join(INTER, 'anomalias_integracion.csv'), index=False)
print('FIN integración', integrada.shape)
