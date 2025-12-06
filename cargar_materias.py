import os
import django
import csv
import json
from datetime import datetime

# Configura el entorno de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'web_movil_escolar_api.settings')
django.setup()

from web_movil_escolar_api.models import Materias, Maestros

def cargar_materias():
    print("Iniciando carga de materias...")
    if not os.path.exists('materias.csv'):
        print("El archivo 'materias.csv' no existe.")
        return

    with open('materias.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        count = 0
        for row in reader:
            try:
                # 1. Buscar profesor
                id_trabajador = row.get('id_trabajador_profesor', '').strip()
                profesor = None
                if id_trabajador:
                    try:
                        profesor = Maestros.objects.get(id_trabajador=id_trabajador)
                    except Maestros.DoesNotExist:
                        print(f"Advertencia: No se encontró al profesor con id_trabajador '{id_trabajador}'. La materia se creará sin profesor asignado.")

                # 2. Formatear Dias a JSON
                # Esperamos formato "Lunes|Martes" -> [{"dia": "Lunes"}, {"dia": "Martes"}]
                dias_str = row.get('dias', '').strip()
                dias_json = []
                if dias_str:
                    dias_list = dias_str.split('|')
                    for day in dias_list:
                        dias_json.append({"dia": day.strip()})
                
                dias_json_str = json.dumps(dias_json)

                # 3. Formatear Horas
                # Asumimos formato HH:MM en CSV. Django TimeField acepta string "HH:MM" o "HH:MM:SS".
                hora_inicio = row.get('hora_inicio', '').strip()
                hora_fin = row.get('hora_fin', '').strip()

                # 4. Crear Materia
                # Verificamos si ya existe por NRC para no duplicar (update_or_create)
                nrc = row.get('nrc', '').strip()
                
                materia, created = Materias.objects.update_or_create(
                    nrc=nrc,
                    defaults={
                        'nombre': row.get('nombre', '').strip(),
                        'seccion': row.get('seccion', '').strip(),
                        'dias': dias_json_str,
                        'hora_inicio': hora_inicio,
                        'hora_fin': hora_fin,
                        'salon': row.get('salon', '').strip(),
                        'programa_educativo': row.get('programa_educativo', '').strip(),
                        'profesor': profesor,
                        'creditos': row.get('creditos', 0)
                    }
                )

                if created:
                    print(f"Materia '{materia.nombre}' (NRC: {nrc}) creada exitosamente.")
                else:
                    print(f"Materia '{materia.nombre}' (NRC: {nrc}) actualizada exitosamente.")
                
                count += 1

            except Exception as e:
                print(f"Error procesando materia NRC {row.get('nrc')}: {e}")

    print(f"Proceso finalizado. {count} materias procesadas.")

if __name__ == '__main__':
    cargar_materias()
