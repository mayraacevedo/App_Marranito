# QA: Historia 1 (Registrar movimientos). Nueva revisión

Fecha de revisión: 05/12/2026. Revisión hecha solo leyendo el código actual. No ejecuté la app ni abrí el navegador. Los pasos de clics son para que una persona los compruebe. Este informe reemplaza al QA.md anterior.

Archivos leídos: SPEC.md, AGENTS.md, PLAN.md, QA.md (anterior), BITACORA.md, app.py, controllers/movimientos.py, controllers/resumen.py, models/datos.py, models/reglas.py, templates/base.html, templates/inicio.html, templates/movimientos.html, static/estilos.css, requirements.txt, y el CSV de ejemplo `Insumos/extractos/extracto_banco_simulado_2026-10 (1).csv`.

Contexto aprobado: el valor se guarda con signo directo (ingreso positivo, gasto negativo). "Por clasificar" aparece en la lista y no suma en el resumen. El CSV usa punto y coma y columnas fecha, descripcion, valor, saldo. Los 50/30/20, el semáforo y el colchón son de las historias 2 y 3, y no se marcan como fallo.

## Criterios de aceptación

**1.1: Registro manual; el movimiento aparece en la lista del mes y en el resumen de inicio. CUMPLE**
- Evidencia:
  - Guardado: `controllers/movimientos.py` `guardar()` (líneas 28-45) llama a `datos.guardar_movimiento` y redirige a `/movimientos`.
  - Lista: `listar()` (líneas 15-25) filtra por `reglas.mes_actual()`. `models/datos.py` `consultar_movimientos_por_mes` (líneas 56-74) filtra con `substr(fecha,1,7) = ?`. `templates/movimientos.html` (líneas 61-91) pinta la lista.
  - Resumen de inicio: existe `controllers/resumen.py` `inicio()` (líneas 12-17), registrado en `app.py` (línea 9 y 17). Pasa `movimientos` del mes actual a `templates/inicio.html`. Esta plantilla muestra la tabla de movimientos del mes (líneas 15-47) con fecha, descripción, valor, categoría y tipo.
  - Observación: en la página de inicio solo aparece la lista. Los totales, el ingreso neto y los porcentajes son de la historia 2. Tras guardar, la app redirige a `/movimientos`, no a `/`. La persona debe ir a "Resumen del mes" para ver el movimiento en inicio.
- Pasos para comprobarlo:
  1. Ejecutar `python app.py` y abrir http://localhost:5000/movimientos.
  2. En "Registrar movimiento a mano", poner fecha de hoy, descripción "Prueba", valor 1000, tipo Gasto y categoría esenciales. Pulsar "Guardar movimiento".
  3. Ver el mensaje verde "Movimiento guardado correctamente" y, en la lista del mes, la fila con valor -1000 y tipo gasto.
  4. Pulsar "Resumen del mes" en la barra, o abrir http://localhost:5000/. Debe aparecer en la tabla "Movimientos del mes AAAA-MM" la misma fila con valor -1000.

**1.2: Categoría obligatoria; mensaje "la categoría es obligatoria" y no guardar. CUMPLE (con observación)**
- Evidencia:
  - `models/reglas.py` `validar_categoria` (líneas 23-33) devuelve `MENSAJE_CATEGORIA_OBLIGATORIA = "la categoría es obligatoria"` (línea 20) si la categoría está vacía.
  - `controllers/movimientos.py` `guardar()` (líneas 37-40) hace `flash(mensaje, "error")` y redirige sin llamar a `datos.guardar_movimiento`.
  - `templates/base.html` (líneas 22-30) pinta el mensaje con la clase `alerta-{{ categoria }}`, es decir `alerta-error`, que existe en `static/estilos.css` (línea 97).
  - Observación: `templates/movimientos.html` línea 33 tiene `<select id="categoria" ... required>`. En uso normal el navegador bloquea el envío y muestra su propio aviso. El mensaje de la app solo aparece si se salta esa validación (defecto 6).
- Pasos para comprobarlo:
  1. En http://localhost:5000/movimientos, llenar fecha, descripción, valor 1000 y tipo Gasto.
  2. Dejar Categoría en "Selecciona una categoría" y pulsar "Guardar movimiento". Resultado normal: aparece el aviso del navegador junto al campo y no se envía nada.
  3. Para ver el mensaje de la app: con F12, quitar el atributo `required` del `<select>` de categoría y volver a pulsar guardar. Debe aparecer la alerta roja "la categoría es obligatoria" y el movimiento no debe aparecer en la lista.

