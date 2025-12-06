
import os
import django
import csv
from datetime import datetime

# Configura el entorno de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'web_movil_escolar_api.settings')
django.setup()

from django.contrib.auth.models import User
from web_movil_escolar_api.models import Administradores, Alumnos, Maestros

def cargar_datos():
    with open('datos.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Crear el usuario
            try:
                user = User.objects.create_user(
                    username=row['username'],
                    password=row['password'],
                    email=row['email'],
                    first_name=row['first_name'],
                    last_name=row['last_name']
                )
                print(f"Usuario '{user.username}' creado.")
            except Exception as e:
                print(f"No se pudo crear el usuario '{row['username']}'. Error: {e}")
                continue

            # Crear el perfil segun el tipo de usuario
            tipo_usuario = row['tipo_usuario']
            
            try:
                if tipo_usuario == 'administrador':
                    Administradores.objects.create(
                        user=user,
                        clave_admin=row['matricula_o_id_trabajador'],
                        telefono=row['telefono'],
                        rfc=row['rfc'],
                        ocupacion=row['ocupacion_o_area_investigacion'],
                        edad=row['edad']
                    )
                    print(f"Perfil de Administrador para '{user.username}' creado.")

                elif tipo_usuario == 'alumno':
                    Alumnos.objects.create(
                        user=user,
                        matricula=row['matricula_o_id_trabajador'],
                        curp=row['curp'],
                        rfc=row['rfc'],
                        fecha_nacimiento=datetime.strptime(row['fecha_nacimiento'], '%Y-%m-%d') if row['fecha_nacimiento'] else None,
                        telefono=row['telefono'],
                        ocupacion=row['ocupacion_o_area_investigacion'],
                        edad=row['edad']
                    )
                    print(f"Perfil de Alumno para '{user.username}' creado.")

                elif tipo_usuario == 'maestro':
                    Maestros.objects.create(
                        user=user,
                        id_trabajador=row['matricula_o_id_trabajador'],
                        rfc=row['rfc'],
                        fecha_nacimiento=datetime.strptime(row['fecha_nacimiento'], '%Y-%m-%d') if row['fecha_nacimiento'] else None,
                        telefono=row['telefono'],
                        area_investigacion=row['ocupacion_o_area_investigacion'],
                        cubiculo=row['cubiculo'],
                        edad=row['edad']
                    )
                    print(f"Perfil de Maestro para '{user.username}' creado.")
            except Exception as e:
                print(f"No se pudo crear el perfil para '{user.username}'. Error: {e}")


if __name__ == '__main__':
    print("Iniciando la carga de datos...")
    cargar_datos()
    print("Carga de datos finalizada.")
