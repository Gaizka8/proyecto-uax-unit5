"""
App demo del Proyecto Unit 5 - Rol C (Application & PaaS Lead)
--------------------------------------------------------------
Es una aplicacion minima en Flask que se despliega en Heroku.
Su unico objetivo es demostrar el ciclo completo:
  Terraform (Rol A) -> Ansible (Rol B) -> PaaS (Rol C)

Rutas:
  /            pagina principal con datos del despliegue
  /health      endpoint de comprobacion
  /api/info    datos en formato JSON
"""

import os
from datetime import datetime
from flask import Flask, render_template, jsonify

app = Flask(__name__)

APP_NAME = "WebApp UAX Unit 5"
APP_VERSION = "1.0.0"
PROYECTO = "proyecto-uax"


@app.route("/")
def home():
    datos = {
        "app_nombre": APP_NAME,
        "app_version": APP_VERSION,
        "proyecto": PROYECTO,
        "entorno": os.environ.get("APP_ENV", "heroku"),
        "region": os.environ.get("REGION", "us-east-1"),
        "fecha": datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }
    return render_template("index.html", **datos)


@app.route("/health")
def health():
    return jsonify(status="ok", app=APP_NAME, version=APP_VERSION), 200


@app.route("/api/info")
def info():
    return jsonify(
        app=APP_NAME,
        version=APP_VERSION,
        proyecto=PROYECTO,
        entorno=os.environ.get("APP_ENV", "heroku"),
        region=os.environ.get("REGION", "us-east-1"),
        fecha_utc=datetime.utcnow().isoformat(timespec="seconds") + "Z",
    )


if __name__ == "__main__":
    # Heroku pasa el puerto por la variable de entorno PORT
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
