# PLAN.md — App control financiero personal (Marranito)

## 1. Archivos

- app.py — crea la app de Flask en la variable `app`, registra los controladores, arranca en http://localhost:5000 y crea datos.db al arrancar si no existe.
- controllers/movimientos.py — rutas de guardar movimiento, importar CSV y listar movimientos.
- controllers/resumen.py — ruta de la página de inicio (/) con el resumen del mes.
- models/datos.py — tabla `movimientos` en SQLite (datos.db): guardar, consultar por mes, por categoría y listar todos. Solo este archivo usa sqlite3.
- models/reglas.py — cálculos de ingreso neto, totales por categoría, porcentajes 50/30/20, semáforo verde/rojo, colchón y mes actual; validación de categoría obligatoria y aplicación del signo al guardar.
- templates/base.html — plantilla base del kit de diseño; se usa tal cual, no se reescribe.
- templates/inicio.html — página de inicio: resumen del mes con totales, porcentajes, semáforo y colchón.
- templates/movimientos.html — página /movimientos: formulario a mano, importador de extracto CSV y lista de movimientos.
- static/estilos.css — apariencia del kit de diseño; se usa tal cual, no se reescribe.
- requirements.txt — solo flask.

## 2. Datos

- `movimientos` (tabla en SQLite, archivo datos.db):
  - id: entero, clave primaria autoincremental.
  - fecha: texto, formato ISO AAAA-MM-DD.
  - descripcion: texto.
  - valor: número entero, signo negativo para gastos.
  - categoria: texto (esenciales, disfrute, ahorro, colchón, renta fija, renta variable, imprevistos, "Por clasificar").
  - tipo: texto (ingreso o gasto).
- Ejemplo de fila guardada: {id: 1, fecha: "2026-12-05", descripcion: "Sueldo", valor: 2800000, categoria: "", tipo: "ingreso"}.
- Ejemplo de fila gasto: {id: 2, fecha: "2026-12-03", descripcion: "Arriendo apartamento", valor: -1100000, categoria: "esenciales", tipo: "gasto"}.
- No se guarda información de usuarios ni de cuentas bancarias.

## 3. Tareas

Historia 1 — Registrar movimientos
- [x] T1 (datos, models/datos.py): crear la tabla `movimientos` en datos.db y la función para guardar un movimiento. (AC 1.1, 1.2)
- [x] T2 (datos, models/datos.py): funciones para consultar movimientos por mes, por categoría y listar todos. (AC 1.1)
- [x] T3 (backend, models/reglas.py): validar que la categoría sea obligatoria ("la categoría es obligatoria") y aplicar el signo al guardar (ingreso positivo, gasto negativo). (AC 1.2)
- [x] T4 (backend, controllers/movimientos.py, app.py): ruta POST para guardar movimiento desde el formulario, con mensaje de error si falta categoría y redirigir al listado. (AC 1.1, 1.2)
- [x] T5 (backend, controllers/movimientos.py): ruta POST para importar CSV con separador punto y columna fecha, descripcion, valor, saldo; valores negativos como gastos y marcados "Por clasificar". (AC 1.3)
- [x] T6 (frontend, templates/movimientos.html): formulario de fecha, descripción, valor, categoría y tipo; lista de movimientos del mes; área de importación de CSV. (AC 1.1, 1.2, 1.3)

Historia 2 — Resumen del mes y regla 50/30/20
- [x] T7 (backend, models/reglas.py): calcular ingreso neto, totales por categoría (esenciales, disfrute, imprevistos), ahorro e inversión, porcentajes frente al ingreso neto, semáforo (esenciales rojo si > 50 %, disfrute rojo si > 30 %, ahorro+inversión rojo si < 20 %, verde si >= 20 %), mes actual por defecto y ceros sin error cuando no hay ingresos. (AC 2.1, 2.2, 2.3)
- [x] T8 (backend, controllers/resumen.py, app.py): ruta GET / que filtra por el mes actual automáticamente y entrega los datos al resumen. (AC 2.1, 2.3)
- [x] T9 (frontend, templates/inicio.html): mostrar ingreso neto, totales por categoría, porcentajes y semáforo verde/rojo con alerta de desbalance. (AC 2.1, 2.2, 2.3)

Historia 3 — Colchón de emergencia
- [ ] T10 (backend, models/reglas.py): calcular meses cubiertos del colchón (ahorro en categoría "colchón" dividido entre gastos esenciales), rango recomendado de 3 a 6 meses y falta para el mínimo de 3 meses. (AC 3.1, 3.2, 3.3)
- [ ] T11 (backend, controllers/resumen.py): incluir los datos del colchón en el resumen del mes. (AC 3.1, 3.2)
- [ ] T12 (frontend, templates/inicio.html): mostrar ahorrado como colchón, meses cubiertos, rango 3 a 6 meses y falta para el mínimo, o mensaje de datos insuficientes si no hay gastos esenciales. (AC 3.1, 3.2, 3.3)

La historia 1 se construye y prueba sola con T1–T6 (datos + backend de movimientos + frontend de /movimientos).

## 4. Decisiones

- D1: El valor se guarda con signo directo aplicado por el backend al guardar (el formulario pide monto y tipo; ingreso positivo, gasto negativo). Motivo: respuesta aprobada del equipo humano y la regla de capas pone validaciones en models/reglas.py.
- D2: El colchón se calcula solo con la categoría "colchón" (no cuenta "ahorro"), rango 3 a 6 meses de gastos esenciales. Motivo: respuesta aprobada del equipo humano.
- D3: Los movimientos "Por clasificar" aparecen en la lista pero no suman en ninguna categoría del resumen hasta que se les asigne una categoría. Motivo: respuesta aprobada del equipo humano.
