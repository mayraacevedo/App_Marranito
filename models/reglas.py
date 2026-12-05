# models/reglas.py
# Capa de reglas del negocio de la app Marranito.
# Aqui van las validaciones y calculos. No usa sqlite3.

from datetime import date

CATEGORIAS_PERMITIDAS = [
    "esenciales",
    "disfrute",
    "ahorro",
    "colchón",
    "renta fija",
    "renta variable",
    "imprevistos",
    "Por clasificar",
]

TIPOS_PERMITIDOS = ["ingreso", "gasto"]

MENSAJE_CATEGORIA_OBLIGATORIA = "la categoría es obligatoria"


def validar_categoria(categoria):
    """Valida que la categoria sea obligatoria y este en la lista permitida.

    Devuelve (es_valido, mensaje). Si no es valido, mensaje trae el error.
    """
    if categoria is None or str(categoria).strip() == "":
        return False, MENSAJE_CATEGORIA_OBLIGATORIA
    categoria = str(categoria).strip()
    if categoria not in CATEGORIAS_PERMITIDAS:
        return False, "categoría no permitida"
    return True, ""


def aplicar_signo(valor, tipo):
    """Devuelve el valor con el signo segun el tipo.

    Ingreso: positivo. Gasto: negativo.
    """
    try:
        valor = int(valor)
    except (TypeError, ValueError):
        valor = 0
    if tipo == "gasto":
        return -abs(valor)
    return abs(valor)


def tipo_es_valido(tipo):
    return tipo in TIPOS_PERMITIDOS


CATEGORIA_POR_CLASIFICAR = "Por clasificar"


def categoria_por_defecto_importacion():
    """Categoria que recibe todo movimiento importado desde el CSV."""
    return CATEGORIA_POR_CLASIFICAR


def tipo_segun_signo(valor):
    """Devuelve 'gasto' si el valor es negativo; 'ingreso' en otro caso."""
    return "gasto" if valor < 0 else "ingreso"


def preparar_fila_importada(fila):
    """Convierte una fila del CSV (fecha, descripcion, valor, saldo) en un movimiento.

    Devuelve un diccionario con fecha, descripcion, valor, categoria y tipo,
    o None si la fila no sirve (falta fecha, descripcion o valor, o el valor
    no es un entero). Las filas no válidas se descartan sin error.
    """
    fecha = (fila.get("fecha") or "").strip()
    descripcion = (fila.get("descripcion") or "").strip()
    valor_raw = (fila.get("valor") or "").strip()
    if not fecha or not descripcion or valor_raw == "":
        return None
    try:
        valor = int(valor_raw)
    except ValueError:
        return None
    tipo = tipo_segun_signo(valor)
    if not tipo_es_valido(tipo):
        return None
    return {
        "fecha": fecha,
        "descripcion": descripcion,
        "valor": valor,
        "categoria": categoria_por_defecto_importacion(),
        "tipo": tipo,
    }


def mes_actual():
    """Devuelve el mes actual en formato AAAA-MM."""
    hoy = date.today()
    return "{:04d}-{:02d}".format(hoy.year, hoy.month)


# --- Historia 2: resumen del mes y regla 50/30/20 ---

GRUPO_ESENCIALES = "esenciales"
GRUPO_DISFRUTE = "disfrute"
GRUPO_AHORRO_INVERSION = "ahorro_inversion"

# Categorias que entran en cada grupo de la regla 50/30/20.
CATEGORIAS_POR_GRUPO = {
    GRUPO_ESENCIALES: ["esenciales"],
    GRUPO_DISFRUTE: ["disfrute"],
    GRUPO_AHORRO_INVERSION: ["ahorro", "renta fija", "renta variable"],
}

# Imprevistos se muestra su total, pero no entra en el 50/30/20 ni en el semaforo.
CATEGORIA_IMPREVISTOS = "imprevistos"

LIMITE_ESENCIALES = 50      # rojo si el porcentaje supera este valor
LIMITE_DISFRUTE = 30        # rojo si el porcentaje supera este valor
MINIMO_AHORRO_INVERSION = 20  # rojo si el porcentaje queda por debajo de este valor

SEMAFORO_VERDE = "verde"
SEMAFORO_ROJO = "rojo"
SEMAFORO_SIN_DATOS = "sin_datos"


