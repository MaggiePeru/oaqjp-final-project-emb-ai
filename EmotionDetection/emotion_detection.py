"""Detección de emociones en un texto usando el servicio Watson NLP
del laboratorio de IBM Skills Network."""
import requests

URL = (
    'https://sn-watson-emotion.labs.skills.network/'
    'v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
)
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
EMOCIONES = ('anger', 'disgust', 'fear', 'joy', 'sadness')


class ServicioNoDisponible(Exception):
    """El servicio externo no respondió o devolvió datos inesperados."""


def _resultado_vacio():
    resultado = {emocion: None for emocion in EMOCIONES}
    resultado['dominant_emotion'] = None
    return resultado


def emotion_detector(text_to_analyze):
    """Devuelve las puntuaciones de cada emoción y la emoción dominante.

    - Texto vacío o en blanco -> todos los valores son None.
    - Servicio caído o respuesta inesperada -> lanza ServicioNoDisponible.
    """
    if not text_to_analyze or not text_to_analyze.strip():
        return _resultado_vacio()

    payload = {"raw_document": {"text": text_to_analyze}}
    try:
        response = requests.post(URL, json=payload, headers=HEADERS, timeout=10)
    except requests.RequestException as error:
        raise ServicioNoDisponible(str(error)) from error

    if response.status_code == 400:
        return _resultado_vacio()
    if response.status_code != 200:
        raise ServicioNoDisponible(f'El servicio respondió {response.status_code}')

    try:
        emotions = response.json()['emotionPredictions'][0]['emotion']
        resultado = {emocion: emotions[emocion] for emocion in EMOCIONES}
    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise ServicioNoDisponible('Respuesta inesperada del servicio') from error

    resultado['dominant_emotion'] = max(resultado, key=resultado.get)
    return resultado
