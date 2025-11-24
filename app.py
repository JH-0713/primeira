# importar bibliotecas
from flask import Flask, render_template,redirect, url_for

app = Flask(__name__)

@app.route('/')
def hello_world():
    return ('Hello, World!/ Ola mundo!')

@app.route('/index')
def home():
    return render_template('index.html')

@app.route('/mercado')
def func_mercado():
    return render_template("mercado.html")

@app.route('/estudantes')
def func_estudantes():
    return render_template("estudantes.html")

@app.route('/pessoa')
def func_pessoa():
    var_conteudo = 'Sera exibido no arquivo base'
    return render_template('pessoa.html', enviar_conteudo_html=var_conteudo)

if __name__ == '__main__':
    app.run(debug=True)
