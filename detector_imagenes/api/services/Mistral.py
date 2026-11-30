from mistralai import Mistral

import base64
import json
import os
import re
import requests

from dotenv import load_dotenv
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

model = "mistral-large-latest"


def identificar_imagen(imagen, prompt):
    try:
        image_bytes = imagen.read()
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')

        mistral_api_key = os.getenv("MISTRAL_API_KEY") 
        client = Mistral(api_key=mistral_api_key)
    
        if not client:
            raise Exception("Faltan las credenciales de Mistral")


        payload = {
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
                "max_tokens": 500
            }
            
        # Petición a Mistral
        response = client.chat.complete(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": payload,
                },
            ],
        )
            
        if not response.ok:
            print("========== ERROR MISTRAL ==========")
            print("Status:", response.status_code)
            print("Respuesta:", response.text)
            print("======================================")
    
            raise Exception(
                f"Mistral respondió {response.status_code}: {response.text}"
            )
            
        datos = response.json()
                   
        resultado_ai = datos.get("result", {})            
        texto_ia = resultado_ai.get("response") or resultado_ai.get("text") or ""
            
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
        mistral_api_key = os.getenv("MISTRAL_API_KEY") 
        client = Mistral(api_key=mistral_api_key)
            
        if not client:
            raise Exception("Faltan las credenciales de Mistral")
    
        payload = {
               "messages": [
                {
                    "role": "user",
                    "content": [
                    {
                        "type": "text", 
                        "text": prompt
                    },
                    ]
                }
                ],
                "max_tokens": 500
            }

                
        # Petición a Mistral
        response = client.chat.complete(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": payload,
                },
            ],
        )
            
            
        if not response.ok:
            print("========== ERROR MISTRAL ==========")
            print("Status:", response.status_code)
            print("Respuesta:", response.text)
            print("======================================")

            raise Exception(
                f"Mistral respondió {response.status_code}: {response.text}"
            )
            
        datos = response.json()
                   
        resultado_ai = datos.get("result", {})            
        texto_ia = resultado_ai.get("response") or resultado_ai.get("text") or ""
            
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