**1.3: Importar CSV con punto y coma; negativos como gasto; "Por clasificar". CUMPLE (leyendo código; no ejecutado)**
- Evidencia:
  - `controllers/movimientos.py` `importar_csv()` (líneas 48-83) decodifica en utf-8-sig (línea 60) y lee con `csv.DictReader(..., delimiter=";")` (línea 61).
  - Por cada fila llama a `reglas.preparar_fila_importada(fila)` (línea 65). Esa función está en `models/reglas.py` (líneas 67-92): toma fecha, descripcion y valor (ignora saldo), convierte el valor a entero, aplica `tipo_segun_signo` (líneas 62-64: negativo = gasto) y asigna `categoria_por_defecto_importacion()` = "Por clasificar" (líneas 54-59).
  - Guarda con `datos.guardar_movimiento` (líneas 68-74). El INSERT y el commit están en `models/datos.py` (líneas 38-53).
  - Las columnas del CSV de ejemplo son `fecha;descripcion;valor;saldo` y sus gastos son negativos (por ejemplo `-1100000`), así que encaja con el formato.
  - Riesgos del código (defectos 3, 4, 5 y 12): las filas con valor no entero se descartan sin aviso; el encabezado debe escribirse exacto en minúsculas; y un archivo que no sea UTF-8 provoca error.
- Pasos para comprobarlo:
  1. En http://localhost:5000/movimientos, en "Importar extracto bancario (CSV)", elegir `Insumos/extractos/extracto_banco_simulado_2026-10 (1).csv` y pulsar "Importar extracto".
  2. Debe aparecer el mensaje verde "Se importaron 18 movimientos. Quedan 'Por clasificar'..." (el CSV tiene 18 filas de datos; la lista del mes 2026-10 debe mostrarlas).
  3. En la lista de movimientos, "Arriendo apartamento" debe mostrar valor -1100000, tipo gasto y categoría "Por clasificar" con etiqueta amarilla. "Pago de nomina" debe mostrar 2800000 y tipo ingreso.
  4. Cerrar la app, volver a abrirla y revisar que la lista sigue igual (persistencia en datos.db).
  - Nota: en la URL, el mes de la lista es el mes actual. Para ver las filas de octubre de 2026 hay que pasar `?mes=2026-10` a `/movimientos`, porque `listar()` acepta ese parámetro aunque no haya selector en pantalla.

## Reglas de AGENTS.md

- **Solo models/datos.py usa sqlite3: CUMPLE.** `grep` sobre todos los .py: `import sqlite3` solo está en `models/datos.py` (línea 6). En `models/reglas.py` solo hay un comentario (línea 3).
- **Controladores sin SQL: CUMPLE.** `grep` de SELECT, INSERT, UPDATE, DELETE y `.execute(` en `controllers/` no da resultados.
- **Controladores sin cálculos del negocio: CUMPLE (corregido).** `importar_csv()` ahora solo lee el archivo, llama a `reglas.preparar_fila_importada`, a `datos.guardar_movimiento` y cuenta los importados. La regla del tipo por signo, el default "Por clasificar", el descarte de filas y la conversión del valor están en `models/reglas.py`. `guardar()` solo pide a `reglas` la validación y el signo. Lo que queda en el controlador es I/O y mensajes.
- **Plantillas sin cálculos: CUMPLE (con observación).** `templates/movimientos.html` líneas 80 y 82 e `templates/inicio.html` líneas 35 y 36 comparan `valor >= 0` y `categoria == 'Por clasificar'` solo para elegir una clase CSS. No suman ni calculan totales. Aun así, la regla de signo y el texto "Por clasificar" están escritos en la plantilla. Lo ideal sería que `reglas.py` diera la clase ya decidida.

Resultado: 4 de 4 reglas de AGENTS.md cumplen (una con observación).

## Estado de los defectos del QA.md anterior

