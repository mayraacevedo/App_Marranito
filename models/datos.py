# models/datos.py
# Capa de datos de la app Marranito.
# Es el UNICO archivo que usa sqlite3.
# Base de datos: datos.db. Tabla: movimientos.

import os
import sqlite3

if os.environ.get("VERCEL"):
    RUTA_BASE_DATOS = os.path.join("/tmp", "datos.db")
else:
    RUTA_BASE_DATOS = "datos.db"


def _conectar():
    """Abre una conexión a la base de datos SQLite."""
    return sqlite3.connect(RUTA_BASE_DATOS)


def inicializar_base_de_datos():
    """Crea la tabla movimientos si no existe."""
    conexion = _conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                valor INTEGER NOT NULL,
                categoria TEXT NOT NULL,
                tipo TEXT NOT NULL
            )
            """
        )
        conexion.commit()
    finally:
        conexion.close()


def guardar_movimiento(fecha, descripcion, valor, categoria, tipo):
    """Guarda un movimiento y devuelve su id."""
    conexion = _conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            INSERT INTO movimientos (fecha, descripcion, valor, categoria, tipo)
            VALUES (?, ?, ?, ?, ?)
            """,
            (fecha, descripcion, valor, categoria, tipo),
        )
        conexion.commit()
        return cursor.lastrowid
    finally:
        conexion.close()


def consultar_movimientos_por_mes(mes):
    """Devuelve los movimientos de un mes (mes en formato AAAA-MM)."""
    conexion = _conectar()
    try:
        conexion.row_factory = sqlite3.Row
        cursor = conexion.cursor()
        cursor.execute(
            """
            SELECT id, fecha, descripcion, valor, categoria, tipo
            FROM movimientos
            WHERE substr(fecha, 1, 7) = ?
            ORDER BY fecha DESC, id DESC
            """,
            (mes,),
        )
        filas = cursor.fetchall()
        return [dict(fila) for fila in filas]
    finally:
        conexion.close()


def consultar_movimientos_por_categoria(categoria):
    """Devuelve los movimientos de una categoria."""
    conexion = _conectar()
    try:
        conexion.row_factory = sqlite3.Row
        cursor = conexion.cursor()
        cursor.execute(
            """
            SELECT id, fecha, descripcion, valor, categoria, tipo
            FROM movimientos
            WHERE categoria = ?
            ORDER BY fecha DESC, id DESC
            """,
            (categoria,),
        )
        filas = cursor.fetchall()
        return [dict(fila) for fila in filas]
    finally:
        conexion.close()


def consultar_todos_los_movimientos():
    """Devuelve todos los movimientos, incluidos los 'Por clasificar'."""
    conexion = _conectar()
    try:
        conexion.row_factory = sqlite3.Row
        cursor = conexion.cursor()
        cursor.execute(
            """
            SELECT id, fecha, descripcion, valor, categoria, tipo
            FROM movimientos
            ORDER BY fecha DESC, id DESC
            """
        )
        filas = cursor.fetchall()
        return [dict(fila) for fila in filas]
    finally:
        conexion.close()
