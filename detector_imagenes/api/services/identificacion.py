from ..models import Proveedor

from ..prompt.prompt_analisis import prompt_analisis

from ..prompt.prompt_animal import prompt_animal
from ..prompt.prompt_planta import prompt_planta
from ..prompt.prompt_mineral import prompt_mineral

from ..prompt.prompt_receta import prompt_receta

from ..prompt.prompt_edificio_rascacielos import prompt_edificio_rascacielos
from ..prompt.prompt_edificio_religioso import prompt_edificio_religioso
from ..prompt.prompt_edificio_historico import prompt_edificio_historico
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
    "edificios_historicos": prompt_edificio_historico,
    "edificios_otros": prompt_edificio_otro,

    "simbolos_historicos": prompt_simbolo_historico,
    "esculturas_historicas": prompt_escultura_historica,
    
    "cuadros": prompt_cuadro,
    "esculturas": prompt_escultura,
    
    "objetos": prompt_objeto
}


def reajustar_fiabilidad(valoracion, analisis_realizado):
    for prov in Proveedor.objects.all():
        prov.reajustar_fiabilidad(valoracion, analisis_realizado)


from concurrent.futures import ThreadPoolExecutor


def analizar_imagen_completa(imagen=None, type=None, name=None):
    tipo = type
    nombre = name
    confianza = None

    # ------------------------------------------------------------------
    # 0. PROVEEDORES
    # Se cargan FUERA del "if imagen", porque se usan también al final
    # ------------------------------------------------------------------
    proveedores = []
    for nombre_prov in ("cloudflare", "groq", "groq_bis", "openRouter"):
        prov, _ = Proveedor.objects.get_or_create(nombre=nombre_prov)
        proveedores.append(prov)

    if imagen:
        # --------------------------------------------------------------
        # 1. LEER LA IMAGEN
        # --------------------------------------------------------------
        if hasattr(imagen, "read"):
            try:
                imagen.seek(0)
            except Exception:
                pass
            image_bytes = imagen.read()
        else:
            image_bytes = imagen

        if not image_bytes:
            raise Exception("No llego ninguna imagen")

        # --------------------------------------------------------------
        # 2. CONSULTAR A LAS 3 IAs EN PARALELO
        # Devolvemos (proveedor, respuesta) para no perder quién dijo qué.
        # Si una IA falla, devuelve None y simplemente no vota
        # --------------------------------------------------------------
        def consultar(prov):
            try:
                return prov, prov.analizar_imagen_base(image_bytes, prompt_analisis)
            except Exception:
                return prov, None

        with ThreadPoolExecutor(max_workers=len(proveedores)) as pool:
            identificacion = list(pool.map(consultar, proveedores))

        # --------------------------------------------------------------
        # 3. LIMPIAR Y NORMALIZAR LOS VOTOS
        # Cada voto válido se guarda como (proveedor, tipo, nombre, confianza).
        # --------------------------------------------------------------
        votos_validos = []

        for prov, ident in identificacion:
            prov.activo = True
            prov.save(update_fields=["activo"])

            if not ident or not isinstance(ident, dict):
                prov.activo = False
                prov.save(update_fields=["activo"])
                continue

            t = str(ident.get("tipo") or "").strip().lower()
            n = str(ident.get("name") or "").strip().lower()

            try:
                c = float(ident.get("confidence") or 0)
            except (TypeError, ValueError):
                c = 0

            if c > 1:
                c = c / 100
            c = max(0.0, min(c, 1.0))

            if not t or not n:
                prov.activo = False
                prov.save(update_fields=["activo"])
                continue

            prov.ultima_decision = n
            prov.save(update_fields=["ultima_decision"])
            votos_validos.append((prov, t, n, c))

        if not votos_validos:
            return {}

        print(votos_validos)

        # --------------------------------------------------------------
        # 4. VOTACIÓN DEL TIPO: peso = fiabilidad * confianza
        # Una IA con mucha fiabilidad histórica y mucha confianza pesa más.
        # Dos IAs que coinciden suman sus pesos.
        # --------------------------------------------------------------
        score_tipo = {}
        for prov, t, n, c in votos_validos:
            score_tipo[t] = score_tipo.get(t, 0) + prov.fiabilidad * c

        tipo = max(score_tipo, key=score_tipo.get)

        # --------------------------------------------------------------
        # 5. VOTACIÓN DEL NOMBRE
        # Solo votan las IAs que acertaron el tipo ganador. Así no puede
        # ganar un nombre de una IA que dijo otro tipo
        # --------------------------------------------------------------
        score_nombre = {}
        for prov, t, n, c in votos_validos:
            if t == tipo and n:
                score_nombre[n] = score_nombre.get(n, 0) + prov.fiabilidad * c

        nombre = max(score_nombre, key=score_nombre.get) if score_nombre else ""

        # --------------------------------------------------------------
        # 6. CONFIANZA QUE SE MUESTRA
        # Media ponderada por fiabilidad de las IAs que votaron el tipo ganador
        # --------------------------------------------------------------
        ganadoras = [(p, c) for p, t, n, c in votos_validos if t == tipo]
        peso_total = sum(p.fiabilidad for p, _ in ganadoras)
        if peso_total:
            confianza = round(
                100 * sum(p.fiabilidad * c for p, c in ganadoras) / peso_total, 1
            )
        else:
            confianza = 0

        # --------------------------------------------------------------
        # 7. AQUÍ GUARDARÍAS LOS VOTOS (para el reajuste posterior)
        # Crea un Analisis y un Voto por cada elemento de votos_validos
        # --------------------------------------------------------------

    if not tipo:
        return {}

    prompt_seleccionado = PROMPTS.get(tipo)
    if not prompt_seleccionado:
        return {}

    prompt = prompt_seleccionado.format(
        nombre=nombre or "",
        confianza=confianza if confianza is not None else ""
    )

    # ------------------------------------------------------------------
    # 8. ELEGIR QUIÉN RESPONDE obtener_informacion
    # Se ordenan de mayor a menor fiabilidad y se prueba en ese orden.
    # Si la mejor falla (timeout, JSON inválido...), pasa a la siguiente
    # ------------------------------------------------------------------
    for prov in sorted(proveedores, key=lambda p: p.fiabilidad, reverse=True):
        try:
            informacion = prov.obtener_informacion_base(prompt)
            if informacion:
                return informacion
        except Exception:
            continue

    return {}
