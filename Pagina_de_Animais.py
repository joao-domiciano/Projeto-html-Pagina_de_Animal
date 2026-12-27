from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('Pagina Inicial.html')


@app.route('/tatu-bola')
def tatu_bola():
    return render_template('Pagina01-Tatu-bola.html')


@app.route('/arara-azul')
def arara_azul():
    return render_template('Pagina02-Arara Azul.html')


@app.route('/leao')
def leao():
    return render_template('Pagina03-Leão.html')


@app.route('/falcao-peregrino')
def falcao_peregrino():
    return render_template('Pagina04-Falcão Peregrino.html')


@app.route('/agua-viva')
def agua_viva():
    return render_template('Pagina05-Agua Viva.html')


@app.route('/orca')
def orca():
    return render_template('Pagina06-orca.html')


@app.route('/sobre-nos')
def sobre_nos():
    return render_template('Sobre Nós.Html')


@app.route('/suporte')
def suporte():
    return render_template('Suporte.html')


if __name__ == "__main__":
    app.run(debug=True)
