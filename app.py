from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False


@app.route("/", methods=["GET"])
def obtener_informacion():
    return jsonify({
        "nombre": "Sayner Daniel Pérez Fuentes",
        "carnet": "202404393",
        "cancion_favorita": "Qué Pasaría... - Rauw Alejandro y Bad Bunny",
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)