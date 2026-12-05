# SPEC.md — App control financiero personal (Marranito)

## 1. Problema
Una persona que vive de su sueldo no sabe en qué se le va la plata cada mes porque registra ingresos y gastos en la cabeza o en notas del celular, sin categorías ni revisión mensual. Como consecuencia no sabe si cumple la regla 50/30/20 ni si tiene un colchón de emergencia suficiente.

## 2. Usuarios
Una sola persona, dueña de sus finanzas personales, que usa la app desde su computador personal (navegador web, http://localhost:5000). No hay varios usuarios ni contraseñas.

## 3. Historias de usuario
1. Como usuario quiero registrar ingresos y gastos a mano e importar un extracto bancario en CSV para tener todos mis movimientos del mes guardados con fecha, descripción, valor, categoría y tipo.
2. Como usuario quiero ver el resumen del mes con la regla 50/30/20 y un semáforo verde o rojo por categoría para saber si mi presupuesto está desbalanceado.
3. Como usuario quiero ver cuántos meses de gastos esenciales cubre mi colchón de emergencia y cuánto falta para completarlo para saber si estoy protegido ante una emergencia.

## 4. Criterios de aceptación

Historia 1 — Registrar movimientos
1.1 CUANDO el usuario completa el formulario con fecha, descripción, valor, categoría e tipo y presiona guardar EL SISTEMA DEBE mostrar el movimiento en la lista de movimientos del mes y reflejarlo en el resumen de inicio.
1.2 SI el usuario intenta guardar un movimiento sin categoría ENTONCES EL SISTEMA DEBE mostrar un mensaje de error ("la categoría es obligatoria") y no guardar el movimiento.
1.3 CUANDO el usuario importa un archivo CSV con separador punto y coma y columnas fecha, descripcion, valor, saldo EL SISTEMA DEBE leer cada fila, interpretar los valores negativos como gastos, guardarlos y dejarlos marcados como "Por clasificar" hasta que se le asigne una categoría.

Historia 2 — Resumen del mes y regla 50/30/20
2.1 CUANDO el usuario abre la página de inicio EL SISTEMA DEBE mostrar el ingreso neto del mes, el total gastado por categoría (esenciales, disfrute, imprevistos) y los porcentajes de esenciales, disfrute y ahorro/inversión frente al ingreso neto.
2.2 CUANDO el porcentaje de esenciales supera el 50 % del ingreso neto EL SISTEMA DEBE mostrar una alerta roja indicando que el presupuesto está desbalanceado.
2.3 SI no hay ingresos registrados en el mes ENTONCES EL SISTEMA DEBE mostrar ceros en el resumen y un mensaje de que no hay datos para calcular porcentajes, sin error.

Historia 3 — Colchón de emergencia
3.1 CUANDO el usuario abre el resumen del mes EL SISTEMA DEBE mostrar el ahorrado como colchón, los meses de gastos esenciales que cubre y el rango recomendado de 3 a 6 meses.
3.2 CUANDO el colchón está por debajo de 3 meses de gastos esenciales EL SISTEMA DEBE mostrar cuánto dinero falta para llegar al mínimo (3 meses de esenciales).
3.3 SI no hay gastos esenciales registrados en el mes ENTONCES EL SISTEMA DEBE mostrar un mensaje de que no hay datos suficientes para calcular meses de colchón.

## 5. Alcance
Entra en la versión 1:
- Registro manual de ingresos y gastos con fecha, descripción, valor, categoría y tipo.
- Importación de extracto bancario CSV (separador punto y coma; columnas fecha, descripcion, valor, saldo); gastos en negativo; queda "Por clasificar" hasta asignar categoría.
- Página de inicio: resumen del mes con totales por categoría y porcentajes 50/30/20.
- Semáforo verde/rojo: esenciales ≤ 50 % (verde), > 50 % (rojo con alerta de desbalance).
- Colchón: meses cubiertos de gastos esenciales (rango 3 a 6) y falta para el mínimo.
- Persistencia en SQLite (datos.db) sin usuarios ni contraseñas.

NO entra en la versión 1:
- Usuarios, contraseñas, inicios de sesión ni varias cuentas.
- Conexión con bancos ni descarga automática de extractos (open banking).
- Movimiento de dinero real ni pagos de facturas.
- Recomendaciones de inversión ni IA.
- Gráficos avanzados, exportación a Excel/PDF, metas con plazos.
- Alertas por correo o WhatsApp.
- Varios dispositivos ni sincronización.

## 6. Datos
Tabla `movimientos` en SQLite (archivo datos.db):
- id: entero, clave primaria autoincremental.
- fecha: texto (formato ISO AAAA-MM-DD).
- descripcion: texto.
- valor: número entero (monto; signo negativo para gastos).
- categoria: texto (esenciales, disfrute, ahorro, colchón, renta fija, renta variable, imprevistos, o "Por clasificar").
- tipo: texto (ingreso o gasto).

No se guarda información de usuarios ni de cuentas bancarias.

## 7. Definición de terminado
- Todos los criterios de aceptación de las 3 historias cumplen y se verifican haciendo clic en el navegador.
- Los datos guardados siguen disponibles al cerrar la app y volver a abrirla (persistencia en datos.db).
- La app arranca sin errores al ejecutar python app.py y abre en http://localhost:5000.

## 8. Preguntas abiertas
1. ¿El valor de un movimiento se ingresa siempre positivo y se define el signo por el tipo (ingreso/gasto), o se ingresa con signo (como en el CSV, gastos en negativo)?
2. Para el colchón, ¿el ahorrado se toma de los movimientos con categoría "colchón" o también cuenta la categoría "ahorro"?
3. ¿Qué debe pasar exactamente con los movimientos "Por clasificar": ¿aparecen en la lista pero no suman en ninguna categoría del resumen hasta clasificarlos?
4. ¿El semáforo solo considera esenciales (rojo si > 50 %) o también muestra rojo para disfrute (> 30 %) y ahorro (< 20 %)?
5. ¿El resumen del mes se filtra automáticamente por el mes actual o el usuario puede elegir cualquier mes?
