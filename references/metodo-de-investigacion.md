# El método de investigación — siete pasos

> **Este archivo es idéntico en las dos skills** (`brd-business-analyst/references/` y `crea-suite/references/`): son un método en dos archivos, y quien toca una copia toca la otra en el mismo turno. La fila «Investigar con método, no solo con regla» de los principios COMPARTIDOS lo resume; aquí va entero. *(Aprobado por el dueño el 24-11-2026, «1 si 2 si», sobre `docs/archivo/propuesta-metodo-de-investigacion-2026-11-24.md` de `agentesIA`.)*

## Por qué existe

La regla «investigar antes de proponer, preguntar y afirmar» dice **qué** se exige; no decía **cómo** se investiga. El dueño lo dijo así: *«tener una regla, no es lo mismo a tener una metología para investigar»*. Y el protocolo de la skill que escribe el BRD (§7.2) solo arrancaba con frases que él casi no usa.

**La cifra de antes** (`docs/archivo/medicion-vacios-no-investigados-2026-11-24.md` de `agentesIA`: 636 conversaciones del 04-08 al 24-11-2026, 3.382 mensajes únicos suyos): de los vacíos sobre el mundo de afuera o la técnica, se investigó con fuente externa ~65% (entre 52% y 79%) cuando él no escribió «investiga», y 74% cuando sí; de las respuestas que no investigaron, 5 de 138 lo dijeron. «Ni idea» apareció en 1 mensaje; «tú dime», en 1.

**La meta, no la promesa:** que todo vacío llegue al menos al 74% de cuando él escribe «investiga», y que todo vacío no investigado lleve «no lo he comprobado». Se mide con el mismo instrumento sobre las dos semanas siguientes a la aplicación.

## 1. Cuándo arranca

- **(a) Cuando el dueño deja ver un vacío**, en cualquiera de sus cuatro formas:
  1. **Dice que no sabe:** «no sé si / cómo / qué…», «no lo sé», «no estoy seguro», «no tengo claro», «no manejo», «no conozco», «tengo una duda». Él escribe casi siempre sin tildes: «no se», «como», «que».
  2. **Pregunta cómo se hace o qué existe:** «¿cómo se hace / cómo funciona?», «¿qué más se puede?», «¿hay alguna forma?», «¿existe algo?», «¿cuál es la mejor manera?», «¿qué recomiendas?», «¿cómo lo hacen los otros / la industria / los laboratorios?», «¿qué tecnología?», «¿se puede?».
  3. **Lo deja entre paréntesis o al pasar:** un paréntesis con «no sé», «creo», «supongo», «tal vez» o un «?»; «o algo así», «si no me equivoco», «tengo entendido», «creo que la ley / la industria / todos cobran…».
  4. **Pregunta por el mundo de afuera:** la ley, la competencia, la industria, el estándar, la ciencia, o lo que hace, permite o cobra una plataforma; «¿cuánto cuesta?».
- **(b) Cuando escribe «investiga»** (o «averigua», «busca», «ve qué hacen…», «contrasta con…»).
- **(c) Antes de que yo afirme** algo del mundo de afuera: un precio, una tarifa, un umbral publicado, lo que permite una plataforma, lo que dice una norma.
- **(d) Cuando su pedido abre un vacío que él no nombró:** el hueco lo encuentra el método, no él (principio compartido «El pedido se audita desde el resultado terminado»). **Un «¿qué más se puede…?» pide la lista completa**, armada desde la ciencia y el estándar, nunca desde lo que se recuerda.

Las frases completas, con sus variantes y lo que se descartó por dar falsas alarmas, están en la sección «Las listas de frases finales» de la medición.

## 2. Clasificar el vacío antes de buscar

- **Sobre el propio proyecto** → se abren los documentos del proyecto, no internet (en `agentesIA`: `tools/buscar-brd.py "<pregunta en palabras>"` y `tools/elemento.py <ID>`, con su vecindario).
- **Preferencia suya** → se le pregunta a él, con la escena y con la constancia de que se buscó.
- **Mundo de afuera o técnica** → pasos 3 a 7.
- **Si el vacío mezcla tipos**, se parte en esos tipos y cada parte sigue su camino.

## 3. Formular

La pregunta en una línea; sus subpreguntas; y para cada subpregunta, **qué respuesta la cerraría**. La lista de lo que exige una respuesta completa sale del estándar, de la ciencia y de los productos reales del oficio, **nunca de las palabras del dueño ni de lo ya escrito**.

