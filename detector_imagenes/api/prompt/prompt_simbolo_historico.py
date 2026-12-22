prompt_simbolo_historico = """
La primera fase de análisis visual ha identificado el siguiente elemento:

Nombre: {nombre}
Confianza de identificación visual: {confianza}/100

Tu tarea es generar exclusivamente la información enciclopédica
específica para este simbolo historico.

No vuelvas a realizar una identificación visual.
Utiliza el nombre proporcionado como referencia.

Genera información factual y fiable.

Devuelve ÚNICAMENTE un objeto JSON válido:

{{
  "name": "Nombre del símbolo",
  "tipo": "simbolos_historicos",
  "descripcion": "Descripción breve del símbolo",
  "category": "Categoría del símbolo",
  "origen": "Lugar o cultura de origen",
  "periodo_historico": "Periodo histórico al que pertenece",
  "significado": "Qué representa o simboliza",
  "contexto_historico": "Contexto en el que surgió",
  "uso": "Cómo y dónde se utilizaba",
  "material": "Material o soporte, si corresponde",
  "relevancia": "Importancia histórica o cultural",
  "dato_interesante": "Dato curioso o relevante",
  "confidence": "Debe ser un numero tipo 82.2 puede tener decimales pero nunca poner nada mas que la confianza sobre 100. Por ejemplo no debes poner 82.2/100, pones simplemente 82.2"
}}

Si un dato no puede determinarse de forma fiable,
deja el campo vacío pero incluyelo en el JSON a pesar de estar vacio.

IMPORTANTE:
- Devuelve ÚNICAMENTE el objeto JSON.
- NO escribas ninguna explicación antes del JSON.
- NO escribas ninguna explicación después del JSON.
- NO utilices frases como "Aquí tienes..." o "Aquí te dejo...".

No añadas propiedades adicionales.
"""
