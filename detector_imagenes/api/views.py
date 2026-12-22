from .services.identificacion import analizar_imagen_completa, reajustar_fiabilidad
from dotenv import load_dotenv
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import traceback

load_dotenv()


class Despertar(APIView):
    def get(self, request):
        return Response(status=status.HTTP_200_OK)

class AnalizarImagenView(APIView):
    def post(self, request):
        imagen = request.FILES.get("imagen")

        if not imagen:
            return Response(
                {"error": "No se ha enviado ninguna imagen"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            print("hola")
            resultado = analizar_imagen_completa(imagen=imagen)
            print(resultado)

            return Response(resultado, status=status.HTTP_200_OK)

        except Exception as e:
            print("========== ERROR EN ANALIZAR IMAGEN ==========")
            traceback.print_exc()
            print("==============================================")

            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ValorarAnalisisView(APIView):
    def post(self, request):
        valoracion = request.data.get("valoracion")
        analisis_realizado = request.data.get("analisis_realizado")

        reajustar_fiabilidad(valoracion, analisis_realizado)

        return Response(status=status.HTTP_200_OK)


class ObtenerInformacion(APIView):
    def post(self, request):
        nombre = request.data.get("nombre")
        tipo = request.data.get("tipo")

        if not nombre or not tipo:
            return Response(
                {"error": "No se ha enviado ningun nombre o tipo"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            resultado = analizar_imagen_completa(nombre=nombre, tipo=tipo)
            return Response(resultado, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
