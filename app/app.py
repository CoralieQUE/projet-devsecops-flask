import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message="Hello from Flask", version=os.getenv("APP_VERSION", "dev"))


@app.get("/healthz")
def healthz():
    return jsonify(status="ok"), 200


@app.get("/info")
def info():
    return jsonify(app="flask-demo", status="running"), 200


def fonction_non_testee(valeur):
    resultat = valeur + 1
    resultat += 2
    resultat += 3
    resultat += 4
    resultat += 5
    resultat += 6
    resultat += 7
    resultat += 8
    resultat += 9
    resultat += 10
    return resultat
