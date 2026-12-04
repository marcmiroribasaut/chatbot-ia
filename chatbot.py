import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

MODEL = "models/gemini-3.6-flash"  
SYSTEM = "Eres un asistente útil. Responde en español, de forma clara y breve."
ARCHIVO = Path("historial.json")


def cargar_historial():
    if ARCHIVO.exists():
        return json.loads(ARCHIVO.read_text(encoding="utf-8"))
    return []


def guardar_historial(mensajes):
    ARCHIVO.write_text(
        json.dumps(mensajes, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def main():
    mensajes = cargar_historial()
    history = [
        types.Content(role=m["role"], parts=[types.Part(text=m["text"])])
        for m in mensajes
    ]
    chat = client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=SYSTEM),
        history=history,
    )

    if mensajes:
        print(f"Conversación anterior recuperada ({len(mensajes)} mensajes).")
    print("Chatbot listo. Escribe 'salir' para terminar.\n")

    while True:
        texto = input("Tú: ").strip()
        if texto.lower() in ("salir", "exit"):
            break
        if not texto:
            continue

        try:
            print("\nBot: ", end="", flush=True)
            respuesta = ""
            for trozo in chat.send_message_stream(texto):
                if trozo.text:
                    print(trozo.text, end="", flush=True)
                    respuesta += trozo.text
            print("\n")

            mensajes.append({"role": "user", "text": texto})
            mensajes.append({"role": "model", "text": respuesta})
            guardar_historial(mensajes)
        except Exception as e:
            print(f"\n[Error: {e}]\n")


if __name__ == "__main__":
    main()


