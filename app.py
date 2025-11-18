from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)
app.secret_key = "clave_segura"

API_KEY = "ZXBQ7Rlx7lSW7snkFq8QOtceegmeDbEflY0x7n7m"
USDA_LIST_URL = "https://api.nal.usda.gov/fdc/v1/foods/list"

TRADUCCION_TIPOS = {
    "Branded": "Marca comercial",
    "Foundation": "Fundación de datos",
    "Survey (FNDDS)": "Encuesta nutricional",
    "SR Legacy": "Base de datos histórica",
    "Experimental": "Experimental"
}

def traducir_item(item):
    if "dataType" in item:
        item["dataType"] = TRADUCCION_TIPOS.get(item["dataType"], item["dataType"])
    return item


@app.route('/')
def index():
    return render_template("index.html")


@app.route('/lista')
def lista():
    page = request.args.get("page", 1)
    size = request.args.get("size", 25)

    params = {
        "api_key": API_KEY,
        "pageNumber": page,
        "pageSize": size
    }

    response = requests.get(USDA_LIST_URL, params=params)

    print("URL consultada:", response.url)
    print("Respuesta:", response.text)

    if response.status_code == 200:
        data = response.json()

        data = [traducir_item(item) for item in data]

        return render_template("lista.html", datos=data, page=page, size=size)
    else:
        return jsonify({"error": "No se pudo obtener datos de la API"}), 500


if __name__ == '__main__':
    app.run(debug=True)