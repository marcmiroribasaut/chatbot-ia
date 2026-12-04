from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()  # lee GEMINI_API_KEY del entorno

MODEL = "models/gemini-3.6-flash"  
SYSTEM = "Eres un asistente útil. Responde en español, de forma clara y breve."


def main():
    chat = client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(system_instruction=SYSTEM),
    )
    print("Chatbot listo. Escribe 'salir' para terminar.\n")

    while True:
        texto = input("Tú: ").strip()
        if texto.lower() in ("salir", "exit"):
            break
        if not texto:
            continue

        try:
            respuesta = chat.send_message(texto)
            print(f"\nBot: {respuesta.text}\n")
        except Exception as e:
            print(f"\n[Error: {e}]\n")


if __name__ == "__main__":
    main()