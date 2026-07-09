import os
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def inicio():
    # Flask busca automáticamente este archivo dentro de la carpeta /templates
    return render_template('index.html')

if __name__ == '__main__':
    # Render asigna un puerto dinámico mediante variables de entorno.
    # Si no existe (local), usa el puerto 5000 por defecto.
    puerto = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=puerto, debug=True)