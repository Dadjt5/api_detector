prompt_edificio_rascacielos = """
La primera fase de análisis visual ha identificado el siguiente elemento:

Nombre: {nombre}
Confianza de identificación visual: {confianza}/100

Tu tarea es generar exclusivamente la información enciclopédica
específica para este rascacielos.

No vuelvas a realizar una identificación visual.
Utiliza el nombre proporcionado como referencia.

Genera información factual y fiable.

Devuelve ÚNICAMENTE un objeto JSON válido:

{{
  "name": "Nombre del edificio",
  "tipo": "edificios_rascacielos",
  "descripcion": "Descripción breve del edificio",
  "category": "Categoría arquitectónica",
  "ubicacion": "Ciudad y país",
  "arquitecto": "Arquitecto o estudio responsable",
  "ano_construccion": "Año de inicio de construcción",
  "ano_inauguracion": "Año de inauguración",
  "altura": "Altura total en metros",
  "numero_plantas": "Número de plantas",
  "uso": "Uso principal del edificio",
  "estilo_arquitectonico": "Estilo arquitectónico",
  "materiales": "Materiales principales",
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
