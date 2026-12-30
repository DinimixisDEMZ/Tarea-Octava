[![Vegetariano](https://raw.githubusercontent.com/DinimixisDEMZ/ai-food-badges/main/badges/vegetariano.svg)](https://github.com/DinimixisDEMZ/ai-food-badges)

**Vegetariano · 100% Humano** · decisión: humana · implementación: humana
Sin herramientas de IA · servido por un humano.

Proyecto: Tarea Octava — Django + DRF
Instrucciones:
1. Crear entorno:
   python -m venv env
   source env/bin/activate
2. Instalar dependencias:
   pip install -r requeriments.txt
3. Migrar y crear superuser:
   python manage.py migrate
   python manage.py createsuperuser
4. Levantar servidor:
   python manage.py runserver
API:
- Listar/crear: /api/tasks/
- Detalle: /api/tasks/<id>/
Pruebas: ver sección de `Tarea | Clase 8.md`