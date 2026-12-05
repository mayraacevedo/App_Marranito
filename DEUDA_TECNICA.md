# Deuda técnica: App Marranito

Registro de los defectos abiertos de la historia 1 según QA.md (revisión del 05/12/2026). Nada de esto se corrigió todavía. Solo se registra.

Origen: todas las filas vienen de la historia 1. Los números de defecto son los de QA.md.

| ID | Descripción breve | Archivo y líneas | Historia de origen | Severidad | Especialista que la corregiría | Cuándo corregirla |
|----|-------------------|------------------|--------------------|-----------|--------------------------------|-------------------|
| DT-01 | `guardar()` acepta datos inválidos: fecha y descripción vacías, tipo sin validar (cualquier texto se guarda como ingreso), valor no entero o decimal guardado como 0 (defecto 3) | controllers/movimientos.py líneas 31-45; models/reglas.py `aplicar_signo` líneas 36-47 | 1 | Media-alta (en el detalle de QA.md figura como Media) | backend | Antes de cerrar la historia 2 |
| DT-02 | Encabezados del CSV sensibles a mayúsculas y espacios. Si el banco escribe "Fecha", "Valor " o "descripción", todas las filas se descartan y el mensaje dice 0 importados (defecto 12) | controllers/movimientos.py líneas 48-83 (`importar_csv`); models/reglas.py líneas 67-92 (`preparar_fila_importada`) | 1 | Media | backend | Antes de cerrar la historia 2 |
| DT-03 | Importación con codificación estricta: solo acepta UTF-8. Un CSV en Windows-1252 o latin-1 causa error 500 (defecto 4) | controllers/movimientos.py línea 60 | 1 | Media | backend | Antes de cerrar la historia 2 |
| DT-04 | Filas descartadas sin aviso: no se dice cuántas ni cuáles se saltaron ni por qué (defecto 5) | models/reglas.py líneas 74-85 (devuelve None); controllers/movimientos.py líneas 66-67 (`continue`) | 1 | Media-baja | backend | Antes de cerrar la historia 2 (es media-baja, pero está junto a la importación de DT-02 y DT-03) |
| DT-05 | El mensaje "la categoría es obligatoria" no se ve en uso normal porque el `<select>` de categoría tiene `required` y el navegador bloquea el envío (defecto 6, AC 1.2) | templates/movimientos.html línea 33 | 1 | Baja | frontend | Cuando el equipo lo decida |
| DT-06 | Movimientos con fecha de otro mes se guardan pero no aparecen en pantalla, porque la lista y el resumen filtran por el mes actual y no hay selector de mes. Falta confirmar si es lo que quiere el SPEC (defecto 7) | controllers/movimientos.py línea 18 (`listar`); controllers/resumen.py línea 15 (`inicio`) | 1 | Baja | backend (si se decide cambiar el filtro) | Cuando el equipo lo decida |
| DT-07 | "Por clasificar" aparece en el formulario manual, aunque es una categoría que solo debe venir del importador (defecto 8) | models/reglas.py línea 15 (`CATEGORIAS_PERMITIDAS`); templates/movimientos.html línea 36 | 1 | Baja | backend (reglas.py) y frontend (select) | Cuando el equipo lo decida |
| DT-08 | Ruta de la base relativa: `datos.db` depende de la carpeta desde donde se arranca la app (defecto 9) | models/datos.py línea 8 | 1 | Baja | datos | Cuando el equipo lo decida |
| DT-09 | Configuración de desarrollo en `app.py`: `secret_key` fija y `debug=True` (defecto 10) | app.py líneas 12 y 21 | 1 | Baja | backend | Cuando el equipo lo decida |
| DT-10 | El formulario se vacía tras un error porque `guardar()` redirige y se pierde lo escrito (defecto 11) | controllers/movimientos.py líneas 39-40 | 1 | Baja | backend (conservar datos en la redirección) y frontend (mostrar los valores) | Cuando el equipo lo decida |
| DT-11 | Importar el mismo extracto dos veces duplica los movimientos. No lo pide el SPEC; falta decidir si se evita (defecto 13) | models/datos.py líneas 38-53 (`guardar_movimiento`) | 1 | Baja | datos | Cuando el equipo lo decida |

## Resumen por severidad

- Media-alta: 1 (DT-01). En el detalle de QA.md figura como Media.
- Media: 2 (DT-02, DT-03).
- Media-baja: 1 (DT-04).
- Baja: 7 (DT-05 a DT-11).
- Total: 11.

## Notas de proceso

- Nota 14 de QA.md (no es defecto de la app): PLAN.md y DISEÑO.md.
  - En PLAN.md, T8 y T9 siguen sin marcar aunque `controllers/resumen.py` e `templates/inicio.html` existen.
  - BITACORA.md dice que DISEÑO.md no existe, y `glob` tampoco lo encuentra, aunque AGENTS.md dice que la carpeta trae ese kit.
  - La bitácora dice que se agregaron `.tabla-contenedor` y `.vacio a` a `static/estilos.css`. AGENTS.md pide no reescribir ese archivo. Añadir reglas no es reescribirlo, pero el equipo debe aprobarlo.
  - Pendiente: decisión del equipo humano. No se corrige aquí ni se cambia PLAN.md.