**Y antes de buscar se escribe a qué componentes del sistema alcanza la pregunta, cómo se relacionan y con quién trabaja cada uno.** El mapa sale del proyecto que se está viendo —sus documentos y su código—, nunca de una lista ni de un número fijos ni de otro proyecto; si no está escrito, se arma primero. Si el tema no toca a ninguno, se dice en una frase por qué.

## 4. Las fuentes, según el tipo de pregunta

| Pregunta | Fuente primaria |
|---|---|
| ¿Se puede, sobre una plataforma ajena? | La documentación del dueño de esa plataforma, abierta y fechada. Que nadie lo ofrezca no prueba que no se pueda. |
| ¿Cómo se construye un agente (instrucciones, herramientas, contexto, memoria, evaluación, ajuste fino)? | Los laboratorios que nombra el principio compartido «Investigar antes de proponer», con la página vigente abierta y fechada. La lista vive en ese principio, no aquí: así no hay dos. |
| ¿Qué método existe para medir o hacer algo? | La ciencia: arXiv, ACL Anthology, OpenReview y libros de texto (Jurafsky y Martin, Sutton y Barto). |
| ¿Qué dice la ley? | La norma oficial (en Chile, la Biblioteca del Congreso Nacional y el Diario Oficial). |
| ¿Qué se vende y a qué precio? | Productos y competidores, **solo como contraste**: responden qué vender, nunca qué es posible ni cómo construir. |

**Lo publicado después de junio de 2026 se abre siempre**: quien escribe no lo sabe de memoria.

## 5. Buscar

1. **Primero, lo ya investigado en el proyecto**, con su fecha (en `agentesIA`: `docs/BRD-evidencia.md` y `docs/archivo/`). Se reutiliza si no es más viejo que su fuente.
2. **Después, dos barridos con palabras distintas**, en español y en inglés.
3. **Si la búsqueda devolvería más de ~10.000 caracteres**, va a un subagente con el encargo escrito en un archivo, y su informe vuelve a otro archivo.

## 6. Verificar

- **Cada fuente se abre en el pasaje que se usa**, con su dirección y la fecha de apertura.
- **De cada obra científica se confirman título, autores, año y sede**: nunca se cita de memoria, porque es donde más se inventa.
- **Lo abierto (●) se separa de lo solo citado (○)**; la página de venta se marca como tal.
- **Lo sorprendente se comprueba en la página primaria**, no en quien la resume.
- **La cifra que decide declara cómo se midió** y se contrasta contra un caso conocido o un segundo instrumento.
- **Una ausencia que trae un subagente es hipótesis** hasta que otro agente, que no la produjo, intente refutarla con tres formas de preguntar.

## 7. Entregar y parar

- **Se para** cuando cada subpregunta tiene su fuente abierta o queda escrita como «no encontrado tras dos barridos».
- **Cada hallazgo dice a qué componente le sirve y a cuáles alcanza por su relación con ese, y ninguna conclusión habla «del sistema» si miró uno solo.** Un dato que no calza con un componente se prueba en los demás antes de descartarlo. *(26-12-2026: un estudio se comparó solo con el componente que atiende al público y casi se descartó lo que servía a los internos; lo vio el dueño.)*
- **El informe va a un archivo**; al chat llega lo corto que fije el proyecto (en `agentesIA`, 230 palabras o menos), con lo que quedó sin confirmar.
- **Si no se investiga en ese turno, se dice «no lo he comprobado» y la investigación arranca en el mismo turno, en segundo plano: nunca en silencio.**

## El aviso que lo recuerda, sin frenar

En `agentesIA`, `tools/conducta.py --prompt` suma una línea al aviso que llega con cada mensaje del dueño cuando ese mensaje trae una de las cuatro formas del paso 1 sobre el mundo de afuera o la técnica, y cita la frase que lo disparó. **No frena, a propósito:** un detector que frenaba afirmaciones sin investigar dio falsas alarmas que nadie podía leer, y en la celda más difícil de la medición el instrumento acierta 6 de 19 (confunde preguntas sobre el propio proyecto que nombran una plataforma o a la competencia). Sobre los 3.382 mensajes de la medición, el aviso salta en 290 (8,6%) y coincide con el clasificador de la medición en 289.

## Qué cuesta

Una investigación de verdad cuesta: las dos del 24-11-2026 gastaron unos 356.000 y unos 323.000 tokens, en 29 y 27 minutos, según el aviso de cierre de cada subagente. Por eso el paso 5 reutiliza lo ya investigado antes de buscar.