1. **Alta: no existe el resumen de inicio (AC 1.1). CORREGIDO.** Existen `controllers/resumen.py` y `templates/inicio.html`, y `app.py` registra el blueprint. Los totales son de la historia 2.
2. **Media: reglas de negocio en el controlador (AGENTS.md). CORREGIDO.** La lógica se movió a `models/reglas.py` (líneas 54-92). `tipo_es_valido()` ahora sí se usa (reglas línea 84).
3. **Media: validación del servidor incompleta en `guardar()`. SIGUE.** `controllers/movimientos.py` líneas 31-45 solo validan la categoría. `reglas.aplicar_signo` (líneas 36-47) convierte cualquier valor no entero en 0 y guarda igual. Un valor como `1000.5` también se guarda como 0. La fecha y la descripción vacías pasan al INSERT. El tipo no se valida: cualquier texto distinto de "gasto" se guarda como ingreso con valor positivo, y el texto queda en la columna tipo. Se comprueba enviando un POST a mano.
4. **Media: importación con codificación estricta. SIGUE.** `controllers/movimientos.py` línea 60: `archivo.read().decode("utf-8-sig")` sin manejo de error. Un CSV en Windows-1252 o latin-1 provoca error 500. No lo probé en ejecución.
5. **Media-baja: filas descartadas sin aviso. SIGUE.** `reglas.preparar_fila_importada` (líneas 74-85) devuelve None sin decir por qué. `importar_csv` (líneas 66-67) hace `continue`. El mensaje final solo cuenta las importadas.
6. **Baja: el mensaje de categoría obligatoria no se ve en uso normal (AC 1.2). SIGUE.** `templates/movimientos.html` línea 33 tiene `required`.
7. **Baja: movimientos fuera del mes actual. SIGUE.** `listar()` (línea 18) y `inicio()` (línea 15) filtran por el mes actual. No hay selector de mes en pantalla. Un movimiento con fecha de otro mes se guarda pero no aparece en la lista de la pantalla. Puede ser lo que quiere el SPEC; conviene confirmarlo.
8. **Baja: "Por clasificar" disponible en el formulario manual. SIGUE.** `models/reglas.py` línea 15 la incluye en `CATEGORIAS_PERMITIDAS`. `templates/movimientos.html` línea 36 la ofrece en el select.
9. **Baja: ruta de la base relativa. SIGUE.** `models/datos.py` línea 8: `RUTA_BASE_DATOS = "datos.db"`.
10. **Baja: configuración de desarrollo. SIGUE.** `app.py` línea 12 tiene `secret_key` fija y línea 21 tiene `debug=True`.
11. **Baja: formulario sin datos tras un error. SIGUE.** `controllers/movimientos.py` líneas 39-40 hacen `redirect`, así que se pierde lo escrito.

## Defectos nuevos encontrados en esta revisión

12. **Media: encabezados del CSV sensibles a mayúsculas y espacios. NUEVO.** `importar_csv` y `preparar_fila_importada` buscan `fila.get("fecha")`, `"descripcion"` y `"valor"` tal cual. Si el banco escribe "Fecha", "Valor " o "descripción" con tilde, todas las filas se descartan y el mensaje dice "Se importaron 0 movimientos" sin explicar por qué.
13. **Baja: importar el mismo extracto dos veces duplica los movimientos. NUEVO.** `datos.guardar_movimiento` no revisa duplicados. No lo pide el SPEC, pero conviene decidirlo.
14. **Nota de proceso (no es defecto de la app): PLAN.md y DISEÑO.md.** En PLAN.md, T8 y T9 siguen sin marcar aunque `controllers/resumen.py` e `inicio.html` existen. BITACORA.md dice que DISEÑO.md no existe, y `glob` tampoco lo encuentra, aunque AGENTS.md dice que la carpeta trae ese kit. Además, la bitácora dice que se agregaron `.tabla-contenedor` y `.vacio a` a `static/estilos.css`. AGENTS.md pide no reescribir ese archivo, y añadir reglas no es reescribirlo, pero conviene que el equipo lo apruebe.

## Resumen

