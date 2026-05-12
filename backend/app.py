from flask import Flask, jsonify
import random

app = Flask(__name__)

@app.route("/dados")
def dados():

    dados_falsos = []

    for i in range(20):

        dados_falsos.append({
            "temperatura": round(random.uniform(20, 35), 1),
            "ph": round(random.uniform(6, 8), 1),
            "qualidade_ar": random.randint(50, 100)
        })

    return jsonify(dados_falsos)

app.run(debug=True)