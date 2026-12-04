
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


def analizar_imagen_completa(imagen=None, type=None, name=None):
    identificacion = []

    if imagen:
        identificacion.append(cf_identificar_imagen(imagen, prompt_analisis))
        identificacion.append(opr_identificar_imagen(imagen, prompt_analisis))
        identificacion.append(gq_identificar_imagen(imagen, prompt_analisis))

        listado_nombres = {}
        listado_tipos = {}
        for ident in identificacion:
            print(ident)

            if ident:
                tipo = ident.get("tipo")
                nombre = ident.get("name")
                confianza = ident.get("confidence")

                if tipo not in listado_tipos:
                    listado_tipos[tipo] = confianza
                else:
                    listado_tipos[tipo] += confianza

                if nombre not in listado_nombres:
                    listado_tipos[nombre] = confianza
                else:
                    listado_tipos[nombre] += confianza

        tipos_ordenados = dict(sorted(listado_tipos.items(), key=lambda x: x[1], reverse=True))
        nombre_ordenados = dict(sorted(listado_nombres.items(), key=lambda x: x[1], reverse=True))

        tipo = tipos_ordenados.keys[0]
        nombre = nombre_ordenados.keys[0]
        confianza = max(tipos_ordenados.values[0], nombre_ordenados.values[0])

    if not tipo:
        return {}

    prompt_seleccionado = PROMPTS.get(tipo)
    if not prompt_seleccionado:
        return {}

    prompt = prompt_seleccionado.format(
        nombre=nombre or "",
        confianza=confianza
    )

    informacion = obtener_informacion(prompt)
    print(informacion)

    return informacion