- Criterios de la historia 1: 3.
- **CUMPLEN: 3** (1.1; 1.2 con observación; 1.3 leyendo código, sin ejecutar).
- **NO CUMPLEN: 0.**
- **NO SE PUEDE COMPROBAR LEYENDO EL CÓDIGO: 0.** Lo que depende de ejecutar la app (persistencia, importar el CSV real, ver la página en el navegador) está en los pasos, pero no lo vi en ejecución.
- Reglas de AGENTS.md: **4 de 4 cumplen** (sqlite3 solo en datos.py; controladores sin SQL; controladores sin cálculos, corregido; plantillas sin cálculos, con observación).
- Defectos restantes, del más grave al menos grave:
  1. **Media-alta (defecto 3): `guardar()` acepta datos inválidos.** Fecha y descripción vacías, tipo sin validar, valor no numérico o decimal guardado como 0. Son datos corruptos guardados en silencio.
  2. **Media (defecto 12): encabezados del CSV sensibles a mayúsculas y espacios.** El importador puede dejar 0 movimientos sin avisar.
  3. **Media (defecto 4): importación con codificación estricta.** Un CSV en Windows-1252 o latin-1 causa error 500.
  4. **Media-baja (defecto 5): filas descartadas sin aviso.** Se saltan en silencio, sin decir cuántas ni cuáles.
  5. **Baja (defecto 13): importar dos veces duplica movimientos.**
  6. **Baja (defecto 7): movimientos fuera del mes actual.** Se guardan, pero no se ven en pantalla.
  7. **Baja (defecto 6): mensaje de categoría obligatoria no visible en uso normal (AC 1.2).**
  8. **Baja (defecto 8): "Por clasificar" disponible en el formulario manual.**
  9. **Baja (defecto 11): el formulario se vacía tras un error.**
  10. **Baja (defecto 9): ruta de la base relativa a la carpeta desde donde se arranca.**
  11. **Baja (defecto 10): `debug=True` y `secret_key` fija en `app.py`.**
  12. **Nota de proceso (14):** PLAN.md sin marcar T8 y T9; DISEÑO.md no existe; cambios en estilos.css por aprobar.

---

# QA: Historia 2 (Resumen del mes y regla 50/30/20)

Fecha de revisión: 05/12/2026. Revisión hecha solo leyendo el código actual. No ejecuté la app ni abrí el navegador. Los pasos de clics son para que una persona los compruebe. La historia 3 (colchón) no se revisa aquí.

Archivos leídos: SPEC.md, AGENTS.md, PLAN.md, NEGOCIO.md, QA.md (historia 1), BITACORA.md, app.py, controllers/resumen.py, controllers/movimientos.py, models/datos.py, models/reglas.py, templates/inicio.html, templates/base.html, static/estilos.css. También hice búsquedas con grep de `sqlite3`, SQL y filtros de Jinja.

Contexto aprobado: el valor se guarda con signo directo (ingreso positivo, gasto negativo). "Por clasificar" no suma en ninguna categoría del resumen. Semáforo: esenciales rojo si > 50 %; disfrute rojo si > 30 %; ahorro + inversión rojo si < 20 %. El resumen muestra el mes actual por defecto.

Decisiones que evalúo contra SPEC y NEGOCIO:
- **Ingreso neto incluye "Por clasificar".** CUMPLE. El SPEC no lo dice. NEGOCIO §2 y §4 dicen que el ingreso neto es "todo el dinero que entra" y "suma de todos los registros de ingreso del mes". `models/reglas.py` líneas 196-197 lo hacen así.
- **Sin ingresos: porcentajes vacíos y semáforo "sin datos".** Esto cumple el SPEC. Pero los totales muestran gastos reales, no ceros. El SPEC dice "mostrar ceros en el resumen". Ver criterio 2.3.
- **Alerta si esenciales, disfrute o ahorro + inversión están en rojo.** El criterio 2.2 se cumple. Pero SPEC §5 y NEGOCIO regla 4 atan la alerta solo a esenciales. Ver defecto 3.

## Criterios de aceptación

**2.1: Inicio muestra ingreso neto, total gastado por categoría (esenciales, disfrute, imprevistos) y porcentajes de esenciales, disfrute y ahorro/inversión. NO CUMPLE**
- Evidencia:
  - Sí existe la visualización. `templates/inicio.html` muestra el ingreso neto (línea 18), los totales de esenciales, disfrute, ahorro + inversión e imprevistos (líneas 40, 60, 80, 98) y los porcentajes (líneas 42, 62, 82).
  - El cálculo llega desde `models/reglas.py` `calcular_resumen` (líneas 162-231). El ingreso neto suma ingresos (líneas 196-197). Los totales por grupo van en las líneas 199-205.
  - **Problema:** el porcentaje de ahorro + inversión no sigue la fórmula de NEGOCIO.md §4 (líneas 37-40). NEGOCIO dice: ingreso neto menos (esenciales + disfrute + imprevistos). `reglas.py` líneas 111 y 203-204 suman solo los gastos en categorías "ahorro", "renta fija" y "renta variable". Un gasto de "colchón" no entra en ningún grupo (línea 205). Por eso, si el usuario no registra gastos de ahorro, el porcentaje es 0 % y la tarjeta sale en rojo, aunque el mes sí haya ahorrado.
