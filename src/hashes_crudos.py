"""Calcula el SHA-256 de cada archivo de datos/crudos/ y lo escribe en evidencias/B3_hashes_crudos.txt.
Uso: python src/hashes_crudos.py"""
import hashlib, os, datetime
lineas = [f'# SHA-256 de datos/crudos/ — generado {datetime.datetime.now().isoformat(timespec="seconds")}',
          '# formato: sha256  bytes  ruta']
for raiz, dirs, archivos in os.walk('datos/crudos'):
    dirs.sort()
    for a in sorted(archivos):
        r = os.path.join(raiz, a)
        h = hashlib.sha256()
        with open(r, 'rb') as f:
            for bloque in iter(lambda: f.read(1 << 20), b''): h.update(bloque)
        lineas.append(f'{h.hexdigest()}  {os.path.getsize(r)}  {r}')
os.makedirs('evidencias', exist_ok=True)
open('evidencias/B3_hashes_crudos.txt', 'w').write('\n'.join(lineas) + '\n')
print('\n'.join(lineas))
