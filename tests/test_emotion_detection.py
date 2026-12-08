from unittest.mock import MagicMock, patch

import pytest
import requests

from EmotionDetection.emotion_detection import ServicioNoDisponible, emotion_detector
from server import app

RESPUESTA_OK = {
    'emotionPredictions': [{
        'emotion': {
            'anger': 0.01, 'disgust': 0.02, 'fear': 0.03,
            'joy': 0.9, 'sadness': 0.04,
        }
    }]
}


def respuesta(status=200, datos=None):
    mock = MagicMock()
    mock.status_code = status
    mock.json.return_value = datos if datos is not None else RESPUESTA_OK
    return mock


@patch('EmotionDetection.emotion_detection.requests.post')
def test_devuelve_emociones_y_la_dominante(post):
    post.return_value = respuesta()
    resultado = emotion_detector('I love this')
    assert resultado['joy'] == 0.9
    assert resultado['dominant_emotion'] == 'joy'
    assert set(resultado) == {
        'anger', 'disgust', 'fear', 'joy', 'sadness', 'dominant_emotion'
    }


@pytest.mark.parametrize('texto', ['', '   ', None])
@patch('EmotionDetection.emotion_detection.requests.post')
def test_texto_vacio_no_llama_al_servicio(post, texto):
    resultado = emotion_detector(texto)
    assert resultado['dominant_emotion'] is None
    post.assert_not_called()


@patch('EmotionDetection.emotion_detection.requests.post')
def test_error_400_devuelve_valores_vacios(post):
    post.return_value = respuesta(400)
    assert emotion_detector('x')['dominant_emotion'] is None


@patch('EmotionDetection.emotion_detection.requests.post')
def test_servicio_caido(post):
    post.side_effect = requests.ConnectionError('sin red')
    with pytest.raises(ServicioNoDisponible):
        emotion_detector('hola')


@patch('EmotionDetection.emotion_detection.requests.post')
def test_respuesta_inesperada(post):
    post.return_value = respuesta(200, {'otra': 'cosa'})
    with pytest.raises(ServicioNoDisponible):
        emotion_detector('hola')


@pytest.fixture
def cliente():
    return app.test_client()


@patch('EmotionDetection.emotion_detection.requests.post')
def test_ruta_detector_responde_con_la_emocion_dominante(post, cliente):
    post.return_value = respuesta()
    res = cliente.get('/emotionDetector', query_string={'textToAnalyze': 'I love this'})
    assert res.status_code == 200
    assert 'La emoción dominante es joy' in res.get_data(as_text=True)


def test_ruta_detector_texto_vacio(cliente):
    res = cliente.get('/emotionDetector', query_string={'textToAnalyze': ''})
    assert res.status_code == 400
    assert 'Texto inválido' in res.get_data(as_text=True)


@patch('EmotionDetection.emotion_detection.requests.post')
def test_ruta_detector_servicio_caido(post, cliente):
    post.side_effect = requests.Timeout()
    res = cliente.get('/emotionDetector', query_string={'textToAnalyze': 'hola'})
    assert res.status_code == 503


def test_pagina_principal(cliente):
    res = cliente.get('/')
    assert res.status_code == 200
    assert 'Emotion Detection' in res.get_data(as_text=True)