- Pasos para comprobarlo:
  1. Ejecutar `python app.py` y abrir http://localhost:5000/.
  2. Con datos.db nuevo (app parada, borrar datos.db y volver a arrancar), ir a /movimientos.
  3. Registrar con fecha de hoy (2026-12-05): Ingreso 2800000 (categoría cualquiera); Gasto 1570000 "esenciales"; Gasto 260000 "disfrute"; Gasto 100000 "imprevistos".
  4. Pulsar "Resumen del mes". Esperado en NEGOCIO §4: esenciales 1570000 y 56.1 %; disfrute 260000 y 9.3 %; ahorro + inversión 870000 y 31.1 % (verde).
  5. Resultado de la app: esenciales 56.1 % (ok); disfrute 9.3 % (ok); ahorro + inversión muestra 0 y 0.0 % en rojo. Esto no coincide con NEGOCIO.

**2.2: Si esenciales supera el 50 %, alerta roja de presupuesto desbalanceado. CUMPLE**
- Evidencia:
  - `models/reglas.py` `_semaforo_esenciales` (líneas 144-147): rojo si pct > 50.
  - `models/reglas.py` línea 230: `desbalanceado` es verdadero si hay algún rojo.
  - `templates/inicio.html` líneas 9-13: alerta con clase `alerta-error` (roja en `static/estilos.css` líneas 97-101) y texto "Presupuesto desbalanceado".
  - Observación: la alerta también aparece por disfrute o ahorro en rojo. Ver defecto 3.
- Pasos para comprobarlo:
  1. Con datos.db nuevo, registrar Ingreso 2800000 y Gasto "esenciales" 1570000 con fecha de hoy.
  2. Ir a "Resumen del mes". Debe aparecer arriba la alerta roja "Presupuesto desbalanceado". La tarjeta Esenciales sale en rojo, con "56.1 % del ingreso" y "Fuera de regla".
  3. Para ver el caso sin alerta: con datos.db nuevo, registrar Ingreso 2800000 y Gasto "esenciales" 1000000 (35.7 %). Con disfrute y ahorro sin rojo, no debe aparecer la alerta.

**2.3: Sin ingresos: mostrar ceros en el resumen y mensaje de que no hay datos para calcular porcentajes, sin error. NO CUMPLE**
- Evidencia:
  - Cumple en parte. `templates/inicio.html` líneas 19-24: aviso "Faltan ingresos... no se pueden calcular los porcentajes". Líneas 46-47, 66-67 y 86-87: "Sin datos" en lugar de porcentaje. `reglas.py` líneas 134-141 y 144-159: sin ingreso, el porcentaje es None y el semáforo es "sin_datos". No hay división entre cero.
  - No cumple en el texto "ceros". SPEC dice "mostrar ceros en el resumen". Los totales de `reglas.py` (líneas 179-184 y 199-205) muestran los gastos reales. Si hay gastos y no hay ingresos, se ve, por ejemplo, Esenciales 1000 en vez de 0. Solo el caso con cero movimientos muestra ceros en todo.
- Pasos para comprobarlo:
  1. Caso A (sin movimientos): con datos.db nuevo, abrir http://localhost:5000/. Ingreso neto 0. Totales 0. Aparece el aviso "Faltan ingresos". Porcentajes "Sin datos". Sin error. **Cumple.**
  2. Caso B (solo gastos): con datos.db nuevo, ir a /movimientos y registrar solo Gasto "esenciales" 1000 con fecha de hoy. Volver a "Resumen del mes". El total de Esenciales muestra 1000, no 0. **No cumple con "ceros" del SPEC.**

## Reglas de AGENTS.md

- **Solo models/datos.py usa sqlite3: CUMPLE.** `grep` de `sqlite3` en todos los .py: aparece en `models/datos.py` (líneas 6, 13, 60, 81, 102) y en comentarios de `models/reglas.py` (línea 3) y de `datos.py` (línea 3). Ningún otro archivo lo importa.
- **Controladores sin SQL: CUMPLE.** `grep` de SELECT, INSERT, UPDATE, DELETE y `.execute(` no encuentra nada en `controllers/`. `controllers/resumen.py` líneas 16-24 solo llama a `reglas.mes_actual`, `datos.consultar_movimientos_por_mes` y `reglas.calcular_resumen`, y devuelve la plantilla.
- **Controladores sin cálculos del negocio: CUMPLE.** `controllers/resumen.py` no suma, no divide ni compara montos. Todo está en `models/reglas.py`.
- **Plantillas sin cálculos: CUMPLE (con observación).** `templates/inicio.html`:
  - Líneas 44, 64 y 84: `style="width: {{ [porcentaje, 100] | min }}%"`. Es recorte visual de la barra. No cambia el dato ni el color, así que lo considero presentación. Pero el tope 100 es una regla escrita en la plantilla. Ver defecto 6.
  - Líneas 37, 57, 77: la plantilla convierte el estado "verde/rojo/sin_datos" en texto. Es presentación.
  - Líneas 49, 69 y 89: textos fijos "Límite: hasta 50 %", "30 %" y "20 %". No calculan, pero repiten las constantes de `reglas.py` (líneas 117-119).
  - Líneas 133 y 134 (heredadas de la historia 1): `valor >= 0` y `categoria == 'Por clasificar'` solo eligen clases.

