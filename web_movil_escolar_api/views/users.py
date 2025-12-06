import json
from django.db.models import *
from django.db import transaction
from django.shortcuts import get_object_or_404
from web_movil_escolar_api.serializers import UserSerializer
from web_movil_escolar_api.serializers import *
from web_movil_escolar_api.models import *
from rest_framework import permissions
from rest_framework import generics
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.models import Group

class AdminAll(generics.CreateAPIView):
    #Esta función es esencial para todo donde se requiera autorización de inicio de sesión (token)
    permission_classes = (permissions.IsAuthenticated,)
    # Invocamos la petición GET para obtener todos los administradores
    def get(self, request, *args, **kwargs):
        admin = Administradores.objects.filter(user__is_active = 1).order_by("id")
        lista = AdminSerializer(admin, many=True).data
        return Response(lista, 200)

class AdminView(generics.CreateAPIView):
    permission_classes = (permissions.AllowAny,)  # Allow registration without token
    serializer_class = AdminSerializer

    def get(self, request, *args, **kwargs):
        admin = get_object_or_404(Administradores, id=request.GET.get("id"))
        serializer = AdminSerializer(admin)
        return Response(serializer.data, 200)
        
    #Registrar nuevo usuario
    # @transaction.atomic
    def post(self, request, *args, **kwargs):
        print("DEBUG: Entered AdminView.post") # Debug log
        # Serializamos los datos del administrador para volverlo de nuevo JSON
        user = UserSerializer(data=request.data)
        
        if user.is_valid():
            print("DEBUG: UserSerializer is valid") # Debug log
            #Grab user data
            role = request.data.get('rol')
            if not role:
                return Response({"message": "El campo 'rol' es requerido."}, status=status.HTTP_400_BAD_REQUEST)
            first_name = request.data['first_name']
            last_name = request.data['last_name']
            email = request.data['email']
            password = request.data['password']
            #Valida si existe el usuario o bien el email registrado
            print(f"DEBUG: Checking for existing user {email}") # Debug log
            existing_user = User.objects.filter(email=email).first()

            if existing_user:
                print("DEBUG: User already exists") # Debug log
                return Response({"message":"Username "+email+", is already taken"},400)

            print("DEBUG: Creating user object") # Debug log
            user = User.objects.create( username = email,
                                        email = email,
                                        first_name = first_name,
                                        last_name = last_name,
                                        is_active = 1)


            user.save()
            #Cifrar la contraseña
            user.set_password(password)
            user.save()

            print(f"DEBUG: Adding to group {role}") # Debug log
            group, created = Group.objects.get_or_create(name=role)
            group.user_set.add(user)
            user.save()

            print("DEBUG: Creating Admin profile") # Debug log
            #Almacenar los datos adicionales del administrador
            admin = Administradores.objects.create(user=user,
                                            clave_admin= request.data["clave_admin"],
                                            telefono= request.data["telefono"],
                                            rfc= request.data["rfc"].upper(),
                                            edad= request.data["edad"],
                                            ocupacion= request.data["ocupacion"])
            admin.save()

            print("DEBUG: Admin created successfully") # Debug log
            return Response({"admin_created_id": admin.id }, 201)

        print(f"DEBUG: UserSerializer errors: {user.errors}") # Debug log
        return Response(user.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    # Actualizar datos del administrador
    @transaction.atomic
    def put(self, request, *args, **kwargs):
        # permission_classes = (permissions.IsAuthenticated,) # This should be handled by overrides if needed, or check request.user
        # Primero obtenemos el administrador a actualizar
        admin = get_object_or_404(Administradores, id=request.data["id"])
        admin.clave_admin = request.data["clave_admin"]
        admin.telefono = request.data["telefono"]
        admin.rfc = request.data["rfc"]
        admin.edad = request.data["edad"]
        admin.ocupacion = request.data["ocupacion"]
        admin.save()
        # Actualizamos los datos del usuario asociado (tabla auth_user de Django)
        user = admin.user
        user.first_name = request.data["first_name"]
        user.last_name = request.data["last_name"]
        user.save()
        
        return Response({"message": "Administrador actualizado correctamente", "admin": AdminSerializer(admin).data}, 200)
        # return Response(user,200)
        
    # Eliminar administrador con delete (Borrar realmente)
    # TODO: Agregar eliminación de administradores
    @transaction.atomic
    def delete(self, request, *args, **kwargs):
        admin = get_object_or_404(Administradores, id=request.GET.get("id"))
        try:
            admin.user.delete()
            return Response({"details":"Administrador eliminado"},200)
        except Exception as e:
            return Response({"details":"Adminisreador pasó al eliminar"},400)
        
    
class TotalUsers(generics.CreateAPIView):
    #Contar el total de cada tipo de usuarios
    def get(self, request, *args, **kwargs):
        # TOTAL ADMINISTRADORES
        admin_qs = Administradores.objects.filter(user__is_active=True)
        total_admins = admin_qs.count()

        # TOTAL MAESTROS
        maestros_qs = Maestros.objects.filter(user__is_active=True)
        total_maestros = maestros_qs.count()

        # TOTAL ALUMNOS
        alumnos_qs = Alumnos.objects.filter(user__is_active=True)
        total_alumnos = alumnos_qs.count()

        # Respuesta final SIEMPRE válida
        return Response(
            {
                "admins": total_admins,
                "maestros": total_maestros,
                "alumnos": total_alumnos
            },
            status=200
        )