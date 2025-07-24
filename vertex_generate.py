import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

def init_genai():
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = os.getenv("PATH_KEYS_BANK")
    genai.configure()  

def generate_api_code(prompt: str) -> str:
    init_genai()
    model = genai.GenerativeModel("gemini-1.5-pro")
    response = model.generate_content(f"""
Genera un archivo en JavaScript usando Express.js que cree una API para lo siguiente:
"{prompt}"

La API debe ser REST, usar datos en memoria y exponer rutas CRUD.
No incluyas explicaciones, solo el código.
El codigo debe estar en "type": "module" y usar import/export.
""")

    raw_code = response.text.strip()

    # ✅ Limpia los ```javascript ... ``` y los ```
    if raw_code.startswith("```"):
        lines = raw_code.splitlines()
        # Filtra las líneas que no son las marcas de código
        lines = [line for line in lines if not line.strip().startswith("```")]
        cleaned_code = "\n".join(lines)
    else:
        cleaned_code = raw_code

    return cleaned_code