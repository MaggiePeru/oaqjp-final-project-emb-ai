# Detector de emociones con Python y Flask

[![CI](https://github.com/MaggiePeru/oaqjp-final-project-emb-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/MaggiePeru/oaqjp-final-project-emb-ai/actions)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)

Aplicación web que analiza un texto en inglés y devuelve las puntuaciones de **ira, asco, miedo, alegría y tristeza**, junto con la **emoción dominante**. Proyecto final del curso *Python Project for AI & Application Development* (IBM, Coursera).

> **English summary:** Flask web app that sends text to IBM's Watson NLP emotion service and shows the score for anger, disgust, fear, joy and sadness plus the dominant emotion. Includes input validation, error handling for service outages, unit tests with the external API mocked, and CI.

## Funciones

- Paquete `EmotionDetection` con la función `emotion_detector(texto)`.
- Servidor Flask (`server.py`) con la ruta `/emotionDetector` y una página web sencilla.
- Texto vacío → mensaje de "texto inválido" (HTTP 400).
- Servicio externo caído o con respuesta inesperada → mensaje claro (HTTP 503) en lugar de un error.
- 11 pruebas con `pytest`; el servicio de IBM se simula, así que corren sin conexión.

## Importante

El análisis usa un servicio de **Watson NLP alojado en el laboratorio de IBM Skills Network**. Ese servicio solo está disponible desde el entorno del curso y puede no responder fuera de él. En ese caso la app muestra el aviso de servicio no disponible; las pruebas siguen funcionando porque no dependen de él.

## Cómo ejecutarlo

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python server.py          # http://localhost:5000
```

## Pruebas

```bash
pip install -r requirements-dev.txt
pytest
flake8
```

## Estructura

```
EmotionDetection/emotion_detection.py   # lógica y llamada al servicio
server.py                               # aplicación Flask
templates/index.html, static/           # interfaz web
tests/                                  # pruebas con pytest
```

## Autora

Madeleine — [@MaggiePeru](https://github.com/MaggiePeru)
