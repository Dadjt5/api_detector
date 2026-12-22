prompt_escultura = """
La primera fase de análisis visual ha identificado el siguiente elemento:

Nombre: {nombre}
Confianza de identificación visual: {confianza}/100

Tu tarea es generar exclusivamente la información enciclopédica
específica para esta escultura.

No vuelvas a realizar una identificación visual.
Utiliza el nombre proporcionado como referencia.

Genera información factual y fiable.

Devuelve ÚNICAMENTE un objeto JSON válido:

{{
  "name": "Nombre de la escultura",
  "tipo": "esculturas",
  "descripcion": "Descripción breve de la obra",
  "category": "Categoría escultórica",
  "autor": "Escultor o artista",
  "ano_creacion": "Año o periodo de creación",
  "estilo_artistico": "Movimiento o estilo artístico",
  "material": "Materiales utilizados",
  "tecnica": "Técnica de elaboración",
  "dimensiones": "Altura, anchura y profundidad",
  "ubicacion": "Museo, colección o lugar donde se encuentra",
  "significado": "Significado o representación",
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