Resultado: **4 de 4 reglas de AGENTS.md cumplen** (la de plantillas, con observación).

## Notas (no son criterios)

- Ver la app en celular no se comprobó leyendo el código. El CSS tiene la rejilla `.grupos` con `minmax(230px, 1fr)` y la regla `@media (max-width: 640px)`. Esto debe verse en el navegador con la pantalla del celular. NO SE PUEDE COMPROBAR LEYENDO EL CÓDIGO.
- Números sin formato: la app muestra `2800000` y `56.1 %`. NEGOCIO.md usa `$2.800.000` y `56,1 %`. Ver defecto 5.

## Resumen

- Criterios de la historia 2: 3.
- **CUMPLEN: 1** (2.2).
- **NO CUMPLEN: 2** (2.1 por la fórmula del ahorro + inversión; 2.3 por los totales que no son ceros).
- **NO SE PUEDE COMPROBAR LEYENDO EL CÓDIGO: 0.**
- Reglas de AGENTS.md: **4 de 4 cumplen** (plantillas con observación).

Defectos, del más grave al menos grave:

1. **Alta: fórmula de ahorro + inversión distinta a NEGOCIO.md §4 (criterio 2.1 y semáforo de ahorro).** `models/reglas.py` líneas 111, 203-204 y 209 suman gastos en categorías de ahorro. NEGOCIO dice: ingreso neto menos (esenciales + disfrute + imprevistos). En el ejemplo de NEGOCIO, la app muestra 0 % en rojo y debería mostrar 31.1 % en verde. Además, un gasto en "colchón" no cuenta como ahorro. Acción: el equipo decide la fórmula. Si queda la de NEGOCIO, cambiar `calcular_resumen`. Si queda la de la app, cambiar NEGOCIO.md y SPEC.md.
2. **Media: los totales no son ceros sin ingresos (criterio 2.3).** `reglas.py` líneas 179-205. SPEC dice "mostrar ceros". Acción: el equipo aprueba cambiar el SPEC (la app muestra gastos reales) o el código muestra ceros.
3. **Media: alerta de desbalance también para disfrute y ahorro.** `reglas.py` línea 230 y `inicio.html` líneas 9-13. SPEC §5 y NEGOCIO regla 4 solo hablan de esenciales. Acción: el equipo confirma la decisión y se refleja en SPEC.md, o se ajusta el código.
4. **Baja: ingreso neto suma cualquier movimiento positivo del CSV.** Reembolsos o transferencias entrantes cuentan como ingreso. Esto cumple NEGOCIO §2 ("todo el dinero que entra"), pero puede inflar el ingreso. Acción: revisar cuando se use con extractos reales.
5. **Baja: formato de números.** `inicio.html` líneas 18, 40, 42, 60, 62, 80, 82 y 98 muestran `2800000` y `56.1`. NEGOCIO usa `$2.800.000` y `56,1 %`. Acción: formato en español, pero el cálculo sigue en `reglas.py`.
6. **Baja: textos y topes repetidos en la plantilla.** `inicio.html` líneas 49, 69, 89 (límites escritos a mano) y líneas 44, 64, 84 (`| min` con 100). Si cambian las constantes de `reglas.py`, el texto queda desfasado. Acción: que `reglas.py` pase los límites y el tope a la plantilla, o usar `overflow: hidden` en CSS para el tope.
7. **Baja: redondeo con `round()`.** `reglas.py` línea 218. Python redondea al par (por ejemplo, `round(0.25, 1)` da 0.2). Acción: redondeo comercial con `Decimal`, si el equipo lo pide.

Nota de proceso: PLAN.md marca T7, T8 y T9 como hechas, pero el criterio 2.3 y la fórmula de ahorro no están resueltos. Conviene desmarcarlas o dejar nota hasta que el equipo decida los defectos 1 y 2.
