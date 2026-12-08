"""Aplicación web Flask para la detección de emociones."""
from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import (
    ServicioNoDisponible,
    emotion_detector,
)

app = Flask("Emotion Detector")


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/emotionDetector')
def detectar_emocion():
    texto = request.args.get('textToAnalyze', '')
    try:
        resultado = emotion_detector(texto)
    except ServicioNoDisponible:
        return 'El servicio de análisis no está disponible en este momento.', 503

    if resultado['dominant_emotion'] is None:
        return '¡Texto inválido! ¡Por favor, inténtalo de nuevo!', 400

    return (
        f"Para la declaración dada, la respuesta del sistema es "
        f"'anger': {resultado['anger']}, 'disgust': {resultado['disgust']}, "
        f"'fear': {resultado['fear']}, 'joy': {resultado['joy']} y "
        f"'sadness': {resultado['sadness']}. "
        f"La emoción dominante es {resultado['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
