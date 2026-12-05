# controllers/movimientos.py
# Controlador de movimientos: guardar a mano e importar CSV.
# Recibe la peticion, llama a las reglas y a los datos, y devuelve plantilla o redireccion.

import csv
import io

from flask import Blueprint, request, redirect, render_template, flash

from models import reglas, datos

movimientos_bp = Blueprint("movimientos", __name__)


@movimientos_bp.route("/movimientos", methods=["GET"])
def listar():
    """Muestra el formulario, el importador y la lista de movimientos del mes."""
    mes = request.args.get("mes") or reglas.mes_actual()
    movimientos = datos.consultar_movimientos_por_mes(mes)
    return render_template(
        "movimientos.html",
        movimientos=movimientos,
        categorias=reglas.CATEGORIAS_PERMITIDAS,
        mes=mes,
    )


@movimientos_bp.route("/movimientos/guardar", methods=["POST"])
def guardar():
    """Guarda un movimiento del formulario. Error si falta la categoria."""
    fecha = request.form.get("fecha", "").strip()
    descripcion = request.form.get("descripcion", "").strip()
    valor_raw = request.form.get("valor", "").strip()
    categoria = request.form.get("categoria", "").strip()
    tipo = request.form.get("tipo", "").strip()

    es_valido, mensaje = reglas.validar_categoria(categoria)
    if not es_valido:
        flash(mensaje, "error")
        return redirect("/movimientos")

    valor = reglas.aplicar_signo(valor_raw, tipo)
    datos.guardar_movimiento(fecha, descripcion, valor, categoria, tipo)
    flash("Movimiento guardado correctamente", "exito")
    return redirect("/movimientos")


@movimientos_bp.route("/movimientos/importar", methods=["POST"])
def importar_csv():
    """Importa un extracto CSV (separador punto y coma).

    Columnas: fecha, descripcion, valor, saldo.
    Valores negativos = gasto. Cada movimiento queda "Por clasificar".
    """
    archivo = request.files.get("archivo")
    if not archivo or archivo.filename == "":
        flash("No se selecciono un archivo", "error")
        return redirect("/movimientos")

    texto = archivo.read().decode("utf-8-sig")
    lector = csv.DictReader(io.StringIO(texto), delimiter=";")

    importados = 0
    for fila in lector:
        movimiento = reglas.preparar_fila_importada(fila)
        if movimiento is None:
            continue
        datos.guardar_movimiento(
            movimiento["fecha"],
            movimiento["descripcion"],
            movimiento["valor"],
            movimiento["categoria"],
            movimiento["tipo"],
        )
        importados += 1

    flash(
        "Se importaron {} movimientos. Quedan 'Por clasificar' hasta asignarles una categoria.".format(
            importados
        ),
        "exito",
    )
    return redirect("/movimientos")
