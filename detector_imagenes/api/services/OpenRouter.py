import base64
import json
import os
import re
import requests

from dotenv import load_dotenv

load_dotenv()

URL = "https://openrouter.ai/api/v1/chat/completions"

MODEL_TEXTO = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"
MODEL_IMAGEN = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"


def identificar_imagen(imagen, prompt):
    try:
        image_bytes = imagen.read()
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')

        openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

        if not openrouter_api_key:
            raise Exception("Faltan las credenciales de OpenRouter")

        headers = {
            "Authorization": f"Bearer {openrouter_api_key}",

            "Content-Type": "application/json",
        }

        payload = {
            "model": MODEL_IMAGEN,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_b64}"
                            }
                        }
                    ]
                }
            ],
            "max_tokens": 2000
        }

        # Petición a OpenRouter
        response = requests.post(URL, headers=headers, json=payload, timeout=60)

        if not response.ok:
            print("========== ERROR OPENROUTER ==========")
            print("Status:", response.status_code)
            print("Respuesta:", response.text)
            print("======================================")

            raise Exception(
                f"OpenRouter respondió {response.status_code}: {response.text}"
            )

        datos = response.json()

        texto_ia = datos["choices"][0]["message"]["content"] or ""

        if isinstance(texto_ia, dict):
            resultado_json = texto_ia
        else:
            texto_limpio = re.sub(r"```json\s*|```", "", str(texto_ia)).strip()
            try:
                resultado_json = json.loads(texto_limpio)
            except json.JSONDecodeError:
                resultado_json = {"resultado_texto": texto_limpio}

        return resultado_json

    except Exception as e:
        raise Exception(f"Error al obtener información: {str(e)}")


def obtener_informacion(prompt):
    try:
        openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

        if not openrouter_api_key:
            raise Exception("Faltan las credenciales de OpenRouter")

        headers = {
            "Authorization": f"Bearer {openrouter_api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": MODEL_TEXTO,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": 500
        }

        # Petición a OpenRouter
        response = requests.post(URL, headers=headers, json=payload, timeout=60)

        if not response.ok:
            print("========== ERROR OPENROUTER ==========")
            print("Status:", response.status_code)
            print("Respuesta:", response.text)
            print("======================================")

            raise Exception(
                f"OpenRouter respondió {response.status_code}: {response.text}"
            )

        datos = response.json()

        texto_ia = datos["choices"][0]["message"]["content"] or ""

        if isinstance(texto_ia, dict):
            resultado_json = texto_ia
        else:
            texto_limpio = re.sub(r"```json\s*|```", "", str(texto_ia)).strip()
            print(texto_limpio)
            try:
                resultado_json = json.loads(texto_limpio)
            except json.JSONDecodeError:
                resultado_json = {"resultado_texto": texto_limpio}

        return resultado_json

    except Exception as e:
        raise Exception(f"Error al obtener información: {str(e)}")
