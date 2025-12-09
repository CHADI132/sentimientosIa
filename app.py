import os
from flask import Flask, render_template, request
from clasificador_emociones import clasificar_emocion

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/clasificar', methods=['POST'])
def clasificar():
    texto = request.form['texto']
    emocion = clasificar_emocion(texto)
    return render_template('index.html', emocion=emocion, texto=texto)

if __name__ == '__main__':
    app.run(debug=True)
