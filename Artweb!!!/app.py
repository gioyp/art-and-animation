import os

from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')
@app.route('/dibujo')
def dibujo():
    return render_template('Dibujo.html')
@app.route('/animacion')
def animacion():
    return render_template('Animacion.html')


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)