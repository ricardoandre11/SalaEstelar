from flask import Flask, render_template
from flask_socketio import SocketIO
import speech_recognition as sr

app = Flask(__name__)
app.config['SECRET_KEY'] = 'scodilson'
socketio = SocketIO(app, async_mode='threading')


PLANETAS = {
    "terra": "earth",
    "marte": "mars",
    "júpiter": "jupiter"
}

@app.route('/')
def index():
    return render_template('index.html')

def ouvir_microfone():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Fala só cassule lindo, estou a te ouvir... fale o planeta (terra, marte, júpiter)")

    while True:
        try:
            with mic as source:
                audio = recognizer.listen(source)
            comando = recognizer.recognize_google(audio, language="pt-PT").lower()
            print(f"Falaste o q?: {comando}")

            for palavra, planeta_id in PLANETAS.items():
                if palavra in comando:
                    print(f"Tirando o pé paraÇ {planeta_id}")
                    socketio.emit("mudar_planeta", {"destino": planeta_id})
                    break

        except sr.UnknownValueError:
            print("Falas gato, sabes né?... ")
        except sr.RequestError as e:
            print(f"Erro na tua voz: {e}")

@socketio.on('connect')
def conectado():
    print("Cliente conectado")
    socketio.start_background_task(ouvir_microfone)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
