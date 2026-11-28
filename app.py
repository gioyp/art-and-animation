from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    if os.path.exists('templates/index.html'):
        return render_template('index.html')
    return send_from_directory('.', 'index.html')

@app.route('/dibujo')
def dibujo():
    if os.path.exists('templates/dibujo.html'):
        return render_template('dibujo.html')
    # si lo tienes suelto en la carpeta
    for f in ['dibujo.html', 'draw.html', 'dibujo/index.html']:
        if os.path.exists(f):
            return send_from_directory('.', f)
    return "No se encontro dibujo.html - revisa que si exista el archivo", 404

@app.route('/animacion')
def animacion():
    if os.path.exists('templates/animacion.html'):
        return render_template('animacion.html')
    for f in ['animacion.html', 'animation.html']:
        if os.path.exists(f):
            return send_from_directory('.', f)
    return "No se encontro animacion.html", 404

if __name__ == '__main__':
    app.run()