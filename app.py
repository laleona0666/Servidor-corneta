import os
import ssl
from flask import Flask, request, jsonify
import paho.mqtt.publish as publish

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Servidor corneta activo"

@app.route("/sonar", methods=["POST"])
def sonar():
    if request.headers.get("X-Token") != os.environ.get("API_TOKEN"):
        return jsonify(error="token invalido"), 401
    datos = request.get_json(silent=True) or {}
    mensaje = str(datos.get("mensaje", "sonar"))
    publish.single(
        os.environ["MQTT_TOPIC"],
        payload=mensaje,
        hostname=os.environ["MQTT_HOST"],
        port=int(os.environ.get("MQTT_PORT", "8883")),
        auth={
            "username": os.environ["MQTT_USER"],
            "password": os.environ["MQTT_PASS"],
        },
        tls={"tls_version": ssl.PROTOCOL_TLS_CLIENT},
    )
    return jsonify(ok=True, mensaje=mensaje)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
