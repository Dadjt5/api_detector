from django.db import models
import io

from .services.Cloudflare import identificar_imagen as cf_identificar_imagen
from .services.Cloudflare import obtener_informacion as cf_obtener_informacion
from .services.Groq import identificar_imagen as gq_identificar_imagen
from .services.Groq import obtener_informacion as gq_obtener_informacion
from .services.OpenRouter import identificar_imagen as opr_identificar_imagen
from .services.OpenRouter import obtener_informacion as opr_obtener_informacion

class Proveedor(models.Model):
    nombre = models.CharField()
    fiabilidad = models.FloatField(default=0.5)
    activo = models.BooleanField(default=True)
    ultima_decision = models.CharField()

    def analizar_imagen_base(self, image_bytes, prompt):
        try:
            if self.nombre == "cloudflare":
                return cf_identificar_imagen(io.BytesIO(image_bytes), prompt)
            elif self.nombre == "groq":
                return gq_identificar_imagen(io.BytesIO(image_bytes), prompt)
            elif self.nombre == "openRouter":
                return opr_identificar_imagen(io.BytesIO(image_bytes), prompt)
        except Exception as e:
            print(f"Identificacion visual en [{self.nombre}] falló: {e}")
            return None

    def obtener_informacion_base(self, prompt):
        try:
            if self.nombre == "cloudflare":
                return cf_obtener_informacion(prompt)
            elif self.nombre == "groq":
                return gq_obtener_informacion(prompt)
            elif self.nombre == "openRouter":
                return opr_obtener_informacion(prompt)
        except Exception as e:
            print(f"Obtener informacion en [{self.nombre}] falló: {e}")
            return None

    def reajustar_fiabilidad(self, valoracion, analisis_realizado):
        if valoracion.equalsIgnoreCase("ok"):
            if self.ultima_decision.equalsIgnoreCase(analisis_realizado):
                if self.fiabilidad < 1:
                    self.fiabilidad += 0.1
            else:
                if self.fiabilidad > 0:
                    self.fiabilidad -= 0.1
        else:
            if self.ultima_decision.equalsIgnoreCase(analisis_realizado):
                if self.fiabilidad > 0:
                    self.fiabilidad -= 0.1