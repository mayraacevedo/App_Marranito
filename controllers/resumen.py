# controllers/resumen.py
# Controlador de la pagina de inicio (/): resumen del mes con la regla 50/30/20.
# Recibe la peticion, pide los movimientos a datos y el calculo a reglas,
# y devuelve la plantilla. No calcula nada aqui.

from flask import Blueprint, render_template

from models import reglas, datos

resumen_bp = Blueprint("resumen", __name__)


@resumen_bp.route("/", methods=["GET"])
def inicio():
    """Muestra el resumen del mes actual con la regla 50/30/20 y el semaforo."""
    mes = reglas.mes_actual()
    movimientos = datos.consultar_movimientos_por_mes(mes)
    resumen = reglas.calcular_resumen(movimientos)
    return render_template(
        "inicio.html",
        mes=mes,
        movimientos=movimientos,
        resumen=resumen,
    )
