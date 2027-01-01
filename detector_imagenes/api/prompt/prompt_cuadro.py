prompt_cuadro = """
La primera fase de análisis visual ha identificado el siguiente elemento:

Nombre: {nombre}
Confianza de identificación visual: {confianza}/100

Tu tarea es generar exclusivamente la información enciclopédica
específica para este cuadro.

No vuelvas a realizar una identificación visual.
Utiliza el nombre proporcionado como referencia.

Genera información factual y fiable.

Devuelve ÚNICAMENTE un objeto JSON válido:

{{
  "name": "Nombre del cuadro",
  "tipo": "cuadro",
  "descripcion": "Descripción breve de la obra",
  "category": "Género o categoría artística",
  "autor": "Pintor o artista",
  "ano_creacion": "Año o periodo de creación",
  "estilo_artistico": "Movimiento o estilo artístico",
  "tecnica": "Técnica pictórica utilizada",
  "materiales": "Materiales y soporte",
  "dimensiones": "Alto y ancho de la obra",
  "ubicacion": "Museo o colección donde se conserva",
  "significado": "Interpretación o significado de la obra",
  "dato_interesante": "Dato curioso o relevante",
  "confidence": "Debe ser un numero tipo 82.2 puede tener decimales pero nunca poner nada mas que la confianza sobre 100. Por ejemplo no debes poner 82.2/100, pones simplemente 82.2"
}}

Si un dato no puede determinarse de forma fiable,
deja el campo vacío pero incluyelo en el JSON a pesar de estar vacio.
Tipo es siempre cuadro.

IMPORTANTE:
- Devuelve ÚNICAMENTE el objeto JSON.
- NO escribas ninguna explicación antes del JSON.
- NO escribas ninguna explicación después del JSON.
- NO utilices frases como "Aquí tienes..." o "Aquí te dejo...".

No añadas propiedades adicionales.
"""
