# Aplicar una versión del BRD — la herramienta de las v5.63 a v5.99

> **Cómo usar este documento.** Es la memoria de CÓMO se aplica a `docs/BRD.md` una versión nueva desde un plan revisado, con las herramientas que se usaron en `agentesIA` entre el 27-09 y el 02-10-2026 (v5.63 a v5.99). Lo que rige sigue siendo `SKILL.md` (§11, «Cambios posteriores a la aprobación»). Antes vivían en las carpetas temporales de cada sesión (diez copias) y se buscaban a mano; desde el 02-10-2026 viven aquí. **Traen rutas absolutas de esa máquina** (`R` en `aplica_version.py` y `siguiente_id.py`): se adaptan antes de correrlos.

## Las piezas

- `aplica_version.py` — aplica UNA versión desde un plan JSON. El formato está en su cabecera (un plan real de ejemplo vive en la documentación del proyecto). Escribe el BRD, el historial (con el «decía» de cada edición de 25 o más caracteres), la cabecera, la fila del §19 (las filas que pasan de diez versiones se mudan al historial) y la evidencia. **Cada `viejo` debe aparecer UNA vez en todo el BRD y caer dentro de la fila del elemento que dice `id`; si no, no escribe nada.** Opciones del plan: `ediciones`, `nuevos`, `evidencia`, `notas_nuevas`, `mudar` (derogado que sale al historial), `revisados` (criterios abiertos y sin cambio) y `"archivo": "evidencia"` en una edición que cae en `BRD-evidencia.md`.
- `siguiente_id.py` — el siguiente ID libre por familia (mira definiciones y menciones en los tres archivos que definen IDs). Los IDs los asigna quien escribe en el BRD; nunca se reservan desde fuera.
- `restampa_<versión>.py` — sube la estampa «Al día con BRD» de los derivados que `docs-fresh` marca, con una nota que dice cómo se revisaron (tres notas según el documento: el que se corrigió y cuántos tramos, el que solo conserva relatos y el que no tuvo hallazgo). **Se escribe uno por versión:** el texto de la nota y la lista de documentos se adaptan; dos ejemplos (v5.99 y v5.107) viven en la documentación del proyecto.
- `plan_con_anclas.py` — ayudante para armar el plan sin retipear: `E(fila, id, ancla_inicial, ancla_final, nuevo)` extrae el `viejo` EXACTO del BRD entre dos anclas y comprueba que aparece una sola vez en todo el BRD y que no se pisa con otra edición (v5.107: 80 ediciones sin un `viejo` mal copiado). El plan se escribe en un `.py` que importa este y termina volcando el JSON.
- `derivados_con_anclas.py` — lo mismo para los documentos derivados: `D` reemplaza un tramo único del documento y `DD` uno idéntico que vive en dos líneas; `aplicar(escribir=True)` escribe.
- `cuadro_cierre.py` — cuenta los elementos de §1 a §15 por estado, una vez cada uno, con dos analizadores que se comparan; es el cuadro de cierre de `SKILL.md` §12 (los criterios, que no traen celda de estado, toman el del §16 con sus rangos expandidos).

## El orden

1. Armar el plan con los pares viejo/nuevo copiados del BRD. Cada fila del enrutador se abre antes con `python tools/elemento.py <ID> <ID>` (trae el vecindario; con 18 a 28 KB por par, se guarda al scratchpad y se lee por tramos).
   **Y antes de armar el plan se barre el propio BRD por las frases que la regla nueva vuelve falsas, con dos juegos de palabras, y cada elemento hallado entra al plan.** Las filas nombran los elementos que su autor vio: las tres de la v5.107 nombraban 12 y el barrido halló 33 más —criterios, estados de datos, reglas de factura, de alertas y de caída—. Se barren también las preguntas contrarias (qué otras frases dicen lo mismo con otras palabras), no solo la que la fila cita.
