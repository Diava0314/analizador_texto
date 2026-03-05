from flask import Flask
from flask import render_template
from flask import request
from logica import analizador_texto
app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", titulo_selecion={True}, opciones_a_analizar={}, resultado={}, caja_principal={}, reinicio={})


@app.route("/opciones_a_analizar", methods=["POST"])
def opciones_a_analizar():
    opcion = request.form.get("opcion")
    return render_template("index.html", caja_principal={True}, opcion_elegida=opcion)


@app.route("/analizar", methods=["POST"])
def analizar():
    texto = request.form.get("texto")
    opcion = request.form.get("opcion_elegida")
    resultado = analizador_texto(texto)
    return render_template("index.html", resultado=resultado, opcion_elegida=opcion)


@app.route("/reinicio", methods=["POST"])
def reinicio():
    return render_template("index.html", titulo_selecion={True}, reinicio={True})


if __name__ == "__main__":
    app.run(debug=True)