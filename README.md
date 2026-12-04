# Chatbot IA por terminal

Chatbot en Python que conversa usando la API de Google Gemini.

## Qué hace
- Conversación por terminal con respuestas en streaming
- Mantiene el contexto de la conversación
- Guarda el historial en un archivo y lo recupera al reiniciar

## Instalación
1. Clona el repo y crea un entorno virtual: `python -m venv .venv`
2. Instala dependencias: `pip install google-genai python-dotenv`
3. Crea un archivo `.env` con tu clave: `GEMINI_API_KEY=tu_clave`
4. Ejecuta: `python chatbot.py`

## Tecnologías
Python, Google Gemini API (google-genai)