2. **Ensayo sin escribir:** `python aplica_version.py plan.json`. Para ensayar versiones en cadena, sobre una copia de los tres archivos: `BRD_ROOT=<carpeta con docs/>` (la variable cambia la raíz).
3. Releer sobre la copia los tramos largos que quedaron escritos, antes de tocar el BRD de verdad. Después `--escribir` y `python tools/docs-check.py`. **Si al releer se hallan más elementos, se revierten los dos archivos con `git checkout -- docs/BRD.md docs/BRD-historial.md` (están limpios al empezar) y se reaplica el plan ampliado:** así la fila del §19 y el historial quedan completos en una sola versión, en vez de parchar el BRD a mano después.
4. **Revisar a mano los criterios de lo que se tocó** (la regla que cambió y su criterio se miran juntos) y correr `python tools/cazador-obsoletos.py --relectura <versión>`: nombra, no compara significados.
5. `python tools/docs-fresh.py --lineas > <scratchpad>/fresh-lineas.txt` y **barrer los derivados por las frases corregidas, con dos juegos de palabras**, sin imprimir el resultado entero. Corregir lo que repita lo viejo; regenerar `requisitos.md` con `python tools/spec-requisitos.py docs/specs/<spec>`; re-estampar con la nota que dice cómo se revisó (no se sube una estampa sin decir qué se leyó).
6. Marcar las filas del enrutador como aplicadas (solo su celda «Origen»), `python tools/citas-verificadas.py`, `python tools/docs-gate.py`, commit por ruta y `git push origin main`.

## Trampas medidas (02-10-2026)

- **`prueba-rezagada.py` da verde de más:** su expresión de notas no reconoce «(v5.84, fila …)» —la versión seguida de coma, la forma usada desde la v5.50—. Medido con una copia: última versión 0 → 1 y histórico 40 → 271. Fila `DZ-C1` del enrutador; hasta que se arregle, los criterios se miran a mano.
- **`docs-fresh.py` no ve los `DA-EST` ni las notas `NT`:** para esos elementos se barre por frase en los derivados.
- Una nota de versión no se escribe dentro de un paréntesis en cursiva (`*(…)*`): el asterisco interior cierra la cursiva. Va fuera.
- En una fila del enrutador, una frase entre « » sobre un elemento `INV` no la puede comprobar `citas-verificadas.py` (busca en el §16 del BRD, no en la evidencia): va sin comillas.
- Una salida de más de ~3.000 palabras va al scratchpad, no a la conversación (tres barridos de 17 a 26 KB entraron igual el 02-10).
- El guardián solo deja escribir el BRD a la sesión donde el dueño lanzó la skill.

## Trampas medidas (03-10-2026, v5.107)

- **Bash: un heredoc con apóstrofes o `'''` revienta** con «unexpected EOF» y no escribe nada. Los scripts que llevan texto del BRD se escriben con la herramienta Write y se corren con `python`.
- **Fin de línea:** `docs/correcciones-brd-pendientes.md` está en CRLF; el BRD, el historial y los derivados, en LF. El script que agrega filas al enrutador detecta el fin de línea del archivo y lo respeta.
- **`frases-viejas.py` no marca nada** cuando los «decía» van al historial, que es lo que hace el aplicador: el barrido de los derivados es por frases, a mano, con dos juegos de palabras.
- **`docs-fresh` nombra un documento por CUALQUIER cita a un ID tocado** (28 en la v5.107; repetían lo viejo 14). La estampa sube con la nota que dice cuántos tramos se corrigieron y cuántas líneas nombró el control.
- **`decisiones-abiertas.py` clasifica una marca por sus primeros 200 caracteres:** el «se mide con …» de un `[A CALIBRAR]` va antes de esa marca o la cuenta como sin clasificar. Y dentro de una marca no van backticks (ya está en un code span).
- **La cacería profunda no corre en la aplicación de una versión:** el aviso de las 8 versiones se dice en el mensaje de cierre y se ofrece; no se lanza sola.

## Trampas medidas (06-10-2026, v5.117)

