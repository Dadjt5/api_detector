
from .Cloudflare import identificar_imagen as cf_identificar_imagen
from .Cloudflare import obtener_informacion
from .Groq import identificar_imagen as gq_identificar_imagen
from .OpenRouter import identificar_imagen as opr_identificar_imagen

from ..prompt.prompt_analisis import prompt_analisis

from ..prompt.prompt_animal import prompt_animal
from ..prompt.prompt_planta import prompt_planta
from ..prompt.prompt_mineral import prompt_mineral

from ..prompt.prompt_receta import prompt_receta

from ..prompt.prompt_edificio_rascacielos import prompt_edificio_rascacielos
from ..prompt.prompt_edificio_religioso import prompt_edificio_religioso
from ..prompt.prompt_edificio_otro import prompt_edificio_otro

from ..prompt.prompt_simbolo_historico import prompt_simbolo_historico
from ..prompt.prompt_escultura_historica import prompt_escultura_historica

from ..prompt.prompt_cuadro import prompt_cuadro
from ..prompt.prompt_escultura import prompt_escultura

from ..prompt.prompt_objeto import prompt_objeto


# Relación entre categorías y prompts
PROMPTS = {
    "animales": prompt_animal,
    "plantas": prompt_planta,
    "minerales": prompt_mineral,

    "recetas": prompt_receta,

    "edificios_rascacielos": prompt_edificio_rascacielos,
    "edificios_religiosos": prompt_edificio_religioso,
    "edificios_otros": prompt_edificio_otro,

    "simbolos_historicos": prompt_simbolo_historico,
    "esculturas_historicas": prompt_escultura_historica,
    
    "cuadros": prompt_cuadro,
    "esculturas": prompt_escultura,
    
    "objetos": prompt_objeto
}


import io

def _identificar_seguro(funcion, image_bytes, prompt, etiqueta):
    """Llama a un proveedor con su propio archivo en memoria. Si falla, devuelve None."""
    try:
        return funcion(io.BytesIO(image_bytes), prompt)
    except Exception as e:
        print(f"[{etiqueta}] falló: {e}")
        return None


def analizar_imagen_completa(imagen=None, type=None, name=None):
    tipo = type
    nombre = name
    confianza = None

    if imagen:
        if hasattr(imagen, "read"):
            try:
                imagen.seek(0)
            except Exception:
                pass
            image_bytes = imagen.read()
        else:
            image_bytes = imagen

        if not image_bytes:
            raise Exception("La imagen llegó vacía")

        identificacion = [
            _identificar_seguro(cf_identificar_imagen, image_bytes, prompt_analisis, "Cloudflare"),
            _identificar_seguro(opr_identificar_imagen, image_bytes, prompt_analisis, "OpenRouter"),
            _identificar_seguro(gq_identificar_imagen, image_bytes, prompt_analisis, "Groq"),
        ]

        votos_tipo, conteo_tipo, votos_nombre = {}, {}, {}

        for ident in identificacion:
            print(ident)
            if not ident:
                continue

            t = ident.get("tipo")
            n = ident.get("name")
            try:
                c = float(ident.get("confidence") or 0)
            except (TypeError, ValueError):
                c = 0

            if t:
                votos_tipo[t] = votos_tipo.get(t, 0) + c
                conteo_tipo[t] = conteo_tipo.get(t, 0) + 1
            if n:
                votos_nombre[n] = votos_nombre.get(n, 0) + c

        if not votos_tipo:
            return {}

        tipo = max(votos_tipo, key=votos_tipo.get)
        nombre = max(votos_nombre, key=votos_nombre.get) if votos_nombre else ""
        confianza = round(votos_tipo[tipo] / conteo_tipo[tipo], 1)  # media, nunca > 100

    if not tipo:
        return {}

    prompt_seleccionado = PROMPTS.get(tipo)
    if not prompt_seleccionado:
        return {}

    prompt = prompt_seleccionado.format(
        nombre=nombre or "",
        confianza=confianza if confianza is not None else ""
    )

    informacion = obtener_informacion(prompt)
    print(informacion)
    return informacion
