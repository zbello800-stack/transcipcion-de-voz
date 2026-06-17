import sounddevice as sd 
import scipy.io.wavfile as wav 
import speech_recognition as sr 
from deep_translator import GoogleTranslator
import random

duration = 5 
sample_rate = 44100
max_errors = 3
puntaje = 0
errores = 0

palabras_por_nivel = {
    "facil": ["gato" ,"perro","manzana","leche","sol"],
    "medio":["platano", "escuela", "amigo","ventana","amarillo"],
    "dificil":["tecnologia", "universidad","mariposa", "informacion","pronunciacion"]
}
print("Bienvenido al juego!")
nivel = input("Elige el nivel de dificultad: facil, medio o dificil").lower()


while nivel not in palabras_por_nivel:
    print("Nivel no encontrado, intenta de nuevo.")
    nivel = input("Elige el nivel de dificultad: facil, medio o dificil").lower()

palabra_elegida = palabras_por_nivel[nivel]
random.shuffle(palabra_elegida) 
print(f"Has escogido jugar en el nivel: {nivel.capitalize()}")
print("Veras una palabra en español, intenta pronunciarla en ingles!")
recognizer = sr.Recognizer()
translator = GoogleTranslator()

for word in palabra_elegida:
    print(f"La palabra que debes decir en ingles es: {word}")

    print("Comienza hablar ahora...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1,dtype="int16")
    sd.wait()
    wav.write("grabacion.wav", sample_rate, recording)
    print("Grabacion completa, estamos reconociendo...")
    try:
        with sr.AudioFile("grabacion.wav") as source:
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio, language = "es-ES")
            translated = GoogleTranslator(source='es', target="en").translate(text)
            print("Tu dijistes:", text)

            if translated == text:
                print("La traduccion es correcta!")
                puntaje += 1 
            else:
                errores += 1 
                print(f"No esta bien, la traduccion era {translated}")
            if errores >= max_errors:
                print("El juego ha terminado, cometistes 3 errores!")
                break 
    except sr.UnknownValueError:
        errores += 1
        print("No te escuchamos muy bien ")
    except sr.RequestError as e:
        print(f"Error del servicio {e}")
        break 
print(f"Felicitaciones tu puntaje es {puntaje}")