- **`mudar` exige que el elemento tenga su PROPIA fila en el §16, con la forma exacta `| ID | §N | `[ESTADO]` |`** y nada detrás. Una fila compartida (`| CA-283, CA-530, CA-573 | … |`), una con texto después del estado o un elemento que solo vive en un rango hacen fallar el `mudar`. Se arreglan antes, en el mismo plan, con una edición de `E()` que lleva `linea=` (el número de la fila del §16) e `id` «§16 Trazabilidad» —no es ID, así que el aplicador no revisa de quién es el tramo— y `historial=False`; el rango que lo daba por vigente suma el elemento a su «salvo …».
- **`cazador-obsoletos.py` (O2) marca la cita a un elemento `[ALCANCE FUTURO]`** si a 160 caracteres no aparece una de sus palabras de declaración («fuera de alcance», «alcance futuro», «derog…», «ya no rige»…): «cuando la telefonía entre al alcance» no basta. Se ve en la relectura de la versión, y se arregla revirtiendo y reaplicando el plan corregido.
- **La cifra del `resumen` (cuántas filas aplica la versión) se cuenta con `len()` sobre la lista del plan, nunca a ojo:** en la v5.117 el resumen dijo 28 y eran 30, y el encabezado del BRD se corrigió a mano después de escribir.

## Trampas medidas (06-10-2026, v5.119)

- **Reescribir una cláusula para un caso puede borrar en silencio otro que ella cubría.** El primer borrador de `RN-363` (8) hablaba solo del lead que quiere una hora, y la cláusula vieja cubría también al lead que el agente entrega sin agendar (`PR-ALT-001`): se vio al releer el vecindario, ya escrito el BRD, y hubo que revertir y reaplicar. Antes de reemplazar una cláusula se listan los casos que la vieja cubría —sus sujetos y sus condiciones— y se comprueba uno por uno que el texto nuevo los sigue cubriendo o los deroga diciéndolo.
- **La relectura de `cazador-obsoletos.py` no lista a los vecinos que también están tocados en esa versión** (`fuera()` resta los tocados): el elemento que la versión edita y además cita (aquí `RN-411`, `CA-552`, `INV-262`) no sale en las listas (a) ni (b). No es que falte la cita: se comprueba con `vecinos-brd.py`, que sí los trae.
- **Un `viejo` que solo se usa como ancla para AGREGAR texto detrás no es historia:** se le pone `historial=False`, o el historial guarda un «decía» idéntico al comienzo del texto nuevo.

## Trampas medidas (08-10-2026, v5.124)

- **La matriz del §16 copia la celda de estado de cada elemento.** Una frase que vive en esa cola (después de un `[CONFIRMADO: …]`) existe DOS veces en el BRD y el aplicador rechaza el `viejo` por no único. Se hacen dos ediciones con anclas que incluyen el comienzo de cada fila (`*(v5.82, fila DV-4)* | …` en el elemento; `| RN-432 | §5 | …` en el §16, con `linea=` y `historial=False`).
- **Las líneas de continuación de una nota `NT` y las notas de vocabulario sin ID (USUARIO, CUENTA, TURNO, PLATAFORMA) se editan con `E(..., linea=N)`:** el `id` es el ID de la nota o su título («Nota de vocabulario de USUARIO»); el aplicador sube por las líneas `>` hasta hallar su dueño.
- **`docs-fresh.py` imprime ~920 KB aunque no se le pida `--lineas`** (con `--lineas`, 2,5 MB): siempre a un archivo, y el resumen por documento se saca leyéndolo con un script.
- **Barrer una palabra sobre el BRD vivo (aquí «cliente», 532 apariciones):** se cuenta con dos instrumentos que deben coincidir (una expresión regular sobre las filas y `comun.definicion`), se descartan las que están en notas de versión, dentro de citas y ya calificadas, y las demás se leen en contexto por tramos de unos 12.000 caracteres. Antes de reemplazar se fija la política de lo que se deja: la palabra que ve la cuenta en pantalla (`RN-304`), las citas del dueño y de la industria, los usos que ya dicen de quién son y los que sí eran la cuenta; cada uno se verifica mirando quién es el sujeto, no por la palabra.
- **Una cifra que va a la nota de versión (§19 y cabecera) se cuenta con un script ANTES de escribir la meta.** En la v5.124 «33 más» eran 28: corregirla obligó a revertir y reaplicar, igual que dos detalles de redacción. **Después de `--escribir` se leen las líneas FINALES de cada ancla larga** —un espacio antes de un punto y coma y una frase mal colocada solo se vieron así, no en el diff de palabras.

