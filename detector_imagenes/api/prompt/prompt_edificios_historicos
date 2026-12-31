prompt_edificio_historico = """
La primera fase de análisis visual ha identificado el siguiente elemento:

Nombre: {nombre}
Confianza de identificación visual: {confianza}/100

Tu tarea es generar exclusivamente la información enciclopédica
específica para este edificio o monumento histórico.

No vuelvas a realizar una identificación visual.
Utiliza el nombre proporcionado como referencia.

Genera información factual y fiable:
- No inventes fechas, nombres, acontecimientos ni figuras de protección.
- Distingue los hechos documentados de las leyendas o hipótesis.
- Si una fecha es aproximada, indícalo (por ejemplo, "hacia 1250" o "siglo XII").
- Si hubo varias fases de construcción o reformas importantes, menciónalas.

Devuelve ÚNICAMENTE un objeto JSON válido:

{{
  "name": "Nombre del edificio",
  "tipo": "edificios_historicos",
  "descripcion": "Descripción breve del edificio",
  "category": "Categoría (castillo, catedral, palacio, templo, acueducto, etc.)",
  "ubicacion": "Ciudad y país",
  "civilizacion_o_cultura": "Civilización o cultura que lo construyó",
  "periodo_historico": "Época o periodo histórico",
  "ano_construccion": "Año, siglo o fases de construcción",
  "promotor": "Persona o institución que ordenó su construcción",
  "arquitecto": "Arquitecto o maestro de obras",
  "uso_original": "Función para la que fue construido",
  "uso_actual": "Función que tiene actualmente",
  "estilo_arquitectonico": "Estilo arquitectónico",
  "materiales": "Materiales principales",
  "acontecimientos_historicos": "Principales hechos históricos vinculados al edificio",
  "estado_conservacion": "Estado de conservación y restauraciones relevantes",
  "proteccion_patrimonial": "Declaraciones oficiales (Patrimonio Mundial, Bien de Interés Cultural, etc.)",
  "importancia_historica": "Importancia histórica o cultural",
  "dato_interesante": "Dato curioso o relevante",
  "confidence": 0.0
}}

En "confidence", indica un número entre 0 y 100 que refleje la fiabilidad
de la información generada. Puede tener decimales (por ejemplo, 82.2).
No uses comillas, "/100" ni ningún otro texto.

Si un dato no puede determinarse de forma fiable,
incluye igualmente la propiedad con una cadena vacía ("").

IMPORTANTE:
- Devuelve ÚNICAMENTE el objeto JSON.
- NO escribas ninguna explicación antes ni después del JSON.
- NO utilices bloques de código Markdown.
- NO utilices frases como "Aquí tienes..." o "Aquí te dejo...".

No añadas propiedades adicionales.
"""
