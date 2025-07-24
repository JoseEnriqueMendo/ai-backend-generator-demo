import os
import subprocess
import shutil
from dotenv import load_dotenv
from vertex_generate import generate_api_code
from save_code import save_code

# Carga variables de entorno
load_dotenv()
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = os.getenv("PATH_KEYS_BANK")

project_folder = "api-app"
index_file = os.path.join(project_folder, "index.js")

# 📝 Prompt del usuario
prompt = input("📝 Describe la app que quieres generar: ")

try:
    # 🧹 Eliminar carpeta previa si existe
    if os.path.exists(project_folder):
        print("🗑 Eliminando carpeta existente...")
        shutil.rmtree(project_folder)

    # 🧠 Genera el código
    code = generate_api_code(prompt)

    # 💾 Guarda el código y package.json
    save_code(code, folder=project_folder)
    print("✅ Código guardado en 'api-app'.")

    # 🔍 Verifica que npm esté disponible
    npm_path = shutil.which("npm")
    if not npm_path:
        raise FileNotFoundError("❌ npm no se encontró en el PATH. Asegúrate de tener Node.js instalado correctamente.")

    # 📦 Ejecuta npm install
    print("📦 Instalando dependencias...")
    result = subprocess.run(
        [npm_path, "install"],
        cwd=project_folder,
        check=True,
        capture_output=True,
        text=True
    )
    print("✅ Dependencias instaladas correctamente.")

    # ▶️ Ejecuta el servidor
    print(f"▶️ Ejecutando {index_file}...")
    subprocess.run(["node", index_file], check=True)

except subprocess.CalledProcessError as e:
    print(f"❌ Error al ejecutar comando: {e}")
    print("STDOUT:", e.stdout)
    print("STDERR:", e.stderr)
except Exception as e:
    print(f"❌ Error general: {e}")
