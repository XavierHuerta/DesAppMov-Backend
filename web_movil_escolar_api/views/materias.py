import json
from django.db.models import *
from django.db import transaction
from django.shortcuts import get_object_or_404
from web_movil_escolar_api.serializers import MateriasSerializer
from web_movil_escolar_api.serializers import *
from web_movil_escolar_api.models import *
from rest_framework import permissions
from rest_framework import generics
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.models import Group

class MateriasAll(generics.ListAPIView):
    #exigimos el token
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request, *args, **kwargs):
        # Validar que NO sea alumno
        if len(request.user.groups.filter(name='Alumno')) > 0:
            return Response({"message": "Acceso denegado. Los alumnos no pueden ver esta lista."}, 403)
        
        materias = Materias.objects.all().order_by('nrc') # Ordenamos por nrc
        serializer = MateriasSerializer(materias, many=True)
        return Response(serializer.data, 200)

class MateriasView(generics.CreateAPIView):
    #exigimos el token
    permission_classes = (permissions.IsAuthenticated,) 

    def get(self, request, *args, **kwargs):
        materia = get_object_or_404(Materias, id=request.GET.get("id"))
        serializer = MateriasSerializer(materia)
        return Response(serializer.data, 200)
        
    #Registrar nueva materia
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        # Verificar si el usuario pertenece al grupo 'Administrador'
        if len(request.user.groups.filter(name='Administrador')) == 0:
            return Response({"message": "Permisos insuficientes. Solo los administradores pueden gestionar materias."}, 403)

        # Serializamos los datos de la materia para volverlo de nuevo JSON
        #materia = MateriasSerializer(data=request.data)
        serializer = MateriasSerializer(data=request.data)
        
        # if serializer.is_valid():
        #     #Grab materia data
        #     nrc = request.data['nrc']
        #     nombre = request.data['nombre']
        #     seccion = request.data['seccion']
        #     dias = request.data['dias']
        #     hora_inicio = request.data['hora_inicio']
        #     hora_fin = request.data['hora_fin']
        #     salon = request.data['salon']
        #     programa_educativo = request.data['programa_educativo']
        #     profesor = request.data['profesor']
        #     creditos = request.data['creditos']

        #     if Materias.objects.filter(nrc=nrc).exists():
        #         return Response({"message":"Materia "+nrc+", is already taken"},400)


        #     #Valida si existe el la materia o bien el nrc registrado
        #     # existing_materia = Materias.objects.filter(nrc=nrc).first()

        #     if existing_materia:
        #         return Response({"message":"Materia "+nrc+", is already taken"},400)

        #     materia = Materias.objects.create( nrc = nrc,
        #                                 nombre = nombre,
        #                                 seccion = seccion,
        #                                 dias = dias,
        #                                 hora_inicio = hora_inicio,
        #                                 hora_fin = hora_fin,
        #                                 salon = salon,
        #                                 programa_educativo = programa_educativo,
        #                                 profesor = profesor,
        #                                 creditos = creditos)

        #     materia.save()

        #     # if Materias.objects.filter(nrc=request.data['nrc']).exists():
        #     #     return Response({"message":"Materia "+request.data['nrc']+", is already taken"},400)
        #     # materia = serializer.save()
        #     return Response({"materia_created_id": materia.id }, 201)
        
        if serializer.is_valid():
            # Validar NRC duplicado manualmente
            nrc = request.data['nrc']
            if Materias.objects.filter(nrc=nrc).exists():
                return Response({"message": "Materia " + str(nrc) + ", is already taken"}, 400)

            # Se encarga de todo el mapeo
            serializer.save()
            return Response({"materia_created_id": serializer.data['id']}, 201)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # Actualizar datos de la materia
    @transaction.atomic
    def put(self, request, *args, **kwargs):
        # Verificar si el usuario pertenece al grupo 'Administrador'
        if len(request.user.groups.filter(name='Administrador')) == 0:
            return Response({"message": "Permisos insuficientes. Solo los administradores pueden gestionar materias."}, 403)

        #permission_classes = (permissions.IsAuthenticated,)
        # Primero obtenemos la materia a actualizar
        #materia = get_object_or_404(Materias, id=request.data["id"])
        # materia.nrc = request.data["nrc"]
        # materia.nombre = request.data["nombre"]
        # materia.seccion = request.data["seccion"]
        # materia.dias = request.data["dias"]
        # materia.hora_inicio = request.data["hora_inicio"]
        # materia.hora_fin = request.data["hora_fin"]
        # materia.salon = request.data["salon"]
        # materia.programa_educativo = request.data["programa_educativo"]
        # materia.profesor = request.data["profesor"]
        # materia.creditos = request.data["creditos"]
        # materia.save()

        materia = get_object_or_404(Materias, id=request.data["id"])
        serializer = MateriasSerializer(materia, data=request.data)
        
        if serializer.is_valid():
            result = serializer.save()
            return Response({"message": "Materia actualizada correctamente", "materia": MateriasSerializer(result).data}, 200)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    # Eliminar materia con delete (Borrar realmente)
    @transaction.atomic
    def delete(self, request, *args, **kwargs):
        # Verificar si el usuario pertenece al grupo 'Administrador'
        if len(request.user.groups.filter(name='Administrador')) == 0:
            return Response({"message": "Permisos insuficientes. Solo los administradores pueden gestionar materias."}, 403)

        materia = get_object_or_404(Materias, id=request.GET.get("id"))
        try:
            materia.delete()
            return Response({"details":"Materia eliminada"},200)
        except Exception as e:
            return Response({"details":"Materia pasó al eliminar"},400)