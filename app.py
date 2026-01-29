import random
from flask import Flask, render_template


app = Flask(__name__)

@app.route("/")
def pagina_index():
    return "<h1>Meu WebService</h1>"

@app.route("/mensagem")
def pagina_mensagem():
    return "oi"

@app.route("/poesia")
def pagina_poesia():
    lista_cores = ["blue", "red", "yellow", "green", "violet"]
    cor_escolhida = random.choice(lista_cores)
    return render_template("poesia.html", cor_html = cor_escolhida)

@app.route("/historia")
def pagina_historia():
    lista_verbos = ["correr", "andar", "comer", "beber","escrever"]
    lista_animais = ["cachorro", "gato", "cavalo", "vaca", "ovelha"]
    lista_lugares = ["cidade", "jardim", "bairro", "parque", "avenida"]
    lista_objetos = ["mesa", "cadeira", "sofá", "cama", "armário"]

    animal_escolhido = random.choice(lista_animais)
    verbo_escolhido = random.choice(lista_verbos)
    objetos_escolhido = random.choice(lista_objetos)
    lugares_escolhido = random.choice(lista_lugares)
    return render_template("poesia.html", animal_html = animal_escolhido,
                           verbo_html = verbo_escolhido,
                           lugar_html = lugares_escolhido,
                           objeto_html = objetos_escolhido)


app.run(host="0.0.0.0",port=8080, debug=True)