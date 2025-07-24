import os

def save_code(code: str, folder="api-app") -> str:
    # Asegúrate de crear la carpeta de nuevo
    os.makedirs(folder, exist_ok=True)

    # Ruta completa del archivo principal
    file_path = os.path.join(folder, "index.js")

    # Guarda el código en index.js
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(code.strip())  # .strip() elimina saltos de línea innecesarios

    # Crea package.json básico con soporte ESM
    package_json = {
        "name": "ai-api-app",
        "version": "1.0.0",
        "type": "module",
        "main": "index.js",
        "scripts": {
            "start": "node index.js"
        },
        "dependencies": {
            "express": "^4.18.2",
            "body-parser": "^1.20.2"
        }
    }

    import json
    with open(os.path.join(folder, "package.json"), "w", encoding="utf-8") as f:
        json.dump(package_json, f, indent=2)

    return file_path
