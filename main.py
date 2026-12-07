import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("API KEY tidak ditemukan!")
    exit()

client = genai.Client(api_key=API_KEY)

print("=== PYTHON LLM API TEXT ASSISTANT ===")

while True:
    pertanyaan = input("\nMasukkan pertanyaan (ketik 'exit' untuk keluar): ")

    if pertanyaan.lower() == "exit":
        print("Program selesai. Terima kasih!")
        break

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=pertanyaan
        )

        print("\n=== JAWABAN AI ===")
        print(response.text)

    except Exception as error:
        print("\nTerjadi kesalahan:", error)
