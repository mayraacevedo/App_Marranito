# app.py
# App Flask de Marranito. Crea la app en la variable `app`, inicializa la base
# de datos al arrancar y registra los controladores.

from flask import Flask

from models.datos import inicializar_base_de_datos
from controllers.movimientos import movimientos_bp
from controllers.resumen import resumen_bp

app = Flask(__name__)
app.secret_key = "marranito-app-clave-secreta"

inicializar_base_de_datos()

app.register_blueprint(movimientos_bp)
app.register_blueprint(resumen_bp)


if __name__ == "__main__":
    app.run(host="localhost", port=5000, debug=True)
