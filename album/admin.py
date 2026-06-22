from django.contrib import admin
from .models import Curso, Estudiante, Ficha


class FichaInline(admin.StackedInline):
    model = Ficha
    extra = 0
    max_num = 1
    can_delete = False


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ["nombre", "anio"]
    list_filter = ["anio"]
    search_fields = ["nombre"]


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ["cedula", "apellido", "nombre", "fecha_nacimiento", "curso"]
    list_filter = ["curso"]
    search_fields = ["cedula", "apellido", "nombre"]
    inlines = [FichaInline]


@admin.register(Ficha)
class FichaAdmin(admin.ModelAdmin):
    list_display = ["estudiante", "telefono_contacto", "tipo_vivienda"]
    search_fields = ["estudiante__apellido", "estudiante__nombre"]
