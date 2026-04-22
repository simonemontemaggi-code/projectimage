import os
import requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Carica le variabili d'ambiente dal file .env
load_dotenv()

app = Flask(__name__)

# Configura la tua API key di Hugging Face
HF_API_KEY = os.getenv("HF_API_KEY", "")
HF_API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"

headers = {"Authorization": f"Bearer {HF_API_KEY}"}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_image():
    data = request.get_json()
    title = data.get('title', '')
    description = data.get('description', '')
    
    if not title or not description:
        return jsonify({'error': 'Titolo e descrizione sono obbligatori'}), 400
    
    # Crea il prompt per l'immagine
    prompt = f"Fotorealistico, alta qualità, immagine professionale di cibo: {title}. {description}, illuminazione da studio, dettagli nitidi, 8k"
    
    try:
        # Usa le API di Hugging Face per generare immagini con Stable Diffusion XL
        response = requests.post(HF_API_URL, headers=headers, json={"inputs": prompt})
        
        if response.status_code == 200:
            # Converti la risposta in base64 per mostrarla nell'HTML
            import base64
            image_base64 = base64.b64encode(response.content).decode('utf-8')
            image_url = f"data:image/png;base64,{image_base64}"
            return jsonify({'image': image_url})
        else:
            return jsonify({'error': f'Errore nella generazione dell\'immagine: {response.text}'}), response.status_code
    except Exception as e:
        return jsonify({'error': f'Errore: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
