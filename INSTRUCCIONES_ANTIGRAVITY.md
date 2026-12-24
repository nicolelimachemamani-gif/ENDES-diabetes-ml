# Instrucciones para Antigravity – subir el examen SIS233 a GitHub

Dec 23, 2026

## Antes de empezar

El agente puede hacer los comandos, pero estas cinco cosas son tuyas y van primero.

1. Ten tu cuenta de GitHub con la sesión iniciada en el navegador y anota tu usuario.
2. En github.com crea un repositorio **vacío** y **público** llamado `ENDES-diabetes-ml`: sin README, sin .gitignore y sin licencia, porque ya vienen en la carpeta.
3. Termina tus pasos personales en la carpeta: la captura `evidencias/B1_verificacion.png`, tus horas en `B4_ejecucion_limpia.md` y la revisión de `B8_declaracion_IA.md`.
4. Copia el `manifest.py` del profesor a la raíz de `ENDES-diabetes-ml`. Si no lo tienes todavía, el agente se salta ese paso y te lo avisa.
5. En Antigravity abre la carpeta `ENDES-diabetes-ml` (File → Open Folder), no la carpeta de arriba que tiene `LEEME_PRIMERO.md`.

Cuando Git pida usuario y contraseña al hacer `git push`, escríbelos tú en la ventana que abra Git o en el navegador. No le pases tu contraseña ni tu token al agente por el chat.

## Instrucción para pegar en Antigravity

Cambia antes los tres datos entre corchetes: tu usuario de GitHub, tu correo de GitHub y el nombre que va en los commits. Luego copia todo el bloque y pégalo en el chat del agente.

```markdown
Estás en la carpeta ENDES-diabetes-ml, un repositorio git ya iniciado (rama master) de un examen universitario.
Tu tarea es subirlo a GitHub y darme los enlaces de las evidencias. Sigue estos pasos en orden y
muéstrame la salida de cada comando.

Datos:
- Usuario de GitHub: [TU_USUARIO]
- Correo de GitHub: [TU_CORREO]
- Nombre para los commits: [NOMBRE COMPLETO]
- Repositorio remoto (ya creado, vacío y público): https://github.com/[TU_USUARIO]/ENDES-diabetes-ml

Reglas que no puedes romper:
- No modifiques, muevas ni borres nada dentro de datos/crudos/ (son los datos originales del INEI).
- No cambies el contenido de los archivos de evidencias/ salvo lo que diga el paso 6.
- No uses git push --force, git reset --hard, git rebase ni borres commits o etiquetas.
- No subas .venv/ ni archivos que estén en .gitignore.
- Si un paso falla, detente, muéstrame el error y no intentes otro camino sin preguntarme.
- Si git pide usuario, contraseña o token, déjame escribirlo a mí; no me los pidas por el chat.

Pasos:
1. Revisa el estado: git status, git log --oneline -5 y git remote -v.
2. Configura el autor solo en este repositorio:
   git config user.name "[NOMBRE COMPLETO]"
   git config user.email "[TU_CORREO]"
3. Comprueba que existan evidencias/B1_verificacion.png y los 30 archivos B1_ a B9_ en evidencias/.
   Si falta alguno, dime cuál y sigue con los demás pasos.
4. Si existe manifest.py en la raíz, ejecuta: python -I manifest.py evidencias
   y dime qué archivo generó. Si no existe, avísame y sigue.
5. Comprueba que ningún archivo que se va a subir pese más de 100 MB (límite de GitHub).
6. Agrega la URL del repositorio donde dice PENDIENTE en estos dos lugares, sin tocar nada más:
   - evidencias/B3_plan_proteccion_datos.md, fila "Repositorio"
   - README.md, en una línea nueva al inicio: "Repositorio: https://github.com/[TU_USUARIO]/ENDES-diabetes-ml"
7. Haz el commit: git add -A y git commit -m "Evidencias finales del examen SIS233"
8. Conecta el remoto, solo si git remote -v no mostró ninguno:
   git remote add origin https://github.com/[TU_USUARIO]/ENDES-diabetes-ml.git
9. Sube: git push -u origin master
10. Crea y sube la etiqueta que congela la versión entregada:
    git tag examen-final
    git push origin examen-final
11. Dame una tabla con estos enlaces armados con la etiqueta examen-final, uno por fila:
    - Repositorio: https://github.com/[TU_USUARIO]/ENDES-diabetes-ml/tree/examen-final
    - Carpeta de evidencias: .../tree/examen-final/evidencias
    - Datos crudos: .../tree/examen-final/datos/crudos
    - Un enlace por cada archivo de evidencias/ con la forma .../blob/examen-final/evidencias/NOMBRE
    - README: .../blob/examen-final/README.md
    - Script de integración: .../blob/examen-final/src/A_integrar_crudos.py
12. Abre en el navegador el enlace del repositorio y el de la carpeta de evidencias y confírmame que cargan
    sin iniciar sesión.
```

## Qué revisar cuando termine

Revisa tú mismo que el agente hizo lo que dice antes de copiar los enlaces a la hoja.

- [ ] El repositorio se abre en una ventana de incógnito sin iniciar sesión
- [ ] En `evidencias/` aparecen los 30 archivos y `B1_verificacion.png`
- [ ] En `datos/crudos/` están las 5 carpetas de año con sus 15 zips
- [ ] En la pestaña de commits el último es “Evidencias finales del examen SIS233” y aparece la etiqueta `examen-final`
- [ ] `git status` dice “nothing to commit, working tree clean”
- [ ] Los enlaces usan `examen-final`, no `master`
- [ ] Pegaste los enlaces en la hoja impresa y en el documento de enlaces de evidencias

Si el agente cambió algo que no estaba en los pasos, no hagas otro commit encima: avísame y lo revisamos. El .zip con el manifiesto se entrega igual, aparte de los enlaces.
