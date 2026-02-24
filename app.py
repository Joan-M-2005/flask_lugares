from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/buscar', methods=['GET', 'POST'])
def buscar():
    if request.method == 'POST':
        categoria = request.form['categoria'] # Ej. "Hospitales"
        ciudad = request.form['ciudad']       # Ej. "Celaya"
        
        # Unimos ambas palabras para la búsqueda
        query = f"{categoria} en {ciudad}"
        
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": query,
            "format": "json",
            "limit": 5 # Pedimos hasta 5 resultados
        }
        headers = {
            "User-Agent": "Flask-Lugares-App-UTNG"
        }
        
        try:
            response = requests.get(url, params=params, headers=headers)
            data = response.json()
            
            if data:
                # Enviamos toda la lista de lugares encontrados a la plantilla
                return render_template('map.html', lugares=data, busqueda=query)
            else:
                return render_template('map.html', error=True)
                
        except Exception as e:
            print(f"Error: {e}")
            return render_template('map.html', error=True)

    return render_template('map.html')

if __name__ == '__main__':
    app.run(debug=True)