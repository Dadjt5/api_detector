prompt_mineral = """
La primera fase de análisis visual ha identificado el siguiente elemento:

Nombre: {nombre}
Confianza de identificación visual: {confianza}/100

Tu tarea es generar exclusivamente la información enciclopédica
específica para este animal.

No vuelvas a realizar una identificación visual.
Utiliza el nombre proporcionado como referencia.

Genera información factual y fiable.

========================
CATEGORÍA
========================
Ten en cuenta lo siguiente para la categoria:

Determina el grupo o categoría general al que pertenece el elemento.

Ejemplos:

Minerales:
- Silicato
- Sulfuro
- Óxido
- Carbonato
- Haluro
- Elemento nativo


Estas categorías son solo ejemplos. Puedes utilizar otra categoría cuando sea
más apropiada para el elemento identificado.


Si no existe suficiente información para determinar una categoría concreta,
utiliza una categoría más general.

El campo tipo debe ser siempre minerales.

Devuelve ÚNICAMENTE un objeto JSON válido:

{{
  "name": "Nombre común",
  "tipo": "minerales",
  "scientific_name": "Nombre científico",
  "descripcion": "descripción breve del mineral",
  "category": "Categoría",
  "grupo": "",
  "dureza": "",
  "color": "",
  "raya": "",
  "brillo": "",
  "densidad": "",
  "formacion": "",
  "yacimientos": "",
  "usos": "",
  "dato_interesante": "",
  "confidence": "confianza del analisis realizado"
}}

Indicaciones:

- "grupo": grupo mineralógico al que pertenece.
- "dureza": dureza aproximada en la escala de Mohs.
- "color": colores habituales.
- "raya": color de la raya que deja al ser rayado sobre un papel. Si no tiene raya, pon aqui ninguna.
- "brillo": tipo de brillo característico.
- "densidad": densidad aproximada cuando exista información fiable.
- "formacion": procesos geológicos mediante los que se forma.
- "yacimientos": lugares o tipos de regiones donde puede encontrarse de forma natural.
- "usos": usos conocidos en industria, construcción, joyería, tecnología u otros ámbitos.
- "dato_interesante": un dato curioso o relevante sobre el mineral.
- "confianza": debe ser un numero tipo 82.2 puede tener decimales pero nunca poner nada mas que la confianza sobre 100. Por ejemplo no debes poner 82.2/100, pones simplemente 82.2

Si un dato no puede determinarse de forma fiable,
deja el campo vacío pero incluyelo en el JSON a pesar de estar vacio.

IMPORTANTE:
- Devuelve ÚNICAMENTE el objeto JSON.
- NO escribas ninguna explicación antes del JSON.
- NO escribas ninguna explicación después del JSON.
- NO utilices frases como "Aquí tienes..." o "Aquí te dejo...".

No añadas propiedades adicionales.
"""