## Trampas medidas (08-10-2026, v5.125)

- **El orden que funcionó cuando `prueba-rezagada.py` lista criterios sin leer:** aplicar → `cazador-obsoletos.py --relectura` y `prueba-rezagada.py` → leer los criterios que esta lista (en la v5.125, 38 de 63) → **revertir los tres archivos y reaplicar con ellos en `revisados`** → derivados → re-estampar → marcar las filas → la puerta. **La re-estampa de `BRD-evidencia.md` y `BRD-historial.md` va después del último aplicar:** el `git checkout` que revierte la versión revierte también su estampa, y `docs-fresh` los volvió a marcar. Un documento que cita alguno de los criterios sumados a `revisados` también se mira (aquí `insumos-por-documento.md`, con una sola cita).
- **`cazador-obsoletos.py` (O2) volvió a marcar una cláusula nueva** —«cuando la telefonía entre al alcance (`RE-011`)»—: la cita a un elemento `[ALCANCE FUTURO]` lleva «hoy fuera de alcance» a menos de 160 caracteres. Se vio en la relectura y se arregló revirtiendo y reaplicando, como en la v5.117.
- **`citas-verificadas.py` trata como cita toda frase entre « » de una fila del enrutador** y la busca en los elementos que la fila nombra. Las dos lecturas que una fila nombra para pedir la decisión del dueño no son citas del BRD: van sin comillas.
- **Una afirmación sobre lo que permite una plataforma se abre antes de escribirla.** La página de desarrolladores de Mercado Libre se baja con `curl -sL -A "Mozilla/5.0"` al scratchpad (200, ~207 KB; `WebFetch` recibe 403) y se pasa a texto con un script; así se comprobó que el vendedor puede eliminar una pregunta (`INV-265`). La fila de evidencia nueva entra por `evidencia` del plan, y el aplicador agrega su fila al §16.
- **Dos descuidos de lectura que pesaron en el chat:** listar el directorio PADRE del scratchpad vuelca cientos de carpetas de sesiones (22 KB); y un barrido de 30 coincidencias con ventanas de 210 caracteres pesó 13 KB. Se lista solo la carpeta propia y los barridos van con ventanas de 150 caracteres o menos y `--max` bajo.

## Trampas medidas (08-10-2026, v5.126)

- **Dos filas vivas del enrutador pueden pedir el mismo arreglo del mismo elemento** (`EB-39` y `EB-40` pedían completar el mismo paréntesis de `CA-437`). Se corrige una vez, con `fila="EB-39, EB-40"` en `E()` (el aplicador la escribe tal cual en la fila del §19), y se marcan las dos. Lo delata `citas-verificadas.py`: la cita entre « » de la otra fila ya no está en el elemento recién editado. Antes de armar el plan se mira qué otras filas vivas nombran los mismos elementos.
- **Texto del BRD desde Python en Windows:** se imprime con `python -X utf8` (o `sys.stdout.reconfigure(encoding="utf-8")`); sin eso sale mojibake («C�MO») y las anclas parecen mal copiadas.
- **`elemento.py`, `vecinos-brd.py` y los barridos leen `docs/` desde el directorio actual:** se corren desde la raíz del repo. Desde el scratchpad contestan «no existe … en» sin decir que la ruta es relativa.
