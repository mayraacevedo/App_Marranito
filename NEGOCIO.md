# NEGOCIO.md

## 1. Especialidad y problema
Soy asesor de finanzas personales para personas en Colombia que viven de su sueldo. El problema es que no saben en qué se les va la plata ni si están ahorrando lo suficiente, y lo llevan en la cabeza o en notas del celular, sin registrar ingresos y gastos por categoría ni revisar cada mes si su plata está sana.

## 2. Vocabulario
- Ingresos: todo el dinero que entra en el mes, principalmente el sueldo, antes de gastar nada.
- Gastos esenciales: lo indispensable para vivir, como arriendo, mercado, servicios públicos (luz, agua, internet) y transporte.
- Disfrute: gastos que no son obligatorios pero sí se dan por gusto, como salidas a restaurantes, cine, gustos y suscripciones (streaming, gimnasio).
- Ahorro: la parte del ingreso que se guarda sin gastar, para metas a corto plazo o para el futuro.
- Colchón o fondo de emergencia: dinero ahorrado que cubre de 3 a 6 meses de gastos esenciales, para usarse solo si hay una emergencia real.
- Inversión en renta fija: poner el plata en un instrumento con rentabilidad conocida, como un CDT en un banco de Colombia.
- Inversión en renta variable: poner el plata en activos cuyo valor sube o baja, como acciones o fondos de inversión, con más riesgo que un CDT.
- Imprevistos: gastos que no estaban en el plan del mes, como una reparación del celular o una medicina no esperada.

## 3. Reglas del negocio
1. Cada movimiento debe tener fecha, monto, categoría y tipo (ingreso o gasto). Sin categoría no se guarda.
2. Los ingresos del mes se suman de todos los registros marcados como ingreso con fecha dentro del mes.
3. Regla 50/30/20: esenciales no deben superar el 50 % del ingreso mensual, disfrute no debe superar el 30 %, y ahorro e inversión juntos deben ser al menos el 20 % del ingreso.
4. Si el gasto esencial pasa el 50 %, la app debe mostrar una alerta de que el presupuesto está desbalanceado.
5. El colchón de emergencia recomendado es entre 3 y 6 meses de gastos esenciales mensuales; la app calcula cuánto falta para completarlo.
6. No se puede registrar un gasto en una categoría de ahorro o inversión como si fuera un gasto esencial o de disfrute.
7. Los imprevistos se registran como gasto pero se marcan como imprevisto para no confundirlos con gastos planeados.
8. La app no maneja plata real, no mueve dinero entre cuentas y no da recomendaciones de inversión; solo registra y muestra el estado del mes.

## 4. Cálculos
- Ingreso neto del mes: suma de todos los registros de ingreso del mes.
  Ejemplo: sueldo $2.600.000 + bono $200.000 = $2.800.000 del mes.
- Total esenciales del mes: suma de gastos esenciales del mes.
  Ejemplo: arriendo $900.000 + mercado $400.000 + servicios $150.000 + transporte $120.000 = $1.570.000.
- Porcentaje esenciales: (total esenciales / ingreso neto) × 100.
  Ejemplo: ($1.570.000 / $2.800.000) × 100 = 56,1 % (supera el 50 %, alerta).
- Total disfrute del mes: suma de gastos de disfrute del mes.
  Ejemplo: salidas $200.000 + suscripciones $60.000 = $260.000.
- Porcentaje disfrute: (total disfrute / ingreso neto) × 100.
  Ejemplo: ($260.000 / $2.800.000) × 100 = 9,3 % (dentro del 30 %).
- Ahorro e inversión del mes: ingreso neto menos total de gastos (esenciales + disfrute + imprevistos).
  Ejemplo: $2.800.000 - ($1.570.000 + $260.000 + $100.000 imprevisto) = $870.000.
- Porcentaje ahorro e inversión: (ahorro e inversión / ingreso neto) × 100.
  Ejemplo: ($870.000 / $2.800.000) × 100 = 31,1 % (cumple el mínimo del 20 %).
- Meta del colchón: gastos esenciales mensuales × 3 (mínimo) y × 6 (máximo recomendado).
  Ejemplo: $1.570.000 × 3 = $4.710.000 y × 6 = $9.420.000.
- Falta para el colchón: meta menos lo ya ahorrado como colchón.
  Ejemplo: si tiene $1.000.000 ahorrados, falta $3.710.000 para llegar al mínimo.

## 5. Errores típicos
- Anotar los gastos de memoria y olvidarse de los pequeños (domicilios, café, recargas), por lo que el mes nunca cuadra.
- Mezclar el sueldo con el colchón de emergencia y gastar el colchón en un gusto sin darse cuenta.
- Creer que "sobra plata" al principio del mes y no reservar el ahorro hasta el final, cuando ya no queda nada.
- No diferenciar un gasto esencial de uno de disfrute, así el mercado y las salidas quedan en el mismo montón.
- Dejar los imprevistos fuera del presupuesto, así que una reparación desbarata todo el mes.
- No revisar el mes cerrado, así que repiten los mismos errores mes tras mes.
- Intentar invertir en cosas que no entienden con el dinero del colchón, arriesgando la plata que necesitan para emergencias.

## 6. Lo mínimo útil
1. Registrar un ingreso o un gasto con fecha, monto, categoría y tipo, y guardarlo.
2. Ver el resumen del mes: total de ingresos, total de gastos por categoría y el porcentaje de esenciales, disfrute y ahorro/inversión frente al ingreso.
3. Saber si se cumple la regla 50/30/20 y cuánto falta para el colchón de emergencia.

## 7. Fuera de la versión 1
- Conectar con bancos o descargar extractos automáticamente (open banking).
- Mover plata real entre cuentas o pagar facturas desde la app.
- Recomendaciones de inversión personalizadas o usar IA para predecir gastos.
- Múltiples usuarios o cuentas conjuntas.
- Gráficos avanzados, exportación a Excel o PDF, y metas de ahorro con plazos.
- Alertas por correo o WhatsApp.
