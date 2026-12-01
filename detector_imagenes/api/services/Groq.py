import base64
import json
import os
import re
import requests

from dotenv import load_dotenv
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

load_dotenv()

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "qwen/qwen3.8-27b"


def identificar_imagen(imagen, prompt):
    try:
        image_bytes = imagen.read()
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')

        mime = getattr(imagen, "content_type", None) or "image/jpeg"

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise Exception("Falta la credencial de Groq")

        payload = {
            "model": GROQ_MODEL,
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
                                "url": f"data:{mime};base64,{image_b64}"
                            }
                        }
                    ]
                }
            ],
            "max_completion_tokens": 500
        }

        # Petición a Groq
        response = requests.post(
            GROQ_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=60
        )

        if not response.ok:
            print("========== ERROR GROQ ==========")
            print("Status:", response.status_code)
            print("Respuesta:", response.text)
            print("================================")

            raise Exception(
                f"Groq respondió {response.status_code}: {response.text}"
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
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise Exception("Falta la credencial de Groq")

        payload = {
            "model": GROQ_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_completion_tokens": 500
        }

        # Petición a Groq
        response = requests.post(
            GROQ_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=60
        )

        if not response.ok:
            print("========== ERROR GROQ ==========")
            print("Status:", response.status_code)
            print("Respuesta:", response.text)
            print("================================")

            raise Exception(
                f"Groq respondió {response.status_code}: {response.text}"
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