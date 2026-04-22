# Generatore di Immagini Piatti con Hugging Face (Stable Diffusion XL)

Questa webapp genera immagini fotorealistiche di piatti partendo da titolo e descrizione, utilizzando il modello **Stable Diffusion XL** tramite le API di Hugging Face.

## Requisiti

- Python 3.8+
- Una API key di Hugging Face (gratuita)

## Installazione

1. **Clona o copia il progetto**

2. **Installa le dipendenze:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ottieni una API key:**
   - Vai su [Hugging Face](https://huggingface.co/)
   - Registrati o accedi con il tuo account
   - Vai su Settings > Access Tokens
   - Crea un nuovo token con permessi di lettura

4. **Configura la API key:**
   Crea un file `.env` nella cartella del progetto:
   ```bash
   HF_API_KEY=la_tua_api_key_qui
   ```

   Puoi copiare il file di esempio:
   ```bash
   cp .env.example .env
   ```
   E modificare il file `.env` con la tua API key.

## Utilizzo

1. **Avvia l'applicazione:**
   ```bash
   python app.py
   ```

2. **Apri il browser:**
   Vai su `http://127.0.0.1:5000`

3. **Inserisci i dati:**
   - **Titolo del piatto**: Il nome del piatto (es. "Pasta alla Carbonara")
   - **Descrizione**: Descrivi il piatto, ingredienti, presentazione, ecc.

4. **Genera l'immagine:**
   Clicca su "Genera Immagine" e attendi qualche secondo.

## Come funziona

L'applicazione utilizza il modello **stabilityai/stable-diffusion-xl-base-1.0** tramite le API di Hugging Face Inference. Il prompt viene automaticamente arricchito con parole chiave per migliorare la qualità dell'immagine e ottenere risultati fotorealistici.

## Struttura del progetto

```
food-image-app/
├── app.py                 # Backend Flask
├── requirements.txt       # Dipendenze Python
├── .env.example          # Esempio configurazione
├── README.md             # Questa guida
└── templates/
    └── index.html        # Interfaccia utente
```

## Note

- La prima generazione potrebbe richiedere più tempo (fino a 30 secondi)
- Le immagini vengono generate in alta risoluzione
- L'API ha dei limiti di utilizzo gratuiti, consulta la documentazione Hugging Face per i dettagli

## Risoluzione problemi

- **Errore 401**: Controlla che la API key sia corretta nel file `.env`
- **Errore 500**: Potresti aver superato i limiti dell'API o il servizio potrebbe essere temporaneamente non disponibile
- **Immagini lente**: La prima richiesta può essere più lenta perché il modello viene caricato

## Licenza

MIT License