def _monto(valor):
    """Devuelve el monto absoluto como entero. Si el valor no sirve, devuelve 0."""
    try:
        return abs(int(valor))
    except (TypeError, ValueError):
        return 0


def _porcentaje(total, ingreso_neto):
    """Porcentaje de total frente al ingreso neto, sin decimales redondeados.

    Devuelve None si no hay ingreso neto positivo (no se divide entre cero).
    """
    if ingreso_neto <= 0:
        return None
    return total * 100 / ingreso_neto


def _semaforo_esenciales(pct):
    if pct is None:
        return SEMAFORO_SIN_DATOS
    return SEMAFORO_ROJO if pct > LIMITE_ESENCIALES else SEMAFORO_VERDE


def _semaforo_disfrute(pct):
    if pct is None:
        return SEMAFORO_SIN_DATOS
    return SEMAFORO_ROJO if pct > LIMITE_DISFRUTE else SEMAFORO_VERDE


def _semaforo_ahorro_inversion(pct):
    if pct is None:
        return SEMAFORO_SIN_DATOS
    return SEMAFORO_ROJO if pct < MINIMO_AHORRO_INVERSION else SEMAFORO_VERDE


def calcular_resumen(movimientos):
    """Calcula el resumen del mes con la regla 50/30/20.

    movimientos: lista de diccionarios con categoria, tipo y valor (los del mes).

    Reglas:
    - Ingreso neto: suma de los movimientos de tipo ingreso (incluye 'Por clasificar').
    - Totales por grupo: suma de montos de tipo gasto por categoria. Los movimientos
      'Por clasificar' no suman en ningun grupo hasta que se clasifiquen.
    - Porcentajes: total del grupo / ingreso neto x 100. Si no hay ingreso, son None.
    - Semaforo: esenciales rojo si > 50 %; disfrute rojo si > 30 %;
      ahorro e inversion rojo si < 20 %.

    Devuelve un diccionario con: ingreso_neto, hay_ingresos, totales, porcentajes,
    semaforo y desbalanceado.
    """
    ingreso_neto = 0
    totales = {
        GRUPO_ESENCIALES: 0,
        GRUPO_DISFRUTE: 0,
        GRUPO_AHORRO_INVERSION: 0,
        CATEGORIA_IMPREVISTOS: 0,
    }
    grupo_de_categoria = {
        categoria: grupo
        for grupo, categorias in CATEGORIAS_POR_GRUPO.items()
        for categoria in categorias
    }

    for movimiento in movimientos:
        tipo = movimiento.get("tipo")
        monto = _monto(movimiento.get("valor"))
        categoria = str(movimiento.get("categoria") or "").strip()

        if tipo == "ingreso":
            ingreso_neto += monto
            continue
        if tipo != "gasto":
            continue
        if categoria == CATEGORIA_IMPREVISTOS:
            totales[CATEGORIA_IMPREVISTOS] += monto
        elif categoria in grupo_de_categoria:
            totales[grupo_de_categoria[categoria]] += monto
        # "Por clasificar" y "colchón" no entran en ningun grupo de esta historia.

    pct_esenciales = _porcentaje(totales[GRUPO_ESENCIALES], ingreso_neto)
    pct_disfrute = _porcentaje(totales[GRUPO_DISFRUTE], ingreso_neto)
    pct_ahorro = _porcentaje(totales[GRUPO_AHORRO_INVERSION], ingreso_neto)

    semaforo = {
        GRUPO_ESENCIALES: _semaforo_esenciales(pct_esenciales),
        GRUPO_DISFRUTE: _semaforo_disfrute(pct_disfrute),
        GRUPO_AHORRO_INVERSION: _semaforo_ahorro_inversion(pct_ahorro),
    }

    def _redondear(pct):
        return None if pct is None else round(pct, 1)

    return {
        "ingreso_neto": ingreso_neto,
        "hay_ingresos": ingreso_neto > 0,
        "totales": totales,
        "porcentajes": {
            GRUPO_ESENCIALES: _redondear(pct_esenciales),
            GRUPO_DISFRUTE: _redondear(pct_disfrute),
            GRUPO_AHORRO_INVERSION: _redondear(pct_ahorro),
        },
        "semaforo": semaforo,
        "desbalanceado": SEMAFORO_ROJO in semaforo.values(),
    }
