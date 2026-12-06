# AI backend generator

Describe an API in plain language and get a **running Express.js server** in seconds.

```
📝 Describe the app you want to generate: a users API with name and email
🧠 Gemini writes index.js → 💾 saved to api-app/ → 📦 npm install → ▶️ node index.js
```

## How it works

1. `main.py` asks for a description of the API.
2. `vertex_generate.py` prompts **Gemini 1.5 Pro** to write a REST API with CRUD routes (Express, ES modules, in-memory data) and strips the markdown fences from the answer.
3. `save_code.py` writes `index.js` and a `package.json` into `api-app/`.
4. The script installs dependencies and starts the server on port 3000.

`api-app/` holds a sample output (a users CRUD API).

## Stack

Python · Gemini (Google Generative AI) · Node.js · Express.js · prompt engineering for code generation

## Run it

```bash
pip install -r requirements.txt
cp env.scheme.txt .env   # set PATH_KEYS_BANK to your GCP service-account key
python main.py
```

Requires Node.js and npm on the PATH.

> Demo project: generated code runs without review, so use it only on your own machine.
